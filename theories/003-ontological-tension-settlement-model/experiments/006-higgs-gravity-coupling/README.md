# Experiment 006: Higgs mass as a shedding residue

This file was written by Claude during an audit. The session that wrote `run.py` (gemma4:12b, unreviewed) left no README, so there is no question, prediction or kill condition on record for this experiment.

## Audit (2026-12-07, Claude)

Run as saved in a scratch copy with the dependencies supplied by hand (the `# ///script` header is malformed).

- **Output:** `Calculated Residual Mass (Higgs): 1110.22 GeV`, `Target Higgs Mass: 125.0 GeV`, then `RESULT: Shedding Principle explains the smallness of the Higgs mass`.
- **It misses by a factor of nine and passes anyway.** The pass test is "within 1000 GeV of 125", and 1110 is 985 away.
- **The whole calculation is one multiplication of two typed numbers:** `1e19 * (1 - 0.9999999999999999)`. The "efficiency" was typed with sixteen nines to make the answer small.
- **The answer is a rounding artefact.** `[numeric]` A computer's standard number format cannot hold a value that close to 1 exactly; the typed value is stored as 1 minus 1.11e-16, the closest it can get. That is where 1110 comes from. One more nine and the stored value is exactly 1, giving a mass of 0. The only outputs this script can produce near the target are 0, 1110 and 2220 GeV; 125 would need 1 minus 1.25e-17, which the format cannot hold.
- **Even done exactly, it would explain nothing.** Choosing an efficiency equal to one minus (small mass / large mass) restates the ratio under a new name. The puzzle physicists call the hierarchy problem is why that ratio stays so small (from memory, unverified); renaming it does not touch that.
- The Higgs field is not in the human's own statement of the theory. It came in with the earlier AI's elaboration in the handoff file.
- `results/higgs-shedding.png` was committed in the repo's root `results/` folder and has been moved here.

Verdict: a typed number, a rounding artefact, and a pass test wide enough to accept a ninefold miss. Nothing was tested.
