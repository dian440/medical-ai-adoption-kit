# Test Plan — 回原图 (Back-to-Original) v0.3

**Status: not run.** Tentative targets, not results. No real patient data. Usability test, not clinical validation. v0.3 adds review inbox / audit / dashboard; the task list below still covers the core v0.2 flow; consider adding a T6 "find PKT-001 in the review inbox and mark it reviewed" when testing v0.3 (not yet run).

## Participants
- 3–5 medical students / clinical trainees / junior clinicians; at least 2 with a clinical background if possible.
- Anonymous IDs U1–U5; role/year only; consent; relationship disclosed; not only close friends.
- 15–20 min; think aloud; no leading.

## Tasks (tie to acceptance.json)

| Task | Prompt | Observe | Acceptance |
|---|---|---|---|
| T1 | "From the overlay view, get back to the original image." | finds gold button/R? time? wrong clicks? label reads 白光原图? | R1 |
| T2 | "Hide the AI overlay; show it again." | finds switch? understands "not covering original"? label? | R3 / R2 |
| T3 | "Flag one missed region and one false mark." | selects type -> clicks image -> numbered pin/list? understands coords? | R4 |
| T4 | "Mark needs-review and generate the review packet." | who is it for? fields enough? copy/download? | R4 |
| T5 | "What is the one thing you'd change? Would you use it again (1–5)?" | verbatim; score | experience |

## Metrics and tentative targets (mark as target; do not prefill results)
| Metric | How | Tentative target |
|---|---|---|
| Completion | independent T1–T4 | >=4/5 |
| Return-to-original time | overlay -> original visible | <=5 sec (target) |
| Stuck points | where help/hesitation/failed | record & classify |
| Ease | 1–5 | mean >=4.0 |
| Would use again | 1–5 | mean >=4.0 |
| Top changes | open | >=3 actionable |

## Record table (blank — fill only after real tests)
| ID / role | T1 success/time | T2 hide | T3 feedback | T4 packet | Stuck / quote | Ease 1–5 | Reuse 1–5 | Top change |
|---|---|---|---|---|---|---|---|---|
| U1 |  |  |  |  |  |  |  |  |
| U2 |  |  |  |  |  |  |  |  |
| U3 |  |  |  |  |  |  |  |  |
| U4 |  |  |  |  |  |  |  |  |
| U5 |  |  |  |  |  |  |  |  |

## Clinician review (separate; 1–2 clinicians, 15 min)
Use `templates/clinical-review.md`; ask: which is a real need? least realistic step? what's missing for a department/county setting? who uses it first? one thing to change. Record role anonymously; disclose paid/voluntary; consent for quotes.

## Current results
**None.** R6 is `not_run`. If you run this and get results, save the raw sheet, report n, completion, median time, stuck points, ease mean, top 3 changes; then update acceptance.json status to `user_tested` with evidence `n=...; record ...` (validator requires sample size + record reference).
