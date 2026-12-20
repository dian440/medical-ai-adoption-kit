# medical-ai-adoption-kit

> ### Medical AI rarely fails at the model alone. It fails at adoption.
>
> *Our working premise: workflow fit and adoption are major failure points; this kit focuses on that layer, not on model efficacy. It is a framing, not a universal causal claim.*

**An agent-agnostic Skill + templates + a working reference demo for turning a clinical pain into testable requirements, human-in-the-loop review, feedback/rollback, and a bounded first-pilot plan.**

[![Agent Skill](https://img.shields.io/badge/Agent-Skill-0b223d)](#-use-the-skill)
[![Demo included](https://img.shields.io/badge/Demo-included-b58b46)](demo/hui-yuan-tu/)
[![License MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Not medical advice](https://img.shields.io/badge/Not-medical%20advice-c0392b)](#-what-this-is-not)
[![Status v0.1](https://img.shields.io/badge/Status-v0.1%20draft-orange)](#roadmap)

**Repo:** https://github.com/dian440/medical-ai-adoption-kit · [中文 README](README.zh-CN.md) · [Quickstart](#-quickstart-3-ways) · [Reference demo](demo/hui-yuan-tu/) · [Examples](examples/) · **[5–10 min beta feedback page](https://dian440.github.io/medical-ai-adoption-kit/feedback.html) / [Issue #1](https://github.com/dian440/medical-ai-adoption-kit/issues/1)** · [Launch playbook](docs/launch-playbook.md)

![Reference demo: back-to-original workbench](demo/hui-yuan-tu/screenshots/02_叠加复核_反馈.png)

*Reference implementation: the **回原图 (Back-to-Original)** workbench, **v0.4 local upload prototype** — built-in images are **synthetic teaching illustrations** (not real patients); R1–R4 + R7–R9 implemented (developer + automated self-test; coverage is a subset — see “What was actually self-tested”); R5 partial; R6 real-user testing not run. Browser localStorage for audit/demo state; uploaded images stay in memory only and are never sent to a server; no backend/auth/real audit retention.*

![Demo state loop: original → overlay/review → review packet → acceptance self-test](docs/demo.gif)

*Demo state loop from the local prototype (demo data; screenshots; not a clinical system).*

---

## Why this exists

Most medical AI projects demo a **model**: a segmentation mask, a score, a chat reply. Then they hit the real wall:

- The doctor asks: *"Does the overlay cover the original image? Can I get back to the original in one click?"*
- The evaluator asks: *"What counts as done? What is the acceptance criterion?"*
- The department asks: *"If it flags the wrong thing, how do I give feedback? Who reviews it? Who is accountable?"*
- The builder asks: *"Can I run a small, safe pilot without real patient data?"*

**Adoption is a product problem, not a model problem.** It needs requirements, acceptance criteria, human-in-the-loop controls, feedback, escalation, evaluation, and a bounded first pilot. This kit packages that workflow for AI agents and humans.

It is **not** a clinical decision system, **not** a medical device, and **not** a prompt collection.

## Who it's for

- **AI engineers / indie builders / founders** building healthcare or medical agents: make your demo reviewable, testable, and safe before asking clinicians to use it.
- **Medical AI product managers / product interns**: a structured adoption brief → acceptance card → test plan → pilot plan.
- **Clinician-innovators and med students**: a concrete way to critique a medical AI prototype without real patient data.
- **Agent-skill users**: a domain-heavy skill that produces real artifacts, not just chat.

## What's inside

| Part | What you get |
|---|---|
| **[SKILL.md](SKILL.md)** | Core agent skill: 5 executable workflows (adoption brief, acceptance, test design, pilot plan, red-team) with decision rules and hard evidence boundaries. |
| **[references/](references/)** | Deep guides: acceptance cards, test plans, pilot plan, red-team, evidence boundary, China policy map (十五五 / AI+医疗卫生). |
| **[templates/](templates/)** | Copy-paste templates: adoption brief, machine-checkable `acceptance.json`, test record CSV, clinical review card. |
| **[scripts/validate_acceptance.py](scripts/validate_acceptance.py)** | Zero-dependency validator for acceptance cards: checks Given/When/Then, rollback/feedback/review tags, evidence status, demo/non-clinical boundaries, and flags overclaim words. |
| **[examples/hui-yuan-tu/](examples/hui-yuan-tu/)** | End-to-end worked example: clinical observation → adoption brief → R1–R8 acceptance → T1–T5 test plan → 30-day pilot. |
| **[examples/model-not-switched/](examples/model-not-switched/)** | Evidence-boundary worked example from an internal experiment note: 0.9148 vs 0.9155, reported p=0.535 — not significant, so we did not switch models. Sample count, aggregation, test method and raw record are **not yet verified**. |
| **[demo/hui-yuan-tu/](demo/hui-yuan-tu/)** | **v0.4 local upload prototype**: v0.3 workflow + **upload your own images** (white-light required; fluorescence/prediction/overlay optional; JPG/PNG/WebP; not DICOM). Uploads are shown from memory only (blob URLs): **not sent to a server, not written to localStorage, gone on reload**; upload mode hides demo disease/Dice labels and labels the packet as local upload / no real inference. Still: no real inference, no real patients, not clinical; see `docs/data-and-open-datasets.md`. |

## Quickstart (3 ways)

### 1. Click the demo (10 seconds)
Open [`demo/hui-yuan-tu/app/index.html`](demo/hui-yuan-tu/app/index.html) in Chrome/Edge — or the [product page](demo/hui-yuan-tu/index.html).
No server, no install, no network. Try: **叠加 → 回到原图 → 关叠加标记 → 标漏标/误标 → 需复核 → 生成上级复核包**.

### 2. Use the Skill in your agent (2 minutes)
Copy `SKILL.md`, `references/`, `templates/`, and `scripts/` into your agent's skills directory (any loader that reads `SKILL.md`; for example Codex/Claude Code/DSH-style skill folders — adapt to your loader's path). Then ask:

> Use `$medical-ai-adoption` to turn this clinical workflow into an adoption brief + R1–R8 acceptance card + T1–T5 test plan. Use only demo/simulated data. Read `references/acceptance-card.md` and `references/test-plan.md`. Run `scripts/validate_acceptance.py` on the JSON you produce.

See [docs/install.md](docs/install.md) for the folder layout and per-loader notes, and [docs/agent-compatibility.md](docs/agent-compatibility.md) for what was actually tested. **Loaded successfully in a DSH local skill runtime on 2026-12-20; Codex/Claude Code instructions are provided but not yet verified.**

### 3. Validate an acceptance card (30 seconds)
```bash
python scripts/validate_acceptance.py examples/hui-yuan-tu/acceptance.json
# repo integrity: links, skill frontmatter, offline demo guard, secrets, acceptance cards
python scripts/check_repo.py
# or run all checks
make validate test integrity
# unit tests only
python -m unittest discover -s scripts/tests -v
```
These checks pass locally. A GitHub Actions workflow is **not included** in this initial public push; run `make validate test integrity` locally (or add Actions later with a workflow-scoped token). Do not claim "CI passed".

## The 5 workflows

| Workflow | Input | Output | Guardrail |
|---|---|---|---|
| `adopt-brief` | clinical pain, observation notes, workflow | one-page Adoption Brief: roles, before/after, bottleneck, data boundary, success metrics, assumptions | observation ≠ interview; assumptions labelled |
| `write-acceptance` | brief + target workflow | R1–Rn acceptance criteria (Given/When/Then), tags for rollback/visibility/feedback/review | must be testable; no "clinically validated" claims |
| `design-test` | acceptance card | T1–T5 tasks, U1–Un record table, clinician review card, tentative targets | no fabricated results; R6 stays "not run" until run |
| `plan-pilot` | acceptance + setting | 30-day pilot plan: stages, roles, metrics, stop conditions, data rules | demo/desensitised data only; not a clinical trial |
| `red-team` | a claim / README / deck | evidence audit: what is demo vs user-tested vs clinically validated; can say / cannot say / next evidence | flags overclaims, small-sample p-values, "doctor approved", "1000 users" |

### What the skill refuses to do
- Invent doctors, users, hospitals, clinical validation, sample sizes, awards, or user counts.
- Call a demo "clinically validated" or "NMPA/FDA approved".
- Use real patient data; provide diagnosis or treatment advice.
- Turn a p-value above 0.05 into a "winner"; a non-significant difference is not a result.
- Pretend a rule-based helper is an LLM/agent, or that a front-end prototype is a deployed hospital system.

## Reference case: 回原图 (Back-to-Original)

The idea: in radiology AI, a clinician needs to compare the model's overlay with the original image — and needs to be able to **return to the original in one click**, hide the overlay, flag miss/false/covered areas, choose adopt / needs-review / reject, and hand a **review packet** to a senior reviewer.

What this kit gives you from that case:
- [Adoption brief](examples/hui-yuan-tu/adoption-brief.md) — from "where is the result / does the overlay cover the original / how do I report a deviation?" to a product brief.
- [Acceptance card](examples/hui-yuan-tu/acceptance.json) — R1–R9: R1–R4 + R7–R9 implemented (developer self-test; coverage is a subset — see below), R5 partial, **R6 not run**; demo data / local upload; non-clinical.
- [Test plan](examples/hui-yuan-tu/test-plan.md) — T1–T5, U1–U5, no fabricated results.
- [30-day pilot plan](examples/hui-yuan-tu/pilot-plan.md) — stages, metrics, stop conditions; **not started**.
- [Working demo](demo/hui-yuan-tu/) — **v0.4 local upload prototype**: v0.3 workflow + review inbox, audit log, metrics dashboard, JSON/CSV export, reset + **local image upload** (memory only; no real inference). Browser localStorage for audit/demo state; **no backend/auth/real audit retention**; built-in demo data; non-clinical.

### Why the built-in images look synthetic — and what real-data paths exist

The built-in images are **synthetic teaching illustrations** drawn for the workflow prototype (simplified jaw/teeth, painted overlay, blurred “fluorescence”), not real CT/CBCT/ICG. They are labelled demo data, but visually they still look like a student mock-up — a fair criticism. The demo also **does not run real AI inference**; 0.925/0.979/0.871 are demo numbers, not outputs on those images.

Real images are possible, but three distinct paths must not be mixed: (1) **open-licensed datasets** (mostly not jaw osteomyelitis; CC BY-NC-SA / registration / DUA apply); (2) **local user-uploaded images** — added in v0.4 for display/review only, never uploaded to a server; (3) **hospital-partner data with ethics, de-identification and annotations** — required to train a real target model. Our search found **no directly downloadable open paired white-light+ICG jaw-osteomyelitis dataset**; a 2026 400-case study says images are only available on reasonable request and its Zenodo release contains code only. See **[docs/data-and-open-datasets.md](docs/data-and-open-datasets.md)** and `docs/open-dataset-list.csv` for the dataset map (ToothFairy3, DENTEX, AbscessHeNe, STIR, TCIA, ORN, etc.), licenses, and the training roadmap.

**v0.4 local upload**: open the demo → **上传本机图像** → select white-light original (+ optional fluorescence/prediction/overlay) → tick authorization/de-identification confirmation → load. **No real inference is run**; prediction/overlay layers must be supplied by you. Uploads are blob URLs in memory only, never sent to a server, never written to localStorage; missing optional views are disabled; **restore demo / reload** returns to demo images. Not a DICOM viewer; not for diagnosis.

![Real-image upload demo: DENTEX val_15 panoramic X-ray with ground-truth annotation overlay, labelled NOT an AI prediction](docs/real-example/dentex-upload-demo.png)

*Real-image upload example: DENTEX validation `val_15` panoramic X-ray + DENTEX **ground-truth** annotation overlay (not AI prediction) loaded locally in v0.4. Screenshot and DENTEX-derived image: **CC BY-NC-SA 4.0**, separate from the MIT code license — see [docs/real-example/README.md](docs/real-example/README.md). Not jaw osteomyelitis/ICG; not model output; no clinical claim.*

**Demo loop (GIF, ~18s, 1200×725):** [docs/real-example/demo-v04.gif](docs/real-example/demo-v04.gif) — upload modal → uploaded overlay → back to original → feedback + needs-review → review packet → inbox → dashboard. Same DENTEX CC BY-NC-SA visual; no real inference. Also available with a 60-second narration script in the delivery folder `v64-发布作战/60秒demo/`.

Also see [model-not-switched](examples/model-not-switched/evidence-boundary.md): an **internal experiment note** reports same-batch simulation, UNet 0.9148 vs DualUNet 0.9155, paired test p=0.535 (not significant) → do not switch models; look for the largest disagreement cases first. **n, aggregation, test method and raw record are not yet verified**; it is an evidence-boundary worked example, not a verified clinical outcome.

### What was actually self-tested (2026-12-20, Chrome, developer + automated self-test)

**v0.2 manual self-test**: overlay → return to original (counter 0→1); overlay hide/restore; miss and false pins; needs-review; review packet open. Covered feedback, undo, clear and fluorescence view were implemented but not individually logged in that manual run.

**v0.3 automated E2E** (Chrome headless + CDP, Windows, 29/29 checks PASS; log in `examples/output-sample/e2e-v03-29of29.txt`): initial state, v0.3 label, overlay toggle/hide, return-to-original count, one **miss** feedback pin, needs-review, generate packet `PKT-001` (pending), mark reviewed inside packet, inbox list/toggle/reopen/open, dashboard stats & audit events, export-audit event logged, reset, `?demo=inbox`/`?demo=dashboard` presets, and no literal markdown residue.
**v0.4 automated E2E** (Chrome headless + CDP, 28/28 checks PASS; log `examples/output-sample/e2e-v04-28of28.txt`): consent required before loading; 4-layer upload via blob URLs; upload-mode source labels; demo Dice hidden; upload-mode back/hide/feedback; packet labels local upload / no real inference / no demo metrics; white-only upload blocks prediction; restore demo; reload resets to demo; no DICOM warning.
**Not covered by E2E**: prediction/fluorescence view switching; **covered** feedback; undo/clear; actual clipboard copy/download content; other browsers/devices; **real DICOM, real model inference, automatic PHI detection**. **R5 partial**; **R6 not run** — no real-user results, no clinician review yet.

So "R1–R4 + R7–R9 implemented (developer self-test)" means the features are implemented and the listed paths were self-tested; it does **not** mean every view/edge case was exercised. `examples/hui-yuan-tu/acceptance.json` records `self_test_coverage` explicitly.

## What this is NOT

- **Not a medical device**, **not clinically validated**, and not for diagnosis/treatment. Built-in images are synthetic illustrations; local uploads are display-only and never sent to a server.
- **Not a deployed hospital product**; no real patient data, no HIS/PACS integration.
- **Not a model training/eval benchmark.** Bring your own model; this kit focuses on the adoption layer around it.
- **Not a claim that a student project has clinical impact.** The reference demo is a design prototype with honest status labels.

If you need clinical evidence, you need the real path: clinician review, ethics/data governance, a pre-specified evaluation, regulatory assessment, and a supervised pilot. This kit helps you prepare the *product* questions before that; it does not replace that path.

## Repository map

```
.
├─ README.md / README.zh-CN.md
├─ SKILL.md                     # core agent skill (start here)
├─ agents/openai.yaml           # optional agent metadata
├─ references/                  # acceptance, test, pilot, red-team, evidence boundary, policy map
├─ templates/                   # adoption brief, acceptance.json, test-record.csv, clinical-review.md
├─ scripts/
│  ├─ validate_acceptance.py    # dependency-free validator
│  ├─ check_repo.py             # links / frontmatter / offline demo / secret / boundary checks
│  └─ tests/                    # unittest for validator
├─ examples/
│  ├─ hui-yuan-tu/              # worked example (R1–R8)
│  ├─ model-not-switched/       # evidence-boundary case
│  └─ output-sample/            # sample output files from the skill
├─ demo/hui-yuan-tu/            # clickable reference implementation (demo data)
├─ docs/                        # why adoption, install, agent compatibility, data & open datasets, launch playbook, cross-link
├─ .github/ISSUE_TEMPLATE/      # clinical review / bug / feature
├─ Makefile                     # validate / test / integrity / demo
├─ CHANGELOG.md
├─ CONTRIBUTING.md
├─ CODE_OF_CONDUCT.md
├─ LICENSE
└─ .gitignore
```

**Social preview:** `docs/social-preview.png` (1280×640) — use it in GitHub repo Settings → Social preview.

## Roadmap

- [x] v0.1: skill + templates + acceptance validator + reference demo + worked case
- [x] demo v0.3: review inbox + audit log + metrics dashboard + JSON/CSV export + Chrome CDP E2E 29/29 (local prototype; no backend/auth/real audit retention)
- [x] demo v0.4: local image upload (blob URLs; never sent to a server; not persisted) + upload-mode labels + E2E 28/28; open-dataset research in `docs/data-and-open-datasets.md`
- [x] DSH local skill loader tested (2026-12-20); [ ] v0.2: test more agent loaders; `adopt-brief` generator; more examples (radiology, pathology, triage); Chinese docs; demo GIF
- [ ] v0.4: backend API/DB/login/roles/server-side audit; real user tests + clinician review; optional LLM adapter; more policy maps
- [ ] **Wanted**: clinicians, med students, medical AI builders willing to review the kit or contribute a case. Open an issue → “Clinical/Product review”. Real critiques are more valuable than stars.

## Contributing / feedback

- **Clinicians/clinicians-to-be**: 15-minute review card in [`templates/clinical-review.md`](templates/clinical-review.md) — which need is real? which step is least realistic? what's missing?
- **Builders**: try the skill on your own workflow; open an issue with input/output; PRs welcome (see [CONTRIBUTING.md](CONTRIBUTING.md)).
- **No real patient data / hospital internal documents / personal data** in issues or PRs.
- This is a research/education project, not a company or hospital product. No institutional endorsement.

## Sources and context

- China: 十五五规划纲要 (2026-03-13) — "AI+" action, primary-care strengthening, county medical communities, digital health; 国卫办规划发〔2025〕30号 (2025-10-20) — vertical models/agents by 2027, universal primary-care assistance & broad imaging AI by 2030, evaluation/safety. See [references/policy-map.md](references/policy-map.md) (Chinese context; the kit itself is geography-agnostic).
- The kit does not claim any company/hospital partnership or clinical validation.

## License

MIT — see [LICENSE](LICENSE). Demo images are synthetic/demonstration data derived from the author's existing prototype; no real patient data.

---

**If this helps you ship safer medical AI, star/watch the repo and tell us what's missing. If you're a clinician or medical AI builder, we'd rather have one real critique than ten stars.**
