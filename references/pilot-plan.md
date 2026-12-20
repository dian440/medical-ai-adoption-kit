# 30-Day Pilot Plan — a bounded first trial, not a clinical trial

Use this after the adoption brief, acceptance card and usability/clinician review are done. Status default: **not started**.

## 1. Scope
- One workflow, one department/team, one owner (clinical lead), one product owner.
- **Demo, synthetic or desensitised data only.** If a real patient is involved, stop: this is not the pilot for this kit. Refer to hospital research/ethics/data governance.
- No diagnosis/treatment claim. The pilot evaluates workflow, usability, feedback and trust — not clinical efficacy.
- Write the stop conditions *before* starting.

## 2. 30 days (4 weeks)

| Week | Activity | Output | Boundary |
|---|---|---|---|
| W1 scope | Confirm setting/roles (oral & maxillofacial / radiology / county imaging — or your local equivalent); walk through the workflow; sign-off on data rules | one-page scope confirmation | demo data only; no real patients |
| W2–W3 replay | 5–10 **demo/simulated** cases replayed; users complete: overlay → back to original → hide overlay → mark miss/false → needs-review → review packet | per-case task log; stuck-point list | not clinical diagnosis; no real patient data |
| W4 review | Review metrics; decide continue / modify / stop; identify needed privacy/IT/compliance review | review memo; v0.x requirements | do not claim clinical effect |

## 3. Metrics (pre-register; targets are tentative)
- Adoption / use: return-to-original count per case; feedback markers per case (miss/false/covered); needs-review rate; reject rate; review-packet generation rate.
- Experience: task completion; time to return-to-original; ease 1–5; would-use-again 1–5; top 3 changes.
- Safety / boundary: demo/desensitised data only; any real patient identifier present? any user misreading demo as clinical result? any mark that cannot be reviewed?
- Compare v0.x → v0.y (same task, same case set) where possible.

## 4. Stop / exit conditions (any one)
- Any real patient data appears (data risk).
- Clinicians believe it is untrustworthy or there is no real use scenario.
- No department owner or no privacy/IT/compliance support.
- Unresolved mis-marks cannot be reviewed/escalated.
- The team starts making claims the evidence cannot support.

## 5. What to write after the pilot
- Completed: x/5–10 demo cases; which tasks; what failed; what changed in v0.x.
- Do **not** write: "clinically validated", "reduced diagnostic error", "hospital adopted" unless there is a separate real study/contract/regulatory process.
- If a real clinical study is needed: that's a separate protocol with ethics approval, data protection and regulatory review; this kit only prepares the product/adoption layer.

## 6. Reference
`examples/hui-yuan-tu/pilot-plan.md` is a **draft, not started**. It uses demo data only. Do not present it as completed.
