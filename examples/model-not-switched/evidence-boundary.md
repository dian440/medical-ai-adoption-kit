# Evidence-boundary worked example: 0.9148 vs 0.9155 — we did not switch models

> **Evidence status:** internal experiment note; sample count, Dice aggregation, paired-test name, exact p/CI, splits/seeds and raw record are **not yet verified**. Treat the numbers as a reported internal simulation result, not as an independently verified finding. If the raw record cannot be produced, say "not yet verified" and do not cite p=0.535 as established.

## Claim under audit
"Adding a dual-branch (DualUNet) model improves segmentation over single-branch UNet."

## What actually exists
- Same-batch **simulation** comparison (not a clinical study).
- Mean Dice: single-branch **UNet 0.9148**; dual-branch **DualUNet 0.9155**; difference **Δ = 0.0007**.
- Paired test: **p = 0.535** — not significant.
- Demo/interactive prototype metrics (from the reference workbench): mean Dice 0.925, normal bone 0.979, inflammation 0.871 — **demo data**.
- Not clinically validated; no real patients; no regulatory approval.

## What we can say
- "On the same simulated batch, single-branch UNet scored 0.9148 and dual-branch DualUNet 0.9155 mean Dice; the difference was 0.0007 with a paired test p=0.535, not significant."
- "Because the evidence was insufficient, we chose **not to switch** models; the next step is to inspect the samples with the largest disagreement (boundary vs whole-image), then seek clinical/algorithm review."
- "This is a simulation; it does not establish clinical effect."

## What we must not say
- "DualUNet is better" / "significant improvement" / "0.0007 proves…"
- "Our model beats the baseline" / "98% accurate".
- "Clinically validated" / "doctor-approved" / "ready for hospital".
- A sample size, test name or confidence interval that we cannot point to in the raw record.

## Still to verify (if asked in a review)
- Number of samples/slices; how mean Dice was aggregated; paired-test method; single vs multi-seed; whether the same split was used; exact p-value; any confidence interval.
- If these cannot be produced: say **"not yet verified; current experiment record is incomplete"** — do not improvise numbers.

## Why this case is in the kit
It is the cleanest example of **"a number is not an outcome"**:
- A difference can exist but be indistinguishable from noise.
- The honest decision is often **not to switch**.
- The same discipline applies to adoption claims: developer self-test ≠ user test ≠ clinical validation.

## Minimal evidence upgrade
1. Write down the current simulation status + exact method (or limitation).
2. Locate the largest-disagreement samples; inspect boundary vs whole-image error.
3. Ask a clinical/algorithm reviewer what would make the difference meaningful.
4. Only then consider a formal evaluation with a pre-specified protocol; not before.
