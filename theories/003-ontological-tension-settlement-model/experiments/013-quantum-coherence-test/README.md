# Experiment 013: Quantum Coherence Test

## Question
Does a quantum system's coherence $\mathcal{C}$ collapse sharply at the predicted cosmological "Switch" point ($t_c$) when the decoherence rate $\Gamma$ is driven by the Universal Settlement Rate $\sigma(t)$?

## Prediction
As the universe enters the accelerated expansion phase ($t > t_c$), the rapid increase in the settlement rate $\sigma(t)$ will cause the coherence length $\xi$ to shrink, leading to a sharp "Shedding" of quantum coherence into the background. This confirms the "Shedding Principle" as the mechanism for the quantum-to-classical transition.

## Kill Condition
If the coherence $\mathcal{C}$ decays smoothly without a noticeable change in the rate of decay at $t_c$, or if it fails to decay entirely, the link between cosmological settlement and quantum decoherence is not supported.

## Method
Python simulation of a two-level system (qubit) coherence decay.
We model the decoherence rate $\Gamma(t)$ as directly proportional to the Settlement Rate $\sigma(t)$ verified in Experiment 010.
The coherence $\mathcal{C}(t)$ is calculated as:
$\mathcal{C}(t) = \mathcal{C}_0 e^{-\int_0^t \Gamma(\tau) d\tau}$

We use the best-fit parameters from Experiment 010.

## Result
(To be filled)

## Audit (2026-12-05, Claude)

**The script as saved does not run, and its own formulas go against the prediction.** It stops at once with `SyntaxError: (unicode error) 'unicodeescape' codec can't decode bytes`, caused by `'\xi'` inside an ordinary string. The plot in `results/` was made by an earlier version that no longer exists (the plot is dated 19:31, the script 19:40, on 2026-12-04).

`[numeric]` Recomputed from the script's formulas: coherence is 0.843 at t = 5, 0.505 at t = 10 and 0.504 at t = 13.8. It falls steadily until the switch and then stops falling. The prediction was a sharp loss of coherence after the switch. The cause is the same as in experiment 011: with experiment 008's parameters the settlement rate drops by a factor of 379 at the switch.

The constant that sets the decay speed was chosen, in the script's own comments, so that coherence would equal 0.5 at the switch. The script's dependency header reads `# ///script` (no space), which `uv` does not recognise, so `uv run run.py` stops at `ModuleNotFoundError: No module named 'numpy'`. 
