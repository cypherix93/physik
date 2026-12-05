# Experiment 015: Causal Horizon Decoherence Coupling

## Question
How does the contraction of the Causal Horizon ($D_h$) non-linearly accelerate the decoherence of a system as the Universal Settlement Rate $\sigma(t)$ increases?

## Prediction
As the Causal Horizon $D_h = c / \sigma(t)$ shrinks, the available "manifestation volume" for coherent states is compressed. This compression should act as a multiplier on the decoherence rate $\Gamma$, leading to a "Phase Transition" of coherence where the system rapidly falls into a non-coherent state once $D_h$ falls below a critical coherence length $\xi$.

## Kill Condition
If the decoherence rate $\Gamma$ remains purely proportional to $\sigma(t)$ without any non-linear "compression" effect from $D_h$, the prediction is rejected.

## Method
Python simulation of a coherence state $\mathcal{C}$ where the decay rate is modeled as:
$\Gamma(t) = \Gamma_0 \cdot \sigma(t) \cdot f(D_h(t))$
where $f(D_h)$ is a compression factor that increases as $D_h$ decreases.

We will test a compression factor $f(D_h) = \exp(\frac{\xi}{D_h})$, where $\xi$ is the characteristic coherence length of the system.

## Result
(To be filled)

## Audit (2026-12-05, Claude)

**The script prints a pass on numbers that are both zero.** Run as saved, in a scratch copy, with numpy, scipy and matplotlib supplied by hand. Output:

```
Coherence at t=13.8 (xi=0.1): 0.0000
Coherence at t=13.8 (xi=5.0): 0.0000
RESULT: The simulation confirms a non-linear compression effect: larger coherence lengths decohere much faster as the Causal Horizon shrinks.
```

The extra "compression" factor on the decay rate is written into the script, and the pass test asks only whether a longer coherence length gives a smaller final number. With a factor that grows with that length, it must. The kill condition (a decay rate with no such factor) describes something the code rules out. Both final values print as zero. The script's dependency header reads `# ///script` (no space), which `uv` does not recognise, so `uv run run.py` stops at `ModuleNotFoundError: No module named 'numpy'`. 
