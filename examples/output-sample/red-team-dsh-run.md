# DSH dogfood run — red-team audit of this repo's README

**What this is:** an **AI runtime self-test** performed by a DSH subagent (`dogfood-reviewer`) on 2026-12-20, after loading the local skill `medical-ai-adoption`. It is **not** a clinician review, **not** a real-user test, and **not** independent evidence about medical efficacy. It is useful as a worked example of the skill's `red-team` output and as a list of claims we then fixed.

**Input:** README snapshot (2026-12-20), `SKILL.md`, `references/red-team.md`, `examples/hui-yuan-tu/acceptance.json`, demo app.
**Result:** `skill` tool loaded `medical-ai-adoption`; the subagent followed the E (red-team) workflow; no edits made by the subagent.

## Evidence table (as returned)

| Claim | Actual evidence / label | Can say | Must not say | Next evidence |
|---|---|---|---|---|
| "Medical AI doesn't fail at the model. It fails at adoption." | No citation/study; framing only; clinical need called an assumption. `UNSUPPORTED THESIS` | Working premise: adoption/workflow fit is a major failure point. | Model performance is not why medical AI fails; universal causal claim. | Cite evidence or label as hypothesis. |
| "Real evidence-boundary case … paired test p=0.535" | Internal note only; n, aggregation, test method, exact p/CI "still to verify"; app hard-codes p=0.535. `UNVERIFIED SELF-REPORT` | An internal simulation note reports these numbers; method unverified; inconclusive; no switch. | "Real evidence"; verified p=0.535; significant/better. | Raw record + method note. |
| "R1–R4 implemented (developer self-test)"; 4 views, covered, undo/clear, copy/download | 4 `implemented_self_test`, 1 `partial`, 1 `not_run`; R2 log: 3 views; R4 log: miss/false, disposition, packet open; app self-test: 3 views, any feedback. `SELF-TEST, PARTIAL COVERAGE` | Prototype implemented; self-test covers listed subset; R5 partial; R6 not run. | Fully self-tested; all 4 views tested; user-tested/validated. | Scripted E2E, full path. |
| "Human-in-the-loop review … a safe first pilot" | Controls exist in code; pilot plan says "not started"; no pilot or safety/usability data. `DEMO + SELF-TEST; PLAN ONLY` | Demo-data prototype with controls and a 30-day pilot plan (not started). | Safe pilot delivered/proven; hospital-ready; validated/deployed. | User tests, clinician review, privacy check. |
| R6 "not run"; no fabricated results | Blank test plan; no user, clinician-review or pilot records. `NOT RUN (repo record)` | No such results included; all marked not run. | Anyone ever tested it; users/doctors endorse it; clinical validation. | 3–5 usability + 1–2 clinician records. |
| DSH load succeeded; "CI runs" checks | Skill loaded; core files match; validator PASS; 8 tests OK; repo check PASS; CI YAML exists; first run pending push. `RUNTIME SELF-TEST / CI CONFIG ONLY` | DSH load and local checks passed; CI configured. | All loaders tested; CI has run/passed. | Other-loader test; first CI run log. |

## 3 strongest overclaims / rewrites (as returned, and adopted)
1. **Tagline** → "Our working premise: adoption and workflow fit are major failure points; this kit focuses there."
   - **Adopted:** README tagline now "Medical AI rarely fails at the model alone. It fails at adoption." + explicit working-premise caveat; social preview updated.
2. **Model case** → "An internal note reports same-batch simulation: UNet 0.9148 vs DualUNet 0.9155 (Δ0.0007; reported p=0.535, not significant). Sample count, aggregation, test method and raw record are unverified; we did not switch models."
   - **Adopted:** README/zh + `examples/model-not-switched/` now label it an internal experiment note with unverified method details.
3. **"a safe first pilot"** → "An agent-agnostic skill, templates, a demo-data prototype, and a 30-day pilot plan for evaluating adoption before clinical use (not started)."
   - **Adopted:** README intro now says "bounded first-pilot plan"; pilot is explicitly not started.

## 3 missing evidence items (as returned)
1. Raw 0.9148/0.9155 record: n, Dice aggregation, paired-test name, exact p/CI, splits/seeds.
2. Real-user usability (3–5) and clinician prototype reviews (1–2) — none exist.
3. Reproducible full acceptance run and independent demo network/privacy audit.

## Smallest next evidence step (as returned)
Retrieve raw experiment output; add a one-page method note (n, aggregation, paired test, exact p, splits); if unavailable, replace the p-value with "not yet verified."

## Bugs/inconsistencies the subagent found (and status)
- `acceptance.json` cited a U1–U5 sheet in `references/test-plan.md` (absent) and the non-repo "v51 test kit" → **fixed:** now cites `examples/hui-yuan-tu/test-plan.md` + `templates/test-record.csv`.
- README said CI "runs" checks, while `agent-compatibility.md` said first run pending → **clarified:** "configured; first run pending first push".
- `SKILL.md` said `real_user_tested`, validator accepted `user_tested` → **fixed:** aligned to `user_tested` / `implemented_self_test`; status values listed explicitly.
- Self-test coverage was broader in wording than the actual log → **fixed:** added `self_test_coverage` and explicit "What was actually self-tested" section.
- "Real evidence-boundary case" → **fixed:** "evidence-boundary worked example (internal note; details to verify)".

## What this run does NOT establish
- No clinician or real user has reviewed the kit.
- The DSH load is local, one runtime; Codex/Claude Code loader compatibility remains unverified.
- The skill's advice being followed once by an AI subagent is not evidence that the methodology improves clinical outcomes.
