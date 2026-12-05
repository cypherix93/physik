# Experiment 008: $H_0$ Prediction and Parameter Fit

## Question
Can we find a set of parameters $(\alpha, \beta, \eta)$ for the Settlement Rate $\sigma(t)$ that reproduces the observed Hubble constant $H_0 \approx 70 \text{ km/s/Mpc}$ and the transition from decelerating to accelerating expansion without invoking Dark Energy?

## Prediction
There exists a $\beta > 0$ and a corresponding $\alpha$ such that the local growth fueled by "Settled" energy from the past naturally yields the current expansion rate and acceleration observed in the local universe.

## Kill Condition
If the model requires $\beta < 0$ (decelerating settlement) or $\eta = 0$ (no energy transfer) to match $H_0$ and the observed acceleration, the OTSM model fails to explain the expansion dynamics.

## Method
Python simulation using a grid search over $\beta \in [0.1, 2.0]$ and $\alpha$ scaled to match the magnitude of $H_0$.
We will calculate $H_{local}(t)$ and compare it to the $\Lambda$CDM expansion history.

## Result
(To be filled)

## Audit (2026-12-05, Claude)

**The fit succeeds, but it would succeed for almost anything.** Run as saved, in a scratch copy, with numpy, scipy and matplotlib supplied by hand. Output:

```
Optimal Params: a1=7.197, b1=1.000, a2=0.019, b2=1.000, tc=10.0
Predicted H0: 0.070
```

`[numeric]` Four free numbers, plus a switch time fixed by hand at 10, are tuned to hit one target. On a 4,500-point subsample of the script's own grid, 57% of parameter sets pass its pass mark (within 0.01 of 0.07). The reason: in this model the growth rate stops changing after about t = 1 (the effective settlement rate is 5e-3 at t = 1 and 4e-77 at t = 5), so the size grows in a straight line and the expansion rate is close to 1/t. At t = 13.8 that is 0.0725. Any model that coasts gives the "prediction".

`[numeric]` That works because for the measured universe the expansion rate times the age is close to 1: 0.954 with `astropy.cosmology.Planck18` (H0 = 67.66 km/s/Mpc = 0.0692 per Gyr, age 13.787 Gyr).

`[numeric]` The model never slows down at any time (deceleration parameter 0 until the switch, then -0.19), so it has no change from slowing to speeding. The kill condition (a negative exponent, or zero efficiency) cannot fire, because the search only tries positive exponents and the efficiency is fixed at 0.9.

The 13 plots in `results/` are 13 rounds of adjusting the model until the number matched. Only the last version of the code survives. The script's dependency header reads `# ///script` (no space), which `uv` does not recognise, so `uv run run.py` stops at `ModuleNotFoundError: No module named 'numpy'`. No calibration, and no comparison with the standard expansion history, which the method promised.
