# Output samples

These are examples of what the skill produces; all cases use **demo data** and **no real patients**.

- `adoption-brief.md` — see `../hui-yuan-tu/adoption-brief.md` (full worked example).
- `acceptance.json` — see `../hui-yuan-tu/acceptance.json` (R1–R6; validated by `scripts/validate_acceptance.py`).
- `test-plan.md` — see `../hui-yuan-tu/test-plan.md` (T1–T5; not run).
- `pilot-plan.md` — see `../hui-yuan-tu/pilot-plan.md` (not started).
- `red-team-sample.md` — below.

## Red-team sample — auditing a typical medical AI README

| Claim as written | Actual evidence | Label | Can say | Must not say | Next evidence |
|---|---|---|---|---|---|
| "AI-powered diagnostic system with 98% accuracy" | demo sample; no dataset details | DEMO | "research prototype; demo output; not a clinical diagnostic device" | "98% accurate", "diagnostic system" | dataset/n, metric definition, external validation plan |
| "Doctor-approved workflow" | 1 informal chat, not recorded | NONE | "we spoke with one clinician informally; not a review" | "doctor-approved" | recorded clinician review (n, date, role, consent) |
| "Used by 1,000 users" | none | NONE | "no real users yet" | "1,000 users" | real usage record/consent |
| "p=0.06, near significant improvement" | same-batch simulation, small n | DEMO | "numerical difference observed; not statistically significant at 0.05" | "near significant", "improved" | pre-specified analysis; sample size |
| "HIPAA-compliant" | local static page | NONE | "no real patient data is used; no backend" | "HIPAA-compliant", "secure enterprise system" | data protection review |
