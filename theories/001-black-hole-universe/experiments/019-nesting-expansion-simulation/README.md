---
name: nesting-expansion-simulation
description: Simulating the recursive expansion of nested universes.
metadata:
  type: experiment
---

# Experiment 019: Recursive Nesting Expansion

## Question
Does the "Recursion Rule" (nesting) produce a physically consistent expansion history for a multi-layered nested universe?

## Prediction
The expansion of a "Grandchild" universe should be driven by the mass growth of its "Parent" (the Level 1 black hole), which is in turn driven by the growth of the "Grandparent" (the Level 0 black hole). This should result in a "pulse" of expansion that propagates down the chain with a delay.

## Kill Condition
- The expansion of the nested universe is completely decoupled from the parent's growth.
- The simulation fails to show a recursive propagation of expansion.

## Method
We will:
1. Model a 3-layer nesting: Level 0 (Parent) $\to$ Level 1 (Child) $\to$ Level 2 (Grandchild).
2. Define the growth of Level $n$ as a function of the mass growth of Level $n-1$.
3. Simulate the expansion history of Level 2 as the Level 0 mass grows.
4. Verify that the "Inheritance Law" maintains scale-invariance.

## Result
(To be filled after run)

## Audit (2026-12-05, Claude)

**Not a test: the coupling is assumed, and nothing is checked.** Run with `uv run run.py`, it prints only that the plot was saved. No number is computed and no check is made, and the Result was never filled in.

- The parent's mass rises in a straight line. Each lower level is the running total of the level above. So each level is a polynomial in time one degree higher than the one above: a straight line, then a quadratic, a cubic and, for the "expansion", a quartic. That is three sums in a row, with constants of 0.1 chosen by hand.
- There is no pulse (the parent's growth is steady) and no delay (a running total has none), so the prediction is not something this code can show or fail to show.
- Both kill conditions describe a decoupling that the code rules out by construction.
- No black hole physics enters: nothing relates a mass to a horizon, an interior or a lifetime.

The plot was written into theory 003's experiment 017 folder and has been moved here.
