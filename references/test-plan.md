# Test Plan — usability + clinician review without faking evidence

Two different questions:
- **Usability test**: can a human complete the workflow with the demo? (3–5 medical students / junior clinicians; 15–20 min)
- **Clinician review**: is this real, believable, safe? (1–2 clinicians/clinical teachers; 15 min)

Neither is a clinical trial or clinical validation. Say that in every artifact.

## 1. Usability test design (T1–T5)

- Participants: 3–5 medical students / clinical trainees / junior clinicians; ≥2 with clinical background if possible; not only close friends.
- Anonymous IDs U1–Un; role/year only; consent; relationship disclosed; no real patient data.
- Think aloud; 15–20 min; no leading.
- Tasks tied to acceptance IDs:

| Task | Prompt | Observe | Acceptance |
|---|---|---|---|
| T1 | "Get back to the original image from overlay." | Finds back-to-original? time? wrong clicks? label? | R1 |
| T2 | "Hide the AI overlay; show it again." | Finds toggle? understands "not covering original"? | R3 / R2 |
| T3 | "Flag one missed region and one false mark." | Selects type → clicks image → pin/list appears? understands coordinates? | R4 |
| T4 | "Mark 'needs review' and generate the review packet." | Understands who uses packet? fields enough? copy/download? | R4/review |
| T5 | "What is the one thing you'd change? Would you use it again (1–5)?" | Verbatim; score | experience |

Suggested metrics: completion (T1–T4), time to return-to-original (target ≤5 s), stuck points, ease 1–5, would-use-again 1–5, top changes. **Tentative targets**, not results.

Record table: `templates/test-record.csv`. **Leave U1–Un blank until real tests happen.** Do not prefill times/scores or invent quotes.

## 2. Clinician review card (1–2 clinicians)

Questions to ask (see `templates/clinical-review.md`):
1. Which of these is a real need? (rank: rollback / overlay hide / miss-false-covered feedback / review packet / none) Why? What setting?
2. Which step is least realistic or least trustworthy? Why?
3. What is missing before a department / county hospital would use it? (data, workflow, training, compliance, integration, accountability)
4. Who would use it first? Medical students / junior clinicians / primary-care imaging? In what setting?
5. One thing to change first. Would you look at v0.3?

Record: date, anonymous role, setting, direct quotes, relationship/paid disclosure. **Do not write "doctors approved" or "clinical validation".** A single clinician's opinion is `clinician review (n=1)` — valuable, not validation.

## 3. Evidence ladder (put the right label on it)

| Level | What it means | Allowed phrase | Not allowed |
|---|---|---|---|
| Demo | synthetic/illustrative data; precomputed output | "demo data" | "real case", "clinical data" |
| Developer self-test | you clicked it yourself | "implemented; developer self-test" | "user tested", "validated" |
| Usability test | 3–5 people tried it | "usability test n=3–5 (non-clinical)" | "user validation", "clinical validation" |
| Clinician review | 1–2 clinicians gave feedback | "clinician prototype review n=1–2" | "clinician approved", "clinically validated" |
| Clinical study | pre-specified protocol, ethics, real patients | only if actually done | never for a demo |
| Regulatory | NMPA/FDA/CE etc. | only with certificate/registration | "approved" without it |

## 4. Before / after a test

- Before: write the tasks, targets, and blank record table; state "not run".
- After: keep all rows (including failed tasks); report completion x/n, median time, top stuck points, ease mean, top 3 changes; show v0.x → v0.y changes.
- If you can't test: say **"R6 not run"**. That is more credible than a vague "doctors say it's great".
- Paid reviewers: disclose "paid expert review" in the artifact. Do not imply endorsement/partnership.

## 5. Mapping to the reference case

`examples/hui-yuan-tu/test-plan.md` contains T1–T5/U1–U5, status **not run**; `examples/hui-yuan-tu/pilot-plan.md` is **not started**. Use these as templates, not as results.
