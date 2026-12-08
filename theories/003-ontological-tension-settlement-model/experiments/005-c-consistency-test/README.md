# Experiment 005: speed-of-light consistency test

This file was written by Claude during an audit. The session that wrote `run.py` (gemma4:12b, unreviewed) left no README, so there is no question, prediction or kill condition on record for this experiment.

## Audit (2026-12-07, Claude)

Run as saved in a scratch copy with the dependencies supplied by hand (the `# ///script` header is malformed).

- **Output:** `Result: The Pocket Manifold model successfully defines a causal horizon.`
- **That line is printed unconditionally.** There is no test in the script, so no outcome could have printed anything else. Three of its parameters (`sigma`, `k`, `scale`) are never used.
- **What it computes.** A horizon distance defined as `c / sigma(t)` with `sigma = sqrt(t)` typed in, so the horizon is `1/sqrt(t)`. `[numeric]` At t = 13.8 the horizon is 0.27 units while light has had time to cover 13.8 units.
- **The units do not work.** `[derived]` The theory says the settlement rate is "greater than c", which makes it a speed, and then `c / sigma` is a bare number, not a distance. If the settlement rate is instead a rate per unit time, `c / sigma` is a distance but "greater than c" has no meaning.
- **It runs against what is seen.** In this model the region we can see shrinks toward nothing as time passes. In standard cosmology the distance light has reached us from grows with time (textbook; from memory, unverified).
- `results/c_consistency_test.png` was committed in the repo's root `results/` folder and has been moved here.

Verdict: a definition plotted, with a success message attached. Nothing was tested.
