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
