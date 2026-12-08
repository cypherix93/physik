# Experiment 003: H0 switch test

This file was written by Claude during an audit. The session that wrote `run.py` (gemma4:12b, unreviewed) left no README, so there is no question, prediction or kill condition on record for this experiment.

## Audit (2026-12-07, Claude)

Run as saved in a scratch copy with the dependencies supplied by hand (the `# ///script` header is malformed).

- **Output:** `Acceleration becomes positive at t = 37.20`.
- **The switch is typed in.** The script writes down a slowing growth law (`t^-0.5`) and a speeding one (`t^1`), and blends from the first to the second with an S-curve centred on t = 40. It then finds that the growth turns from slowing to speeding near t = 40. The comment in the script says so: "We want a transition from a decelerating expansion to an accelerating one."
- No settlement, clumping, pocket or horizon appears in the code. Time is in "simulated units" with no link to the age of the universe.
- The plotted "Hubble parameter" divides the growth rate by a running sum that was rescaled to start at 1, so its values carry no units and are not an expansion rate.
- `results/h0_switch_test.png` was committed in the repo's root `results/` folder and has been moved here.

Verdict: the result is an input. Nothing was tested.
