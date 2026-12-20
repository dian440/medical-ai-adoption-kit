#!/usr/bin/env python3
"""Validate a medical-ai-adoption acceptance card (JSON).

Usage:
    python scripts/validate_acceptance.py examples/hui-yuan-tu/acceptance.json
    python -m unittest discover -s scripts/tests -v

The validator is deliberately dependency-free (Python 3 standard library).
It is a lint for structure and evidence-boundary language, not a substitute
for clinical, regulatory, or legal review.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ALLOWED_STAGES = {"concept", "prototype", "self_test", "user_tested", "not_started"}
ALLOWED_EVIDENCE = {"demo", "developer_self_test", "user_tested", "clinician_reviewed", "not_run"}
ALLOWED_STATUS = {
    "implemented_self_test",
    "partial",
    "not_run",
    "planned",
    "user_tested",
    "clinician_reviewed",
}
REQUIRED_TAGS = {"rollback", "visibility", "feedback", "review"}
OVERCLAIM_PATTERNS = [
    (r"clinically\s+validated", "clinically validated"),
    (r"clinical\s+validation\s+(passed|complete|completed)", "clinical validation passed"),
    (r"FDA\s+approved", "FDA approved"),
    (r"NMPA\s+approved", "NMPA approved"),
    (r"CE\s+marked", "CE marked"),
    (r"doctors?\s+(love|all\s+say|approved)", "doctor endorsement"),
    (r"(1000|10,000|10000|\u5343|\u4e07)\s*(users|doctors|patients|\u7528\u6237|\u533b\u751f|\u60a3\u8005)", "unverified large user count"),
    (r"99(\.\d+)?%\s*accuracy", "unqualified accuracy claim"),
    (r"hospital\s+deployed|in\s+production|used\s+by\s+\d+\s+hospitals", "deployment claim"),
    (r"\u5df2\u4e34\u5e8f\u9a8c\u8bc1|\u4e34\u5e8a\u9a8c\u8bc1\u901a\u8fc7|\u533b\u751f\u8ba4\u53ef|\u5df2\u843d\u5730|\u56fd\u5956|\u91d1\u5956", "Chinese overclaim"),
]


def _nonempty(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate(data: dict) -> tuple[list[str], list[str]]:
    """Return (errors, warnings)."""
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(data, dict):
        return ["Top-level JSON must be an object."], []

    for key in ("title", "version", "stage", "evidence_status", "data_boundary",
                "not_clinical_validation", "non_clinical_statement", "requirements"):
        if key not in data:
            errors.append(f"Missing top-level field: {key}")
    if not _nonempty(data.get("title", "")):
        errors.append("title must be a non-empty string")
    if data.get("stage") not in ALLOWED_STAGES:
        errors.append(f"stage must be one of {sorted(ALLOWED_STAGES)}")
    if data.get("evidence_status") not in ALLOWED_EVIDENCE:
        errors.append(f"evidence_status must be one of {sorted(ALLOWED_EVIDENCE)}")
    if data.get("not_clinical_validation") is not True:
        errors.append("not_clinical_validation must be true for a non-clinical prototype; do not use this card for a clinical study.")
    if not _nonempty(data.get("non_clinical_statement", "")):
        errors.append("non_clinical_statement is required")
    db = data.get("data_boundary", "")
    if not _nonempty(db):
        errors.append("data_boundary is required")
    elif not re.search(r"demo|simulat|desensiti|synthetic|no real patient|\u6f14\u793a|\u4eff\u771f|\u8131\u654f", db, re.I):
        warnings.append("data_boundary should explicitly say demo/simulated/desensitised/no real patient data")

    reqs = data.get("requirements")
    if not isinstance(reqs, list) or not reqs:
        errors.append("requirements must be a non-empty list")
        return errors, warnings

    tags_seen: set[str] = set()
    ids_seen: set[str] = set()
    for i, req in enumerate(reqs):
        prefix = f"requirements[{i}]"
        if not isinstance(req, dict):
            errors.append(f"{prefix}: must be an object")
            continue
        rid = req.get("id")
        if not isinstance(rid, str) or not re.fullmatch(r"R\d+", rid):
            errors.append(f"{prefix}: id must look like R1, R2, ...")
        elif rid in ids_seen:
            errors.append(f"{prefix}: duplicate id {rid}")
        else:
            ids_seen.add(rid)
            prefix = f"{prefix}({rid})"
        for field in ("title", "given", "when", "then", "evidence"):
            if not _nonempty(req.get(field, "")):
                errors.append(f"{prefix}: missing/empty {field}")
        tags = req.get("tags")
        if not isinstance(tags, list) or not tags:
            errors.append(f"{prefix}: tags must be a non-empty list (e.g. rollback, visibility, feedback, review)")
        else:
            tags_seen.update(str(t) for t in tags)
        status = req.get("status")
        if status not in ALLOWED_STATUS:
            errors.append(f"{prefix}: status must be one of {sorted(ALLOWED_STATUS)}")
        if status in {"user_tested", "clinician_reviewed"}:
            ev = str(req.get("evidence", ""))
            if not re.search(r"\bn\s*=\s*\d+", ev, re.I):
                errors.append(f"{prefix}: status '{status}' requires real evidence with sample size (e.g. n=3) and a record; otherwise use implemented_self_test/not_run")
            if not re.search(r"record|recorded|log|sheet|report|\u8bb0\u5f55|\u62a5\u544a", ev, re.I):
                warnings.append(f"{prefix}: status '{status}' should cite where the record is")
        if status in {"implemented_self_test", "partial", "not_run", "planned"}:
            ev = str(req.get("evidence", "")).lower()
            if any(x in ev for x in ("clinically validated", "fda approved", "nmpa approved")):
                errors.append(f"{prefix}: evidence cannot claim clinical/regulatory approval for this kit")
        then = str(req.get("then", ""))
        if then and not re.search(r"(is|are|shows?|displayed|reads?|increments?|appears?|works?|passes?|says?|returns?|remains?|only|must|should|>=|\u663e\u793a|\u8bfb\u53d6|\u589e\u52a0|\u4ec5|\u4e0d|\u53ef)", then, re.I):
            warnings.append(f"{prefix}: 'then' may not be observable — use a visible result (displayed / label reads / counter increments / only ...)")

    missing_tags = REQUIRED_TAGS - tags_seen
    if missing_tags:
        errors.append(f"Acceptance card must cover core tags: {sorted(missing_tags)}; add/retag requirements so rollback, visibility, feedback and review each appear at least once.")

    # Overclaim scan on claim-bearing fields only (not the required boundary statement).
    fields = [("title", data.get("title", ""))]
    for req in reqs:
        if isinstance(req, dict):
            for f in ("title", "given", "when", "then", "evidence"):
                fields.append((f"{req.get('id', '?')}.{f}", req.get(f, "")))
    negation_re = re.compile(r"(?:not|no|never|without|non[\s-]?|\u4e0d|\u975e|\u672a|\u65e0)[^.;\n]{0,24}$", re.I)
    for where, text in fields:
        s = str(text)
        for pattern, label in OVERCLAIM_PATTERNS:
            for m in re.finditer(pattern, s, re.I):
                before = s[max(0, m.start() - 35):m.start()]
                if negation_re.search(before):
                    continue  # negated boundary statements (e.g. "not clinically validated") are allowed
                errors.append(f"Overclaim in {where}: '{label}' — provide the real evidence or rewrite with a boundary label")
                break

    if not any(str(r.get("status")) in {"user_tested", "clinician_reviewed"} for r in reqs if isinstance(r, dict)):
        warnings.append("No requirement has user_tested/clinician_reviewed status yet — keep sales language at demo/self-test level (that is honest).")
    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a medical-ai-adoption acceptance card JSON")
    parser.add_argument("paths", nargs="+", help="acceptance JSON file(s)")
    parser.add_argument("--quiet", action="store_true", help="only print errors (and final summary)")
    args = parser.parse_args(argv)
    overall_ok = True
    for path_s in args.paths:
        path = Path(path_s)
        print(f"\n== {path} ==")
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            print(f"ERROR: cannot read JSON: {exc}")
            overall_ok = False
            continue
        errors, warnings = validate(data)
        if not args.quiet:
            for w in warnings:
                print(f"WARN: {w}")
        for e in errors:
            print(f"ERROR: {e}")
        reqs = data.get("requirements", []) if isinstance(data, dict) else []
        counts: dict[str, int] = {}
        for r in reqs:
            if isinstance(r, dict):
                counts[str(r.get("status"))] = counts.get(str(r.get("status")), 0) + 1
        status = "PASS" if not errors else "FAIL"
        print(f"{status}: {len(reqs)} requirement(s); statuses={counts}; errors={len(errors)} warnings={len(warnings)}")
        overall_ok = overall_ok and not errors
    return 0 if overall_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
