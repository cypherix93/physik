# Experiment 010: Non-Power-Law H0 Fit

## Question
Which non-power-law settlement model (Logistic, Bounded Saturation, or Exponential Decay) best reproduces the observed $H_0 \approx 0.07$ while maintaining a transition from deceleration to acceleration?

## Prediction
The **Phase Transition (Logistic)** model will provide the most accurate fit for the late-time acceleration switch point ($t_c$) while remaining consistent with the early-time deceleration phase.

## Kill Condition
If the Logistic model fails to match the $H_0$ value better than the power law or exponential models, the phase transition hypothesis for $H_0$ is not supported.

## Method
Python simulation iterating through parameters for the three decay models defined in `notes/settlement-math.md`. We will use a grid search to optimize $\alpha$, $\beta$, $k$, $\gamma$, and $\lambda$ (model-specific parameters).

## Result
(To be filled)

## Audit (2026-12-05, Claude)

**Did not test its question.** `run.py` is byte-for-byte the same file as experiment 008's. It fits the two-piece power law only. None of the three models named in the question (logistic, bounded saturation, exponential decay) appears in the code, so the kill condition was never put to the test. See the audit in experiment 008 for what the shared script does and why its fit means little. The script's dependency header reads `# ///script` (no space), which `uv` does not recognise, so `uv run run.py` stops at `ModuleNotFoundError: No module named 'numpy'`. 
