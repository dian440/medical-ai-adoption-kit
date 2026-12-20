# 回原图 (Back-to-Original) — worked example

This folder shows the full adoption workflow for the reference demo in `demo/hui-yuan-tu/`:

1. [adoption-brief.md](adoption-brief.md) — pain → users/workflow → human controls → data boundary → evidence status.
2. [acceptance.json](acceptance.json) — **v0.4, R1–R9**: R1–R4 + R7–R9 implemented (developer + automated self-test), R5 partial, R6 not run; data boundary; non-clinical. Validate with:
   ```bash
   python scripts/validate_acceptance.py examples/hui-yuan-tu/acceptance.json
   ```
3. [test-plan.md](test-plan.md) — T1–T5, U1–U5 blank, clinician review; **not run**.
4. [pilot-plan.md](pilot-plan.md) — 30-day bounded plan; **not started**.

## What is real here
- **v0.4 local upload prototype**: the v0.3 workflow (review inbox PKT-001, audit log, metrics dashboard, JSON/CSV export, reset) plus **upload of your own images** (white-light required; fluorescence/prediction/overlay optional; JPG/PNG/WebP; not DICOM) shown from memory only — never sent to a server, never written to localStorage, gone on reload. No real inference.
- v0.2 manual self-test of the core path; v0.3 Chrome CDP E2E **29/29 PASS**; v0.4 Chrome CDP E2E **28/28 PASS** for local upload (logs in `../output-sample/`). Coverage is a **subset**: prediction/fluorescence switching, covered feedback, undo/clear, actual downloaded file contents, real DICOM, real inference, and PHI auto-detection were not exercised; see `acceptance.json` → `self_test_coverage`.
- Observation of an imaging-department environment (not interview/trial); see the broader case study outside this repo.

## What is NOT real / not claimed
- No real users/medical students tested it yet (R6 not run).
- No clinician review yet.
- No clinical validation; no real patient data; not a medical device; not a hospital deployment.
- The model numbers are demo data; the 0.9148/0.9155 case is simulation only (see `../model-not-switched/`).

## Try it
Open `../../demo/hui-yuan-tu/app/index.html` (Chrome/Edge, v0.4). Try:
**叠加 → 回到原图 → 关叠加标记 → 标漏标 → 需复核 → 生成复核包 → 标记已复核 → 复核收件箱 → 数据看板 → 导出 → 重置**.
Or click **上传本机图像** to load your own authorized/de-identified JPG/PNG/WebP layers (memory-only; no real inference; not DICOM).

If you are a clinician/clinical teacher: use `../../templates/clinical-review.md` (15 min, no patient data). We want the least-realistic step, not praise.
