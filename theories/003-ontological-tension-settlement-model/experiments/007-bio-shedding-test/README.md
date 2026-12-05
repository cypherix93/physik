# Experiment 007: Biological Binding Depth vs. Structural Complexity

## Question
Does increasing structural complexity $C$ lead to a non-linear increase in the efficiency of energy "shedding" into the bound state?

## Prediction
A "Phase Transition" in $\eta$ (Shedding Efficiency) will occur at a critical $C_{bio}$ value, where the structure "collapses" (folds) into a bound state. This confirms the Shedding Principle as a non-linear phase transition of energy.

## Kill Condition
If the shedding efficiency $\eta$ increases linearly with complexity $C$ without a distinct transition or non-linear peak, the Shedding Principle as a phase transition is not supported.

## Method
Python simulation of a simplified peptide chain. 
We model the "Binding Depth" as a function of "Complexity" ($C$).
The "Shedding Efficiency" ($\eta$) is calculated based on the current $C$.
We simulate the transition from a "Free" state (high kinetic energy) to a "Bound" state (potential energy of the fold).

## Result
(To be filled)

## Audit (2026-12-05, Claude)

**Not a test: the answer is typed into the script.** Run as saved, in a scratch copy, with numpy, scipy and matplotlib supplied by hand. Output:

```
Critical Complexity ($C_{crit}$): 2.5
Peak Shedding Rate at C = 2.47
RESULT: The simulation shows a clear phase transition in shedding efficiency at a critical complexity.
```

The script sets the efficiency to an S-shaped curve (a logistic) centred on `C_crit = 2.5`, then looks for the steepest point of that curve and finds it at 2.47. It reports the number it was given. There is no peptide, no energy and no mass in the code, so the kill condition (a straight-line rise) could not have happened. The script's dependency header reads `# ///script` (no space), which `uv` does not recognise, so `uv run run.py` stops at `ModuleNotFoundError: No module named 'numpy'`. No calibration against a known answer.
