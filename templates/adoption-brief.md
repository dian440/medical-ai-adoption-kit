# Adoption Brief — [workflow / product name]

**Stage:** `concept` / `prototype` / `self-test` / `user-tested` / `not started`  
**Date:** YYYY-MM-DD  
**Owner:** name / role  
**Evidence label:** `DEMO` / `SELF-TEST` / `USER-N` / `CLIN-REVIEW-N` / `NOT RUN`  
**One-line:** [What workflow do you make safer / easier to adopt?]

## 1. Setting and users
- Setting: e.g., oral & maxillofacial surgery / radiology / county imaging centre / medical education.
- Primary user: [role]. Secondary: [senior reviewer / dept lead / IT / patient].
- Current workflow, before → after AI: [3–5 steps].
- What we observed vs assumed: observation (date, setting, count) / interview / public report / assumption.

## 2. The pain (why adoption fails)
- [Pain 1 — in the user's words if possible]
- [Pain 2]
- [Pain 3]
- Why now: [policy / workflow change / cost / error / capacity] — cite source + date; goal ≠ result.

## 3. What the AI does / does not do
- Does: [e.g., shows overlay + prediction for a demo image]
- Does not: [diagnose, make treatment decisions, connect to HIS/PACS, use real patient data]
- Decision: human-in-the-loop? who can override / reject / escalate?

## 4. Human controls (must be explicit)
- Rollback / return to original: [how, one action?]
- Visibility: [can the AI layer be hidden? label shows state?]
- Feedback: [miss / false / covered? who reads it?]
- Escalation / review: [needs-review → who reviews? what is in the packet?]
- Accountability: [who is responsible for the final decision?]

## 5. Data boundary
- [ ] demo / synthetic only
- [ ] desensitised (with governance approval — separate process)
- [ ] real patient data — **stop: this kit does not cover real patient data; needs ethics/data governance**
- Storage: [local browser / no upload / server]. No patient identifiers.

## 6. Success metrics (tentative targets; not results)
- Adoption: return-to-original count/case; feedback markers/case; needs-review rate; reject rate; review-packet generation.
- Experience: task completion; time; ease 1–5; would-use-again 1–5; top changes.
- Safety: data boundary; unresolved mis-marks; user misunderstanding (demo seen as clinical?).
- Status: `not collected` until real tests. Do not prefill.

## 7. Evidence status

| Claim | Evidence existing | Label | Gap / next smallest evidence |
|---|---|---|---|
| [e.g., one-click back to original works] | [demo file / self-test date] | SELF-TEST | [3–5 user tests] |
| [e.g., doctors need this] | [observation only] | ASSUMPTION | [1 clinician review] |
| [e.g., non-clinical] | [page labels] | DEMO | [keep] |

## 8. Risks, non-goals, boundary
- Risks: [data privacy, over-trust, automation bias, false negatives, workflow disruption...]
- Non-goals: [no diagnosis, no treatment, no autonomous action, no EHR integration...]
- **Boundary:** This is a [prototype/demo], not a medical device and not clinically validated. No real patient data.
