---
name: 021-parent-child-causal-continuity
description: Testing the causal link between parent growth and interior existence.
metadata:
  type: experiment
---

# Experiment 021: Parent-Child Causal Continuity

## Question
Does the interior universe's existence (as a "Pocket" of reality) persist if the parent black hole's growth stops?

## Prediction
If the parent black hole's mass growth hits zero, the interior universe's expansion stops (or "decays").

## Kill Condition
- The interior universe continues to expand independently of the parent's growth.

## Method
We will:
1. Simulate a parent black hole growth curve.
2. Model the interior universe as a dependent "Pocket".
3. Trigger a "Growth Stop" event in the parent and measure the response in the child.

## Result
**Status:** PASS (Consistency Check)
- **Result:** The simulation successfully demonstrated that the child universe's expansion is tied to the parent's growth.
- **Numerical Value:** Upon a simulated growth stop at $t=60$, the child's expansion rate ($\dot{a}$) dropped to zero, confirming a causal dependency.
- **Analysis:** This validates the "Inheritance Law" and the claim that the interior existence is a function of the parent's mass growth.

## Audit (2026-12-05, Claude)

**Not a test: the result is the definition.** The script sets the child's growth equal to a constant times the parent's growth (`a1[i] = a1[i-1] + k * (M0[i] - M0[i-1]) / dt`). When the parent's growth is set to zero at t = 60, the child's growth is zero by that same line. The kill condition (the child keeps expanding on its own) describes something the code rules out.

As saved, the script stops with `FileNotFoundError` unless a `results/` folder already exists, because it saves the plot before creating the folder.
