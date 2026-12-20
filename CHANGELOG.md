# Changelog

## Unreleased — demo v0.3 (2026-12-20)

### Added
- Demo upgraded from v0.2 to **v0.3 local product-grade prototype**: review inbox (`PKT-001` pending → reviewed → reopened), local audit log, metrics dashboard, audit JSON / metrics CSV export, reset all demo data, packet status in the review packet.
- `examples/output-sample/e2e-v03-29of29.txt` — Chrome CDP automated E2E log, **29/29 checks PASS**.
- `R7` (review inbox) and `R8` (audit/dashboard/export/reset) added to `examples/hui-yuan-tu/acceptance.json`; `version` 0.3; `self_test_coverage` updated.
- New screenshots `v03_01_工作台.png`, `v03_02_数据看板.png`, `v03_03_复核收件箱.png`; demo landing page updated to v0.3.

### Boundaries
- Browser localStorage only; **no backend / login / roles / real audit retention**; clearing browser data loses records.
- Demo data; non-clinical; not a medical device; no real patients/HIS/PACS; **R6 real-user testing not run**; no clinician review.
- E2E is a self-test on one browser/OS and a subset of paths (not prediction/fluorescence, covered/undo/clear, actual downloaded file contents). E2E pass ≠ user usability/clinical safety.

## Unreleased — demo v0.4 + real-image research (2026-12-20)

### Added
- **Local image upload** (v0.4): white-light original (required) + optional fluorescence / prediction / overlay; JPG/PNG/WebP; **not DICOM**; authorization/de-identification consent required; images displayed from `blob:` URLs **in memory only** — never sent to a server, never written to localStorage; restore demo / reload returns to demo images; missing optional views are disabled.
- Upload-mode honesty: source labels switch to 本机上传图像 / 未上传服务器 / 未运行推理; the right card switches from AI 分析摘要 to **图像与图层** (用户上传图层; 白光原图 已加载, 叠加层/预测层 已上传/未提供) and hides demo disease/Dice numbers; the review packet labels local upload and no real inference; upload mode footer boundary updated.
- `docs/data-and-open-datasets.md` + `docs/open-dataset-list.csv`: open datasets (ToothFairy3, DENTEX, AbscessHeNe, STIR, TCIA, etc.), licenses, why no open paired jaw-osteomyelitis dataset was found, and a staged real-data/training roadmap; product references (Pearl, Overjet, Aidoc, etc.).
- `examples/output-sample/e2e-v04-28of28.txt` (Chrome CDP E2E 28/28 PASS), v04 screenshots, R9 in `examples/hui-yuan-tu/acceptance.json`.
- Demo landing page updated to v0.4; README explains built-in synthetic illustrations and the three real-data paths.
- **Final UI/polish (post user screenshot feedback):** upload mode right card replaced by 图像与图层 (no empty dice dashes); top pill “用户上传 · 非临床验证”; view subtitles de-AI'd; review packet modal header switches to 上级复核包（本机上传） with local-upload copy; generic next-step; screenshots at 1600×900 without toast; `docs/real-example/demo-v04.gif` (7-frame real-image demo loop) and `dentex-upload-demo.png`; repository About description fixed (ASCII) and updated to v0.4.

### Boundaries
- **No real AI inference** in v0.4: prediction/overlay must be supplied by the uploader; not a DICOM viewer; no automatic PHI detection; uploader responsible for authorization/de-identification.
- Built-in images remain synthetic teaching illustrations; no open dataset images are bundled in this repo (licenses vary; some are NC/SA/DUA).
- R6 real-user testing not run; no clinician review; no clinical validation; not a medical device; no backend/auth/real audit retention.

## v0.1 — 2026-12-20 (initial public draft)

### Added
- `SKILL.md` — agent-agnostic skill with 5 workflows: `adopt-brief`, `write-acceptance`, `design-test`, `plan-pilot`, `red-team`; hard evidence-boundary rules.
- `references/` — acceptance card, test plan, 30-day pilot plan, red-team, evidence boundary, China policy map.
- `templates/` — adoption brief, machine-checkable `acceptance.template.json`, blank test record CSV, clinician review card.
- `scripts/validate_acceptance.py` — dependency-free validator: required fields, Given/When/Then, core tags (`rollback`, `visibility`, `feedback`, `review`), allowed statuses, sample-size requirement for `user_tested` / `clinician_reviewed`, data-boundary checks, overclaim scanning (with negation support); 8 unit tests.
- `scripts/check_repo.py` — integrity check: required files, SKILL.md frontmatter, agent metadata, markdown links, acceptance cards, README boundary phrases, offline-demo guard, secret scan; passes with honest `not_run` warnings only.
- `Makefile` — local reproducible checks (`validate`, `test`, `integrity`, `demo`). A GitHub Actions workflow was deliberately left out of the initial public push (publisher token lacked `workflow` scope); local checks pass.
- `examples/hui-yuan-tu/` — worked example: adoption brief → R1–R6 acceptance → T1–T5 test plan → 30-day pilot (not started).
- `examples/model-not-switched/` — evidence-boundary case: 0.9148 vs 0.9155, p=0.535; do not switch models.
- `demo/hui-yuan-tu/` — clickable reference implementation (demo data; non-clinical; R1–R4 developer self-test, R5 partial, R6 not run).
- `docs/` — why adoption, install, 30-day launch playbook, launch posts, cross-link from the existing career-planning skill.
- **Local skill-loader test (2026-12-20):** installed to the DSH local skills folder; runtime discovered `medical-ai-adoption` and loaded `SKILL.md` successfully. Documented in `docs/agent-compatibility.md`; Codex/Claude Code loaders remain unverified.
- `docs/social-preview.png` (1280×640 GitHub social preview) and `docs/demo.gif` (README state loop).
- **DSH dogfood run (2026-12-20):** a DSH subagent loaded the skill and ran the `red-team` workflow on this README; output saved at `examples/output-sample/red-team-dsh-run.md` (AI runtime self-test, not clinician/user review). Findings adopted: tagline softened to a working premise; p=0.535 case labeled internal/unverified; "safe first pilot" → bounded pilot plan (not started); added explicit `self_test_coverage` and "What was actually self-tested"; fixed test-plan citation and `user_tested` naming; removed unverified CI claims from the public push.
- `.github/ISSUE_TEMPLATE/` — clinical review, bug, feature.
- `README.md` (EN) + `README.zh-CN.md` (中文); `agents/openai.yaml`; MIT license; contributing; code of conduct.

### Known limitations / boundaries
- Demo data only; no real patients; not a medical device; no clinical validation; no hospital deployment; no HIS/PACS.
- R6 (3–5 real users) is **not run**; no clinician review yet; no pilot.
- Rule-based helper in the demo is not an LLM/agent; no real inference.
- Agent-loader compatibility is designed, not exhaustively tested; see `docs/install.md`.
- v0.1 is a skill + kit + demo, not a benchmark/dataset/model.

### Next (v0.2)
- Test with at least 2 agent loaders; collect real feedback from 5–10 users; fix.
- Add more worked examples (e.g. pathology/triage) and a Chinese quickstart video.
- Add an adoption-brief generator or a small audit helper; keep no-dependency.
- Publish real user/clinician review results only when they exist; never invent.
