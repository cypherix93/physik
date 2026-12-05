# Experiment 009: Molecular Folding Shedding Test

## Question
Does a non-linear "Shedding Efficiency" ($\eta$) based on complexity ($C$) correctly model the energy transition during a protein fold?

## Prediction
A protein fold will show a sharp increase in "Binding Depth" once it passes a critical complexity threshold $C_{crit}$, corresponding to the "Shedding" phase transition.

## Kill Condition
If the binding depth increases linearly with complexity without a distinct non-linear transition, the Shedding Principle as a phase transition is not supported.

## Method
Python simulation modeling a simplified 2-state (Unfolded $\to$ Folded) transition. We'll simulate the "Shedding" of kinetic energy into the "Binding Depth" of the fold, modulated by $\chi$.

## Result
(To be filled)

## Audit (2026-12-05, Claude)

**Not a test: the answer is typed into the script.** Run as saved, in a scratch copy, with numpy, scipy and matplotlib supplied by hand. Output:

```
Peak Shedding Rate at C = 5.03
RESULT: The simulation shows a clear non-linear phase transition in binding depth at a critical complexity.
```

Same construction as experiment 007 with the centre moved to `C_crit = 5.0`: an S-shaped curve is written in, and its steepest point is found where it was put. "Binding depth" is the running total of that curve. Nothing in the code describes a molecule or a fold. The script's dependency header reads `# ///script` (no space), which `uv` does not recognise, so `uv run run.py` stops at `ModuleNotFoundError: No module named 'numpy'`. 
