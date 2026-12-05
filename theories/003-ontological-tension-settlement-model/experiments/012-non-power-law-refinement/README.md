# Experiment 012: Non-Power-Law Settlement Refinement

## Question
Which non-power-law settlement model (Logistic, Bounded Saturation, or Exponential Decay) provides the best fit for $H_0$ while maintaining the required curvature of the expansion history?

## Prediction
The **Phase Transition (Logistic)** model will offer the best balance between matching the $H_0$ target and accurately representing the sudden shift from deceleration to acceleration observed in the late universe.

## Kill Condition
If any other model (Bounded or Exponential) provides a significantly better fit than the Logistic model without introducing artifacts in the early-time expansion (pre-switch), the Logistic model's dominance is refuted.

## Method
Python simulation iterating through parameter sets for all three models defined in `notes/settlement-math.md`.
We will use a multi-objective optimization (minimizing error for $H_0$ and maximizing "sharpness" of the switch point).

## Result
(To be filled)

## Audit (2026-12-05, Claude)

**Did not test its question.** The search is experiment 008's two-piece power-law search, unchanged. The only addition is a plot panel that draws a logistic, a bounded and an exponential curve with hand-picked numbers. None of the three is fitted or scored, so there is no comparison between models and the kill condition was never put to the test. The plot in `results/` comes from this script. See the audit in experiment 008. The script's dependency header reads `# ///script` (no space), which `uv` does not recognise, so `uv run run.py` stops at `ModuleNotFoundError: No module named 'numpy'`. 
