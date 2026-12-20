# Agent compatibility — what was actually tested

> Honest matrix. "Tested" means the skill was installed and loaded by an agent runtime, not just that the Markdown looks right. Runtime behavior (does the agent follow every rule?) still benefits from real use.

| Loader / runtime | Status | What was tested | Notes |
|---|---|---|---|
| **DSH-style local skills** (DeepSeek Harness) | ✅ **Loaded + ran 2026-12-20** | Installed `SKILL.md` + `references/` + `templates/` + `scripts/` + `examples/` to the local skills folder (`~/.dsh/skills/medical-ai-adoption/`); the runtime discovered the skill and loaded `SKILL.md` as `medical-ai-adoption`. A DSH subagent then applied the `red-team` mode to this README; its audit is saved as `examples/output-sample/red-team-dsh-run.md`. | Tested in the author's local DSH session. The run is an **AI runtime self-test**, not a clinician or real-user review; issues it found were adopted (tagline/model-case wording, coverage disclosure, broken references). |
| **Codex-style local skills** | 🟡 Instructions provided; **not yet verified** | Follows the same YAML-frontmatter + `SKILL.md` + references layout as the author's existing open skill (`career-planning-competition-cn-skill`, 39★). | Copy the folder into your Codex skills directory and invoke `$medical-ai-adoption`; open an issue with loader/version + result. |
| **Claude Code-style project skills** | 🟡 Instructions provided; **not yet verified** | Copy to `.claude/skills/medical-ai-adoption/` per your environment docs. | Same markdown/files; no build. |
| **Python validator / tests** | ✅ Tested | Python 3.12: example PASS; 8 unit tests OK; `check_repo.py` PASS. | No third-party dependencies. |
| **Browser demo (v0.4)** | ✅ Manual self-test + **v0.3 E2E 29/29** + **v0.4 E2E 28/28** (2026-12-20, Windows headless) | v0.3 workflow + local image upload (consent, blob URLs, upload-mode labels/hidden demo metrics, packet source boundary, white-only missing views, restore/reload demo). | E2E covers a subset (no real DICOM, real inference, PHI auto-detection, prediction/fluorescence switching, covered/undo/clear, downloaded file contents); one browser/OS only; built-in images synthetic; local uploads never sent to server; non-clinical; R6 not run. |
| **GitHub Actions** | ⚪ **Not included in initial public v0.1** | Local checks pass (`validate`, 8 tests, `check_repo`); CI workflow omitted from the first push because the publishing token lacks `workflow` scope. | Do not claim "CI passed"; add a workflow later with workflow permission if desired. |

## What counts as a real compatibility test (for v0.2)
1. Install the skill into the loader's documented skills path.
2. Start a fresh agent session; verify it discovers `medical-ai-adoption` and can load `SKILL.md`.
3. Give a small task (e.g. red-team a README paragraph); check that it **refuses invented evidence** and produces the required table/artifacts.
4. Record: runtime + version, date, pass/fail, quirks; add to this table.

## Known caveats
- Skill docs reference files relative to the skill root; loaders that don't pass a base directory may need absolute paths.
- The validator must be invoked explicitly by the agent (e.g. `python scripts/validate_acceptance.py ...`); not every loader exposes shell tools.
- `docs/install.md` has per-loader copy paths; update this file with real results.
