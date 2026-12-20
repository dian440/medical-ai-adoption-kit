# Install & use

## 1. Try the demo (no install)
Open `demo/hui-yuan-tu/app/index.html` in Chrome/Edge. No network, no server.
- 4 views: original / prediction / overlay / fluorescence (keys 1–4)
- one-click back to original (gold button / R)
- hide overlay
- miss / false / covered feedback pins
- adopt / needs-review / reject
- generate review packet
- acceptance self-test

## 2. Use the skill in an agent

The skill is **agent-agnostic**: a `SKILL.md` with YAML frontmatter, references, templates and a Python validator. Different loaders read skills from different folders. Choose the one you use:

### DSH / Codex-style local skills folder
Copy this repo folder to your skills directory, e.g. `~/.dsh/skills/medical-ai-adoption/` (or your Codex skills folder), keeping:
```
medical-ai-adoption/
├─ SKILL.md
├─ references/
├─ templates/
├─ scripts/
└─ examples/
```
Then mention `$medical-ai-adoption` or "use the medical-ai-adoption skill".

### Claude Code-style project skills
Copy the folder into `.claude/skills/medical-ai-adoption/` (or the path your environment documents). Skills are just markdown + files; no build.

> **Compatibility note:** **DSH local skill loader was tested successfully on 2026-12-20** (skill discovered and `SKILL.md` loaded). Codex/Claude Code instructions are provided but not yet verified; see `docs/agent-compatibility.md`. If your loader needs a different folder or manifest, adapt paths and open an issue with your loader/version. The `SKILL.md` format follows the existing open skill convention (YAML frontmatter + instructions + references).

## 3. Run the validator

Python 3 (standard library only):
```bash
python scripts/validate_acceptance.py examples/hui-yuan-tu/acceptance.json
python -m unittest discover -s scripts/tests -v
```
The example uses `R1–R4 implemented_self_test`, `R5 partial`, `R6 not_run`.

## 4. Suggested prompt

```
Use $medical-ai-adoption in red-team mode on the README below. Build:
1) evidence table (claim / actual evidence / label / can say / cannot say / next evidence);
2) the three strongest overclaims and rewritten sentences;
3) one smallest next evidence step.
Do not invent users, doctors, clinical validation or numbers. Demo data only.
```

```
Use $medical-ai-adoption to produce an Adoption Brief + R1–R6 acceptance.json + T1–T5 test plan for this workflow:
[describe workflow; setting; data = demo/simulated; current stage = prototype].
Read references/acceptance-card.md and references/test-plan.md.
Run scripts/validate_acceptance.py on the JSON and fix errors until PASS.
```

## 5. Update the case with real evidence
When real usability results exist: save the raw sheet, update `acceptance.json` status to `user_tested` with `n=...; record ...`; the validator requires a sample size and record reference. Never change a status to `user_tested` / `clinician_reviewed` without the actual record.
