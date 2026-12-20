# Contributing

Thanks for considering a contribution. This is a research/education project about **clinical adoption**; real critiques are more valuable than praise.

## Ways to contribute
- **Clinicians / clinical teachers / med students**: use `templates/clinical-review.md`; open a "Clinical review" issue with anonymised role, the least realistic step, what's missing, first thing to change. No real patient data.
- **AI/healthcare builders**: try the skill on your workflow; share input/output (redacted), failures, agent-loader compatibility notes.
- **Docs/translations/examples**: PRs welcome; keep claims accurate and boundary labels visible.
- **Code**: improvements to the validator/tests; new templates/examples; keep Python 3 standard-library only for scripts.

## Ground rules
- **No real patient data, hospital internal documents, identifiable clinician/patient info, secrets/API keys.**
- **No fabricated evidence**: users, doctors, hospitals, clinical validation, awards, user counts, quotes. If you add a case, label it `DEMO` / `SELF-TEST` / `USER-N` / `CLIN-REVIEW-N`.
- **No clinical/diagnostic claims** or "medical device/approved" language; the reference demo is non-clinical.
- No "star for star", paid stars, spamming issues/PRs, self-promo unrelated to adoption.
- Respect the [Code of Conduct](CODE_OF_CONDUCT.md).

## Dev setup
```bash
python scripts/validate_acceptance.py examples/hui-yuan-tu/acceptance.json
python -m unittest discover -s scripts/tests -v
```
No build step; no external dependencies. Demo: open `demo/hui-yuan-tu/app/index.html` in a desktop browser.

## PR checklist
- [ ] `python scripts/validate_acceptance.py examples/hui-yuan-tu/acceptance.json` passes.
- [ ] `python -m unittest discover -s scripts/tests -v` passes.
- [ ] Demo works offline; no external network requests.
- [ ] No real patient data / secrets.
- [ ] Boundary labels remain: demo data, non-clinical, not a medical device, R6 not run (unless real records exist).
- [ ] Update `CHANGELOG.md` (Unreleased) and docs if behaviour changed.

## Adding a case
Copy `examples/hui-yuan-tu/` structure; use `templates/`; add `adoption-brief.md`, `acceptance.json`, `test-plan.md`, `pilot-plan.md`; state evidence labels and non-clinical boundaries. Do not copy real hospital imagery without permission.
