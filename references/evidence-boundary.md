# Evidence Boundary — what you can say, what you cannot

A short language policy for medical AI demos. If you remember one rule: **the reader's inference is your responsibility.**

## 1. The four labels to put on every artifact
- `DEMO` — synthetic/illustrative/precomputed data; not real patients.
- `SELF-TEST` — the author tested it; not user testing.
- `USER-N` — n real people tried it (non-clinical usability).
- `CLIN-REVIEW-N` — n clinicians gave feedback; not clinical validation.
- `CLINICAL` / `REGULATORY` — only if actually done (protocol/ethics/certificate).

## 2. Can say / cannot say

| Situation | Can say | Cannot say |
|---|---|---|
| Front-end prototype; demo data | "interactive prototype; demo data; R1–R4 implemented (developer self-test); R6 not run" | "product launched", "hospital deployed", "clinically validated" |
| A p=0.535 result; Δ=0.0007 | "same-batch simulation; difference 0.0007; p=0.535, not significant; chosen not to switch" | "our model is better", "significant improvement", "0.0007 proves..." |
| Usability test n=3 | "usability test n=3 (medical students; non-clinical); completion 2/3; top blockers..." | "users love it", "validated by users", "clinical evidence" |
| A clinician looked at it | "clinician prototype review n=1 (paid/voluntary; disclosed); feedback: ..." | "doctor-approved", "clinician endorsement", "clinically validated" |
| No real users | "R6 not run; no real-user results" | "many users", "doctors say", "used in hospitals" |
| Rule-based helper | "rule-based assistant; not an LLM/agent" | "AI agent", "LLM-powered" |
| Front-end only | "local browser prototype; no backend/audit; no real patient data" | "secure enterprise system", "HIPAA/compliant", "integrated with HIS/PACS" |
| Paid expert | "paid expert consultation/review (disclosed)" | "advisor", "partner", "official endorsement" |
| AI-assisted coding | "AI-assisted coding; author defined requirements/tests/edits" | "fully hand-coded", "no AI used" |

## 3. Worked case: 0.0007 that we did not turn into a win
- Same-batch simulation: single-branch UNet mean Dice **0.9148**; dual-branch DualUNet **0.9155**; Δ **0.0007**; paired test **p=0.535** — not significant.
- Decision: **do not switch models**; evidence is insufficient. Next: find the samples with the largest disagreement; check boundary vs whole-image differences; ask clinical/algorithm review.
- Boundary: **same-batch simulation only; not clinical validation; 0.0007 is not a result.** Sample size / metric definition / test details must be stated from raw records; if not available, say "not yet verified".
- Why include it in this kit: it is a textbook case of **"a number is not an outcome"**. Red-teaming your own result is part of adoption.

## 4. A useful sentence structure
> "We built [artifact]. At this stage it is [label: demo/prototype/self-test]. Evidence: [what exists]. Not yet: [users/clinical/regulatory]. Next smallest evidence: [one review / 3–5 user tests / sample details]."

This is not under-selling. It is **the only version that survives a follow-up question**.

## 5. Privacy & data
- No real patient images, names, IDs, dates, hospital internal screenshots, or identifiable clinician/patient data in prompts, repos, issues, README screenshots or demos.
- If a real pilot is ever considered: separate ethics/data-governance/regulatory process; not this kit.
- Screenshots of a demo should retain "DEMO / not clinical" labels where practical.

## 6. Evidence upgrades (smallest first)
1. Write down current status honestly (DEMO/SELF-TEST).
2. Add a blank test card; get 3–5 real users → `USER-N`.
3. Ask 1–2 clinicians to review the prototype → `CLIN-REVIEW-N` (disclose paid/relationship).
4. Fix 2–3 issues; document v0.x → v0.y.
5. Only then consider a bounded pilot; clinical study/regulatory is a much later, separate path.
