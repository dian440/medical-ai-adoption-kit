# Adoption Brief — 回原图 (Back-to-Original) imaging AI adoption workbench

**Stage:** prototype (v0.3 local product-grade prototype; demo data; browser localStorage only; no backend/auth/real audit retention)  
**Date:** 2026-12-20  
**Owner:** 孙浴滇 (SUN Yudien), 智能医学工程 2024级 / 2028届  
**Evidence label:** `DEMO` + `SELF-TEST`; no real users; no clinical validation  
**One-line:** make the AI overlay **reversible, hideable, feedback-able and reviewable** in a radiology workflow — so a clinician can safely compare, question and escalate.

## 1. Setting and users
- Setting: oral & maxillofacial / radiology imaging review (reference case: jaw osteomyelitis dual-modal prototype: white light + fluorescence ICG).
- Primary user: radiologist / oral & maxillofacial clinician. Secondary: senior reviewer, department lead, medical AI product manager.
- Before: AI output is shown as a static prediction/overlay; the clinician cannot easily get back to the unmodified original, cannot hide the overlay, and has no structured way to report a miss/false/covered region.
- After: four views (original / fluorescence / prediction / overlay); one-click return to original; overlay can be hidden; miss/false/covered pins and local records; adopt / needs-review / reject; a review packet for a senior reviewer; **review inbox** (PKT-001 pending → reviewed → reopened), **audit log**, **metrics dashboard**, **JSON/CSV export**, reset.
- Observed vs assumed: 2026.12 imaging-department observation (workstation, CT room, console, data room; **observation, not interview/trial**); three questions: where do I see the result / does the overlay hide the original / how do I report a deviation. The need itself is an **assumption** until clinician review.

## 2. Pain (why adoption fails)
- "Does the AI mark cover the original?" — an overlay without a one-click return to original breaks trust.
- "How do I compare?" — prediction and original need to be clearly separated and labelled.
- "How do I report a miss/false/covered region?" — no structured feedback = no learning loop.
- "Who reviews the uncertain case?" — no review packet / escalation = no accountability path.

## 3. What the AI does / does not do
- Does: displays precomputed demo prediction/overlay/fluorescence views; lets the user return to original, toggle overlay, record feedback, choose a disposition and generate a review packet.
- Does not: run real inference; diagnose; recommend treatment; connect to HIS/PACS; use real patient data; replace a clinician.
- Decision: human-in-the-loop; user can adopt, mark needs-review or reject; final decision remains with a qualified clinician.

## 4. Human controls
- Rollback: gold "回到原图" button or `R`; one click; label changes to 白光原图; counter increments.
- Visibility: four view tabs + overlay marker toggle; label shows current state; overlay off = original only.
- Feedback: miss / false / covered; click a point on the image; numbered pin; row with type/view/time/x-y; undo/clear.
- Escalation: needs-review + review packet (view, disposition, return count, model summary, feedback list, next step, boundary); copy/download .txt.
- Review loop (v0.3): packet enters a local inbox as PKT-001 (pending); a senior (demo role) can view and mark reviewed/reopen; events appear in the local audit log and dashboard. **Local-only; not a real audit/retention system.**
- Accountability: reference prototype only; not a deployed system; senior reviewer role is a design idea for future discussion.

## 5. Data boundary
- [x] demo / synthetic only
- [ ] desensitised — not used; requires governance
- [ ] real patient data — **not used; not covered by this kit**
- Storage: browser localStorage only; no upload; no backend; no real patient identifiers.

## 6. Success metrics (tentative; not collected)
- Adoption: return-to-original count/case; feedback markers/case; needs-review rate; reject rate; review-packet generation.
- Experience: task completion; time to return to original; ease 1–5; would-use-again 1–5; top changes.
- Safety: demo/non-clinical boundary visible; no real patient data; unresolved mis-mark cannot be escalated? (design question).
- Status: **not collected**; targets are tentative; R6 test not run. v0.3 automated E2E (29/29) is a self-test, not user data.

## 7. Evidence status

| Claim | Evidence existing | Label | Gap / next smallest evidence |
|---|---|---|---|
| one-click return to original works | demo app; manual self-test 2026-12-20 | SELF-TEST | 3–5 user tests |
| overlay can be hidden; original not covered | demo app; manual self-test | SELF-TEST | 3–5 user tests; clinician review |
| miss/false/covered feedback + review packet works | demo app; manual self-test | SELF-TEST | 3–5 user tests; clinician review of packet fields |
| clinicians need these controls | observation + assumption | ASSUMPTION | 1–2 clinician prototype reviews |
| the model is trustworthy / clinically effective | **none** | NOT CLAIMED | scientific/clinical evidence is separate; demo only |

## 8. Risks, non-goals and boundary
- Risks: over-trust/automation bias; missing a true lesion; feedback stored only locally; role/accountability undefined; no interoperability; data leakage if real data were used; a user may mistake demo for clinical output.
- Non-goals: diagnosis, treatment recommendation, autonomous action, EHR integration, clinical validation, regulatory submission.
- **Boundary:** local product-grade prototype (browser localStorage; no backend/login/real audit retention); demo data; precomputed output; not a medical device; not clinically validated; no real patient data; R6 real-user testing not run.
