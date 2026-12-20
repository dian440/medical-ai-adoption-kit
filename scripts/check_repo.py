#!/usr/bin/env python3
"""Repository integrity checks for medical-ai-adoption-kit (stdlib only).

Run locally:   python scripts/check_repo.py
Run in CI:     see .github/workflows/validate.yml
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_acceptance as va  # noqa: E402

REQUIRED = [
    "README.md", "README.zh-CN.md", "SKILL.md", "LICENSE", "CHANGELOG.md",
    "CONTRIBUTING.md", "CODE_OF_CONDUCT.md",
    "agents/openai.yaml",
    "references/acceptance-card.md", "references/test-plan.md",
    "references/pilot-plan.md", "references/red-team.md",
    "references/evidence-boundary.md", "references/policy-map.md",
    "templates/adoption-brief.md", "templates/acceptance.template.json",
    "templates/test-record.csv", "templates/clinical-review.md",
    "scripts/validate_acceptance.py", "scripts/tests/test_validate_acceptance.py",
    "scripts/check_repo.py", "Makefile",
    "examples/hui-yuan-tu/adoption-brief.md", "examples/hui-yuan-tu/acceptance.json",
    "examples/hui-yuan-tu/test-plan.md", "examples/hui-yuan-tu/pilot-plan.md",
    "examples/model-not-switched/evidence-boundary.md",
    "examples/output-sample/red-team-dsh-run.md",
    "examples/output-sample/e2e-v03-29of29.txt",
    "examples/output-sample/e2e-v04-28of28.txt",
    "docs/data-and-open-datasets.md", "docs/open-dataset-list.csv",
    "demo/hui-yuan-tu/screenshots/v04_01_上传弹窗.png", "demo/hui-yuan-tu/screenshots/v04_02_本机上传模式.png",
    "demo/hui-yuan-tu/app/index.html", "demo/hui-yuan-tu/index.html",
    "demo/hui-yuan-tu/app/assets/white_light.jpg",
    "demo/hui-yuan-tu/app/assets/fluorescence.jpg",
    "demo/hui-yuan-tu/app/assets/prediction.jpg",
    "demo/hui-yuan-tu/app/assets/overlay.jpg",
    "docs/why-adoption.md", "docs/install.md", "docs/launch-playbook.md",
    "docs/launch-posts.md", "docs/cross-link.md", "docs/demo.gif",
    "docs/agent-compatibility.md", "docs/social-preview.png",
    "docs/real-example/dentex-upload-demo.png", "docs/real-example/README.md",
    "docs/real-example/demo-v04.gif",
    "feedback.html", "docs/qr-feedback.png",
]


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. required files
    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            errors.append(f"missing required file: {rel}")

    # 2. skill frontmatter
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8") if (ROOT / "SKILL.md").exists() else ""
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", skill, re.S)
    if not m:
        errors.append("SKILL.md: missing YAML frontmatter")
    else:
        fm = m.group(1)
        nm = re.search(r"^name:\s*([a-z0-9-]+)\s*$", fm, re.M)
        dm = re.search(r"^description:\s*(.+)$", fm, re.M)
        if not nm:
            errors.append("SKILL.md: frontmatter name missing/invalid (lowercase letters, digits, hyphens)")
        elif nm.group(1) != "medical-ai-adoption":
            warnings.append(f"SKILL.md: name is {nm.group(1)!r}, expected 'medical-ai-adoption'")
        if not dm or len(dm.group(1)) < 80:
            errors.append("SKILL.md: description missing or too short (needs when-to-use triggers)")
        for required_word in ("rollback", "visibility", "feedback", "review"):
            if required_word not in skill.lower():
                warnings.append(f"SKILL.md: does not mention {required_word!r}")

    # 3. agent metadata
    agent = (ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8") if (ROOT / "agents" / "openai.yaml").exists() else ""
    for key in ("display_name:", "short_description:", "default_prompt:"):
        if key not in agent:
            errors.append(f"agents/openai.yaml: missing {key}")

    # 4. relative markdown links/images
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    for p in sorted(ROOT.rglob("*.md")):
        txt = p.read_text(encoding="utf-8")
        for mm in link_re.finditer(txt):
            target = mm.group(1).strip().split("#")[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            q = (p.parent / target).resolve()
            if not q.exists():
                errors.append(f"broken link in {p.relative_to(ROOT)}: {target}")

    # 5. acceptance cards (example + template)
    for rel in ("examples/hui-yuan-tu/acceptance.json", "templates/acceptance.template.json"):
        try:
            data = json.loads((ROOT / rel).read_text(encoding="utf-8"))
            errs, warns = va.validate(data)
            errors.extend(f"{rel}: {e}" for e in errs)
            warnings.extend(f"{rel}: {w}" for w in warns)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{rel}: {exc}")

    # 6. honest boundary markers in the READMEs
    for rel in ("README.md", "README.zh-CN.md"):
        txt = (ROOT / rel).read_text(encoding="utf-8")
        for term in ("not clinically validated", "non-clinical", "Not a medical device"):
            if rel == "README.md" and term.lower() not in txt.lower():
                warnings.append(f"{rel}: boundary phrase missing: {term}")
        if rel == "README.zh-CN.md" and "非临床" not in txt:
            warnings.append(f"{rel}: boundary phrase 非临床 missing")

    # 7. demo offline guard: no external resource loading or network calls in the app
    app = (ROOT / "demo" / "hui-yuan-tu" / "app" / "index.html").read_text(encoding="utf-8")
    for bad in ("fetch(", "XMLHttpRequest", "src=\"http", "src='http", "href=\"http", "href='http"):
        if bad in app:
            errors.append(f"demo app contains network/external pattern: {bad}")

    # 8. no secrets / patient-data placeholders accidentally committed
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or ".git" in p.parts:
            continue
        if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".gif", ".docx", ".pdf", ".zip"}:
            continue
        try:
            txt = p.read_text(encoding="utf-8")
        except Exception:  # noqa: BLE001
            continue
        if re.search(r"(sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|BEGIN (RSA |OPENSSH )?PRIVATE KEY)", txt):
            errors.append(f"possible secret in {p.relative_to(ROOT)}")

    print(f"checked {len(REQUIRED)} required files; {len(list(ROOT.rglob('*.md')))} markdown files; 2 acceptance cards")
    for w in warnings:
        print("WARN:", w)
    for e in errors:
        print("ERROR:", e)
    if errors:
        print(f"FAIL: {len(errors)} error(s)")
        return 1
    print(f"PASS: repository integrity OK ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
