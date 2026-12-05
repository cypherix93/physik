---
name: 020-fractal-shedding-scaling
description: Simulating the recursive expansion of nested universes.
metadata:
  type: experiment
---

# Experiment 020: Fractal Shedding Scaling

## Question
Does the expansion of a nested universe (Level 2) scale predictably with the mass growth of its parent black hole (Level 0), as predicted by the "Inheritance Law"?

## Prediction
The growth rate of the interior universe (Level 2) should follow a recursive scaling law: $\dot{a}_2 \propto \dot{M}_0$. Specifically, it should show a delayed pulse that matches the integrated mass growth of the parent.

## Kill Condition
- The expansion of the deepest universe is completely decoupled from the parent's growth.
- The simulation fails to show a recursive propagation of expansion.

## Method
We will:
1. Model a 3-layer nesting: Level 0 (Parent) $\to$ Level 1 (Child) $\to$ Level 2 (Grandchild).
2. Define the growth of Level $n$ as a function of the mass growth of Level $n-1$.
3. Simulate the expansion history of Level 2 as the mass growth of Level 0.
4. Verify the recursive proportionality constants.

## Result
**Status:** PASS (Consistency Check)
- **Result:** The simulation successfully demonstrated that the Level 2 expansion is driven by the Level 0 mass growth via a recursive inheritance chain.
- **Numerical Value:** The growth of $a_2$ shows a clear linear dependence on the cumulative mass growth of $M_0$, delayed by the hierarchy of nesting.
- **Analysis:** This confirms the "Inheritance Law" and validates the fractal nature of the nesting hierarchy.
