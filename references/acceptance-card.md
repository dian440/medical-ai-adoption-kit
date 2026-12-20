# Acceptance Card — how to write R1–Rn that a human can test

A feature list says *what you built*. An acceptance card says *how someone else will know it works — including the edge cases that make clinicians distrust AI*.

## 1. Start from the clinical workflow, not the feature

Bad: "R1: support overlay."
Good: **"Given a user is viewing an AI overlay on a radiology image, when they click 'Back to original' (or press R), then only the white-light original is displayed, the view label says 'Original', and no AI layer is visible."**

The unit is a *situation → action → observable result*. If two people could disagree whether it passed, rewrite it.

## 2. Minimum set for a clinical AI demo

| Tag | What it protects | Example |
|---|---|---|
| `rollback` | clinician can return to the unmodified source at any time | one click back to original; original never overwritten |
| `visibility` | AI layer can be hidden; state labelled | overlay toggle off = original only; label shows view |
| `feedback` | clinician can flag wrong/missing/obscured results | tap miss/false/covered, pin on image, local record, undo |
| `review` | an uncertain output can be escalated | needs-review → review packet with view, feedback, disposition, boundary |
| `data-boundary` | demo/simulated only; no real patients | page-level "demo data / not clinical" label; no upload/HIS connection |
| `usability` | a real human can do the task without help | 3–5 users; completion ≥4/5; ease ≥4/5 (tentative targets) |

Add domain-specific ones as needed (DICOM windowing, slice position preservation, audit log, role permissions, export, accessibility).

## 3. Given / When / Then, with edge cases

Write both the happy path and the ugly path:
- **Happy path**: starts in "overlay", one click returns to original.
- **After state changes**: switch prediction → overlay → original; does "back to original" still work?
- **No data / loading / error**: what does the user see? Does the label lie?
- **Reset/reload**: does stale state return? Is it clearly local?
- **Boundary**: can the app accidentally show a prediction as original? Can it suggest real patient data?

Each requirement:
```json
{
  "id": "R1",
  "title": "One-click return to original",
  "given": "The user is viewing the AI overlay or prediction view.",
  "when": "The user clicks the 'Back to original' button or presses R.",
  "then": "Only the white-light original is displayed; the view label reads 'Original'; the return-to-original counter increments.",
  "tags": ["rollback", "visibility"],
  "status": "implemented_self_test",
  "evidence": "demo/hui-yuan-tu/app/index.html; tested manually in Chrome on 2026-12-20"
}
```

`status` values:
- `implemented_self_test` — you clicked it yourself; not user-tested.
- `partial` — some sub-cases not yet done.
- `not_run` — defined but not executed.
- `planned` — future work.
- `user_tested` / `clinician_reviewed` — only with real records; the validator requires `n=<number>` in `evidence` and a record reference.

Never use `clinically_validated` or `approved` here; those are not acceptance statuses and require external evidence/regulatory process.

## 4. Include a data boundary and a non-clinical statement
```json
"data_boundary": "Demo/simulated data only; no real patient data; no HIS/PACS integration.",
"not_clinical_validation": true,
"non_clinical_statement": "This is a design prototype, not a medical device and not clinically validated."
```
Why: the most common harm in medical AI demos is not a bug — it is a reader inferring clinical validity that does not exist.

## 5. Tentative targets are allowed; fake results are not

You may write "tentative target: completion ≥4/5; ease ≥4.0" before testing. You may not write "users said it was easy" before testing. Keep a **status** next to every number: `target` / `observed (n=...)` / `not collected`.

## 6. Common mistakes (and fixes)

| Mistake | Fix |
|---|---|
| "Supports X" | Given/When/Then with observable result |
| "Doctor can use it" | Who is the user? What task? What evidence? "Not yet user-tested" |
| "98% accurate" | What dataset? what metric? sample size? Not clinical effect |
| "p<0.05 so better" | Effect size + p + sample + metric definition; if p>0.05, do not say better |
| "Return to original" | Is it one click from *any* view? Does the label reflect it? Is the original unmodified? |
| "Compliant" | Which rule? Which review? Say "data boundary only; regulatory review not done" |
| "Feedback supported" | Can the user place a pin? See list? Undo? Where is it stored? |
| "No patient data" | Is that true in image files, logs, screenshots, localStorage? Prove it |

## 7. Validate it

```bash
python scripts/validate_acceptance.py examples/hui-yuan-tu/acceptance.json
```
The validator checks required fields, testable wording placeholders, tag coverage, status values, data-boundary fields, and flags overclaim words (`clinically validated`, `FDA/NMPA approved`, `doctors love it`, `1000 users`, etc.) while allowing negated boundary statements ("not clinically validated"). It is a lint, not a substitute for judgment.

## 8. Worked example
See `examples/hui-yuan-tu/acceptance.json` (R1–R6): R1–R4 implemented (developer self-test), R5 partial, R6 not run. The test plan (`examples/hui-yuan-tu/test-plan.md`) maps T1–T5 to these requirements.
