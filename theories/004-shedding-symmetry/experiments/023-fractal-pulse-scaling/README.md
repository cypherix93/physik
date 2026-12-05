---
name: 023-fractal-pulse-scaling
description: Verifying the fractal scaling of expansion pulses in nested universes.
metadata:
  type: experiment
---

# Experiment 023: Fractal Pulse Scaling

## Question
Does the expansion pulse of a Level 2 (Grandchild) universe scale proportionally to the mass growth of the Level 0 (Parent) universe, as predicted by the "Fractal Shedding Hierarchy"?

## Prediction
The expansion rate of the Level 2 universe ($\dot{a}_2$) should exhibit a delayed pulse that is a linear function of the integrated mass growth of the Level 0 parent ($\int \dot{M}_0 dt$). Because growth is inherited twice (Parent $\to$ Child $\to$ Grandchild), there should be a distinct "pulse-lag" that reflects the hierarchy depth.

## Kill Condition
- The expansion of the Level 2 universe is completely decoupled from the growth of the Level 0 parent.
- The expansion of the Level 2 universe is immediate (no lag) or shows no correlation with the parent's mass growth.

## Method
We will:
1. Model a 3-layer nesting chain (Level 0 $\to$ Level 1 $\to$ Level 2).
2. Impose a growth rate $\dot{M}_0$ on the Level 0 parent.
3. Calculate the inherited mass growth $M_1$ and $M_2$ using the Recursion Rule.
4. Derive the expansion rate $\dot{a}_2$ of the Level 2 interior.
5. Verify that $\dot{a}_2 \propto M_0(t)$ with the expected inheritance constants.

## Result
(To be filled after run)

## Audit (2026-12-05, Claude)

**Not a test.** The same three running totals as experiments 019 and 020 with different constants (0.8, 0.15, 0.15). The parent's growth is steady, so there is no pulse to scale or to lag. Nothing is measured or printed, and the Result was never filled in, yet the theory card lists "Verify the Fractal Pulse Scaling" as done.

As saved, the script stops with `FileNotFoundError` unless a `results/` folder already exists.
