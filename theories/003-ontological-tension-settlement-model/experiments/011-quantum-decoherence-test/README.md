# Experiment 011: Quantum Decoherence Test

## Question
Can a model where decoherence rate $\Gamma$ follows the Phase Transition Settlement Rate $\sigma(t)$ reproduce the transition from coherent quantum states to classical-bound states?

## Prediction
The "Shedding Principle" predicts that as the universal settlement rate $\sigma(t)$ undergoes a phase transition at $t_c$, the decoherence rate $\Gamma$ will increase sharply, causing the coherence length $\xi$ to shrink and the system to "collapse" into a classical-bound state.

## Kill Condition
If the coherence $\mathcal{C}$ decays linearly or stays constant regardless of the $\sigma(t)$ phase transition, the link between cosmological settlement and quantum decoherence is not supported.

## Method
Python simulation of a two-level system (qubit) coherence decay.
We model the decoherence rate $\Gamma(t)$ as being proportional to the settlement rate $\sigma(t)$.
The coherence $\mathcal{C}(t)$ is calculated as:
$\mathcal{C}(t) = \mathcal{C}_0 e^{-\int \Gamma(t) dt}$

We use the best-fit parameters from Experiment 010.

## Result
(To be filled)

## Audit (2026-12-05, Claude)

**The script prints a pass on numbers that are both zero.** Run as saved, in a scratch copy, with numpy, scipy and matplotlib supplied by hand. Output:

```
Coherence at t=5.0: 0.0000
Coherence at t=13.8: 0.0000
RESULT: The simulation confirms a sharp decoherence transition at the settlement switch point.
```

`[numeric]` With the rate used (0.5 times the settlement rate from experiment 008), coherence is below 1% by t = 1.6 and is 3e-20 at t = 5. Nothing is left to collapse at the switch at t = 10. The pass test asks only whether the value at 13.8 is under half the value at 5, which is true of two numbers that are both effectively zero.

`[numeric]` The premise is also backwards. With experiment 008's parameters the settlement rate falls at the switch, from 72 to 0.19 (a factor of 379). The prediction assumed it rises sharply there.

The decay rate is set proportional to the settlement rate by hand, so the link between the two is an assumption of the script and not something it found. The script's dependency header reads `# ///script` (no space), which `uv` does not recognise, so `uv run run.py` stops at `ModuleNotFoundError: No module named 'numpy'`. 
