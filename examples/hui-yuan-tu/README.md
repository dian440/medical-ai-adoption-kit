# 回原图 (Back-to-Original) — worked example

This folder shows the full adoption workflow for the reference demo in `demo/hui-yuan-tu/`:

1. [adoption-brief.md](adoption-brief.md) — pain → users/workflow → human controls → data boundary → evidence status.
2. [acceptance.json](acceptance.json) — **v0.3, R1–R8**: R1–R4 + R7–R8 implemented (developer + automated self-test), R5 partial, R6 not run; data boundary; non-clinical. Validate with:
   ```bash
   python scripts/validate_acceptance.py examples/hui-yuan-tu/acceptance.json
   ```
3. [test-plan.md](test-plan.md) — T1–T5, U1–U5 blank, clinician review; **not run**.
4. [pilot-plan.md](pilot-plan.md) — 30-day bounded plan; **not started**.

## What is real here
- **v0.3 local product-grade prototype**: the v0.2 workflow plus review inbox (PKT-001), audit log, metrics dashboard, JSON/CSV export, reset. Browser localStorage only; no backend/auth/real audit retention.
- v0.2 manual self-test of the core path; v0.3 Chrome CDP automated E2E **29/29 checks PASS** (log in `../output-sample/e2e-v03-29of29.txt`). Coverage is a **subset**: fluorescence view, covered feedback, undo/clear, and actual downloaded file contents were not individually exercised; see `acceptance.json` → `self_test_coverage`.
- Observation of an imaging-department environment (not interview/trial); see the broader case study outside this repo.

## What is NOT real / not claimed
- No real users/medical students tested it yet (R6 not run).
- No clinician review yet.
- No clinical validation; no real patient data; not a medical device; not a hospital deployment.
- The model numbers are demo data; the 0.9148/0.9155 case is simulation only (see `../model-not-switched/`).

## Try it
Open `../../demo/hui-yuan-tu/app/index.html` (Chrome/Edge, v0.3). Try:
**叠加 → 回到原图 → 关叠加标记 → 标漏标 → 需复核 → 生成复核包 → 标记已复核 → 复核收件箱 → 数据看板 → 导出 → 重置**.

If you are a clinician/clinical teacher: use `../../templates/clinical-review.md` (15 min, no patient data). We want the least-realistic step, not praise.
