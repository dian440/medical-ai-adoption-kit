# Red-Team — evidence audit for medical AI claims

Use this on a README, demo page, deck, paper draft, or any sentence you plan to say to a clinician/investor/judge. The goal is not to make the work sound smaller; it is to make every strong sentence **survivable under questioning**.

## 1. Evidence ladder

| Label | What it means | Example |
|---|---|---|
| `DEMO` | synthetic/illustrative/precomputed; not real patients | 4 views from an existing prototype's demo UI |
| `SELF-TEST` | the author clicked/tested it | "R1–R4 implemented; developer self-test 2026-12-20" |
| `USER-N` | n real people tried it (usability) | "n=3–5 medical students; non-clinical" |
| `CLIN-REVIEW-N` | n clinicians gave feedback (not clinical validation) | "clinician prototype review n=1 (paid; disclosed)" |
| `CLINICAL` | pre-specified clinical study/real patients/ethics | requires protocol/approval/results |
| `REGULATORY` | NMPA/FDA/CE etc. | requires certificate/registration |

Most medical AI demos are at `DEMO` + `SELF-TEST`. That is fine — **label it honestly**. The problem is when `DEMO` is written as `CLINICAL`.

## 2. Audit table (fill one row per claim)

| Claim (as written) | Actual evidence | Label | Can say | Must not say | Next evidence |
|---|---|---|---|---|---|

### Common overclaims → accurate wording
- "clinically validated AI" → "interactive prototype; demo data; not clinically validated"
- "doctor-approved / clinicians love it" → "clinician prototype review n=1–2; feedback: ...; not clinical validation; paid/relationship disclosed"
- "NMPA/FDA approved" → only with registration/certificate; otherwise "no regulatory authorization; not a medical device"
- "99% accuracy" → "demo output: Dice 0.925 on the demo sample; not a clinical performance claim" (and define dataset/n)
- "p=0.535, our model is better" → "difference 0.0007, p=0.535, not significant; we did not switch models"
- "used by 500 doctors / 1000 users" → only with real usage records; otherwise "no real users yet"
- "deployed in hospital" → only with a signed deployment/ pilot; otherwise "local prototype; not connected to HIS/PACS"
- "AI Agent" for a rule-based helper → "rule-based assistant (not an LLM/agent)"
- "AI-assisted" hidden → disclose "AI-assisted coding; author defined requirements, tests, edits"

## 3. Statistical red flags
- p>0.05 presented as a win; "near-significant" (p=0.06) as success.
- Multiple comparisons / selected subgroup; tiny n; single split; no confidence interval.
- Dice/accuracy on one demo sample called "performance"; no dataset description, no mean±SD, no paired test definition.
- "Δ=0.0007" amplified as the hero number; clinical significance never established.
- "outperforms" when the comparison is one baseline and same-batch simulation only.

**Rewrite:** "Same-batch simulation: UNet 0.9148, DualUNet 0.9155, paired test p=0.535 (not significant); therefore did not switch. Sample size/test details: ...; only simulation; no clinical claim." If sample details cannot be verified, say so.

## 4. Medical/regulatory red flags
- "AI diagnosis/treatment" without clinician oversight; removing the human from the loop.
- Real patient images in a demo/README; identifiable data; hospital internal screenshots.
- Claims of "compliance" without naming the rule/audit; "privacy-preserving" without evidence.
- "No risk" / "replaces PACS / doctors" / "works in any hospital".

## 5. Output of a red-team pass
1. The 3 strongest overclaims (quote the sentence).
2. The 3 biggest missing pieces of evidence.
3. A **rewritten claim** for each: strong, clear, but accurate.
4. The next smallest evidence that would upgrade the label (e.g., one clinician review; 3–5 user tests; a real sample-size/method note; a signed pilot).
5. What **not** to do (e.g., "don't add 'clinically validated' anywhere in v0.1").

## 6. Use with the reference case
- `examples/model-not-switched/evidence-boundary.md` — a real example of turning an ambiguous result into an honest evidence-boundary statement.
- `examples/hui-yuan-tu/acceptance.json` — statuses are `implemented_self_test`/`partial`/`not_run`; no claim of user validation.
