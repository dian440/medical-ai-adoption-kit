---
name: medical-ai-adoption
description: Turn a clinical pain or medical AI demo into an adoption brief, testable acceptance criteria, usability/clinical review plan, 30-day pilot plan, and evidence-boundary audit. Use when building, reviewing or pitching medical AI / clinical agents, when a medical AI demo needs requirements, acceptance tests, human-in-the-loop / rollback / feedback / escalation design, or when auditing claims about clinical validation, users or model results. Not for diagnosis, treatment, or real patient data.
---

# Medical AI Adoption Kit — Skill

**Goal:** help a medical AI builder, product manager, clinician-innovator or med student move from *"the model works in a demo"* to *"a clinician can safely evaluate, use, give feedback on, and escalate this workflow."*

The output is **adoption artifacts**, not clinical advice. The skill is agent-agnostic: markdown + JSON + a dependency-free Python validator.

## Hard rules (never violate)

1. **No invented evidence.** Never invent doctors, users, hospitals, clinical validation, awards, sample sizes, user counts, quotes or pilot results. Mark every claim as `demo`, `assumption`, `developer_self_test`, `user_tested`, `clinician_reviewed`, or `clinically_validated`; the last two require explicit evidence and must never be assumed. (In `acceptance.json`, the status values are `implemented_self_test` / `partial` / `not_run` / `planned` / `user_tested` / `clinician_reviewed`.)
2. **No clinical claims from a prototype.** A front-end demo, synthetic image, rule-based helper or single-case simulation is **not** clinical validation, not a medical device, and not a hospital deployment. Say so.
3. **No real patient data.** Ask for demonstration / desensitised / simulated data only. Refuse real patient records, hospital internal documents, or identifiable clinician/patient data in issues, prompts or artifacts.
4. **Statistics are not marketing.** A p-value > 0.05 (e.g. 0.535) is **not** a win; a difference of 0.0007 is not a "better model". Report sample size, metric definition and test method — or say "not yet verified". Never turn an underpowered result into a claim.
5. **No fake Agent/LLM.** Never call a rule-based helper a model/agent; never claim a tool call or evaluation that did not happen.
6. **No diagnosis/treatment advice.** If asked for clinical decisions, redirect to: "this kit designs the adoption workflow; diagnosis requires a qualified clinician and regulated process."
7. **Disclose relationships.** Paid consults, advisor roles or assistance from AI coding tools must be labelled honestly (e.g. "paid expert review", "AI-assisted coding").

## Intake (ask at most 3–5 questions at a time)

- What is the **clinical workflow** and who is the **user** (role, setting: tertiary / county / primary / lab / surgical)? What happens **before / after** the AI step?
- What is the **pain** (observed? interviewed? assumed?) and **what evidence** exists (observation notes, screenshots, demo, prototype, real users)?
- What **data** can be used? (demo/synthetic/desensitised; never real patient data here)
- What is the **stage** (concept / clickable prototype / offline model / pilot) and the **target decision** (accept/reject, review, prescribe, schedule...)?
- What **claim** are we preparing (README, deck, demo, study) and what would make it **dishonest**?

If the user has no evidence yet, say so and design a **minimal evidence sprint** rather than inventing results.

## Choose one mode

| Mode | Use when | Read |
|---|---|---|
| **A. `adopt-brief`** | starting from a pain/observation; need one-page product brief | `references/acceptance-card.md`, `templates/adoption-brief.md` |
| **B. `write-acceptance`** | need testable requirements R1–Rn | `references/acceptance-card.md`, `templates/acceptance.template.json`, `examples/hui-yuan-tu/acceptance.json` |
| **C. `design-test`** | need T1–T5 usable test + U1–Un record + clinician review | `references/test-plan.md`, `templates/test-record.csv`, `templates/clinical-review.md` |
| **D. `plan-pilot`** | need a bounded 30-day pilot / metrics / stop conditions | `references/pilot-plan.md` |
| **E. `red-team`** | auditing a README/claim/demo for evidence overreach | `references/red-team.md`, `references/evidence-boundary.md` |

If unclear, start with **E (red-team)** to establish the evidence baseline, then **A → B → C → D**.

## Output contracts

### A. Adoption Brief (one page)
1. **Title** + stage badge (`concept` / `prototype` / `pilot` / `not started`).
2. **Users & setting** — role(s), workflow step, environment; what is observed vs assumed.
3. **Before → after** — current workflow vs with AI; who does what.
4. **Pain / why now** — clinical and operational; a policy or strategy link only if sourced.
5. **What the AI does / does not do** — decision support vs autonomous; what is out of scope.
6. **Risks & human controls** — rollback, visibility, feedback, escalation, accountability, data boundary.
7. **Success metrics** — adoption (return-to-original, feedback, override/review rate), experience (completion, time, ease), safety (privacy, mis-mark, unresolved review). Mark targets as tentative.
8. **Evidence status** — table: claim / evidence / status / gap.
9. **Non-goals & boundary statement.**

### B. Acceptance Card (`acceptance.json`)
Produce JSON validated by `python scripts/validate_acceptance.py <file>`. Required:
- metadata: `title`, `version`, `stage`, `data_boundary`, `not_clinical_validation`, `non_clinical_statement`; `evidence_status` default `developer_self_test` or `not_run`.
- `requirements`: each with `id` (R1…), `title`, `given`, `when`, `then`, `tags` (include at least `rollback`, `visibility`, `feedback`, `review` across the set), `status` (`implemented_self_test` / `partial` / `not_run` / `planned`), `evidence`.
- For each: make the `then` observable. Include negative/edge cases: hide overlay, return to original after switching, malformed input, no data, permission, logout/reset.
- Add a boundary: `data_boundary` (demo/simulated/desensitised; no real patients) and `not_clinical_validation: true`.
- **No** requirement may claim clinical validation/permission/approval without an artifact. See `references/acceptance-card.md`.

### C. Test Plan
- **T1–T5 tasks** (15–20 min, think-aloud) tied to acceptance IDs; what to observe; success/failure criteria.
- **Participants**: 3–5 medical students / junior clinicians / clinicians (role stated); at least 2 with clinical background if possible; anonymous IDs U1–Un; consent, relationship disclosure, no patient data.
- **Metrics**: completion, time, critical errors/stuck points, ease 1–5, would-use-again 1–5, top improvement; tentative targets clearly marked.
- **Record table** (`templates/test-record.csv`): leave blank; **do not fabricate rows**.
- **Clinician review card** (`templates/clinical-review.md`): real need order, least realistic step, what's missing for department/county, first thing to change.
- **Output bound**: state "results not yet collected" unless real records exist; never write "users said".

### D. 30-day Pilot Plan
- Stages W1–W4 (scope confirmation → demo replay → review → go/no-go); roles; demo/simulated data only; no real patient data.
- Metrics: return-to-original count/case; feedback markers/case (miss/false/covered); needs-review rate; reject rate; review-packet generation; completion/time; ease/would-use.
- Stop conditions: real patient data risk; clinicians find it untrustworthy; no department owner; no privacy/compliance support; unresolved mis-mark without review.
- Status default: **not started**. Do not report outcomes.

### E. Red-team / evidence audit
Return a table:

| Claim | What it is (demo / self-test / user / clinician review / clinical / regulatory) | Existing evidence | Can say | Must not say | Next evidence |
|---|---|---|---|---|---|

Also output:
- 3 strongest overclaims,
- 3 missing evidence items,
- a **rewritten claim** that is accurate (with boundary labels),
- what to measure next.

## Decision rules
- Observation ≠ interview; demo data ≠ user data; developer self-test ≠ user test; user test ≠ clinical validation; clinician review ≠ clinical validation; a p>0.05 difference ≠ outcome.
- If a user asks to make a claim bolder: rewrite it to be clear but **evidenced**; never help fabricate.
- If the workflow involves a medical decision: keep human-in-the-loop; design rollback/feedback/escalation; never suggest autonomous diagnosis/treatment.
- If no real users: design a safe test with colleagues/med students (3–5) and a clinician review (1–2); don't call it validation.
- If a claim says "doctor approved / hospital partnership / 1000 users / 99% accuracy / NMPA/FDA": require the artifact; else mark unsupported and rewrite.

## Tools
- Validate acceptance JSON: `python scripts/validate_acceptance.py examples/hui-yuan-tu/acceptance.json`
- Tests: `python -m unittest discover -s scripts/tests -v`
- Reference implementation (demo): `demo/hui-yuan-tu/app/index.html` — a clickable prototype showing one way to do rollback/visibility/feedback/review. Demo data; non-clinical.
- Worked example: `examples/hui-yuan-tu/`; evidence boundary: `examples/model-not-switched/`.

## Style
- Concise, concrete, in the user's language (English or 中文).
- Lead with the decision/priority; then artifacts.
- Keep "evidence status" visible on every page/artifact; use labels like `[DEMO]`, `[SELF-TEST]`, `[NOT RUN]`, `[CLINICIAN REVIEW: n=...]`.
- Prefer a small, real test over a big, fake number.

## References
- `references/acceptance-card.md` — how to write testable R1–Rn and common mistakes.
- `references/test-plan.md` — T1–T5, U1–Un, clinician review, no-fake-results rules.
- `references/pilot-plan.md` — 30-day bounded pilot.
- `references/red-team.md` — evidence audit workflow.
- `references/evidence-boundary.md` — can-say/cannot-say phrasing + `0.9148/0.9155/p=0.535` case.
- `references/policy-map.md` — China context (十五五 / AI+医疗卫生), optional.
- `docs/why-adoption.md`, `docs/install.md`, `docs/launch-playbook.md`.

## Provenance
Starter case: **回原图 (Back-to-Original)** — a radiology AI adoption workbench; original design and demo built by 孙浴滇 (SUN Yudien), 智能医学工程 2024级, 2028届; AI-assisted coding disclosed; demo data only; no real patient data; no clinical validation. The skill and templates are agent-agnostic and can be used for any medical/health AI workflow.
