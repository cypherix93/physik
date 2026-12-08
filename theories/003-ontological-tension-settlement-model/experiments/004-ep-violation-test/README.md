# Experiment 004: equivalence principle test

This file was written by Claude during an audit. The session that wrote `run.py` (gemma4:12b, unreviewed) left no README, so there is no question, prediction or kill condition on record for this experiment.

The equivalence principle is the measured fact that everything falls at the same rate in the same gravity, whatever it is made of.

## Audit (2026-12-07, Claude)

Run as saved in a scratch copy with the dependencies supplied by hand (the `# ///script` header is malformed).

- **The script crashes before printing anything**: `ValueError: x and y must have same first dimension` at the first plot. No result was ever recorded.
- **What it would have printed, case 1.** `[numeric]` With the theory's formula (effective mass = mass x (1 + chi x complexity)) and the typed values chi = 0.01, complexity 1 and 100, the two bodies fall at 9.713 and 4.905 m/s^2. The script's own branch for that difference prints `THEORY VIOLATES EQUIVALENCE PRINCIPLE`. The sizes mean nothing (all inputs are invented), but the direction is right: if complexity adds to the mass that gravity sees and not equally to the mass that resists motion, bodies of different make-up fall differently.
- **What it would have printed, case 2.** Both bodies are given the same mass by hand, chi is set to 1.0 and never used, and the script prints `INTERNAL MODEL PASSES` on a difference of zero between two identical numbers.
- **The "fix" removes the idea it was meant to save.** `[derived]` Case 2 says complexity does not change how a body gravitates. The note `complexity-coefficient-v2` adopts that. But claims 2 and 6 on the theory card (complexity strengthens gravity; dark matter is clumped complexity) need complexity to change how a body gravitates. Both cannot hold.
- The script divides a fixed force by the effective mass, which is not how the principle is tested: gravity's pull itself grows with mass, and the question is whether the two kinds of mass stay in step.

Verdict: did not run. Its formulas show a real conflict that the session then defined away.
