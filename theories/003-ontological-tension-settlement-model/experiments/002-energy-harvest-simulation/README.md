# Experiment 002: Energy Harvest Simulation

## Question
Does a "Harvest" mechanism (where energy "shed" by objects beyond the causal horizon flows into a local pocket) produce an emergent accelerating expansion of the local pocket?

## Prediction
A local pocket fueled by the "shed" energy of the past will exhibit a non-linear, accelerating growth rate (modeled as "Dark Energy"), where the acceleration is proportional to the rate of "settlement" of the causal past.

## Kill Condition
If the simulation produces a linear expansion or a decelerating expansion regardless of the "Harvest" input, the "Energy Harvest" claim (Claim 7) is invalidated.

## Method
1.  **Model the Global Expansion:** Use a standard $\Lambda$CDM expansion function for the "background" universe.
2.  **Model the Causal Horizon:** Calculate the particle horizon $d_p(t)$.
3.  **Define the "Siphon":** Create a function where energy $E_{shed}$ is released by objects as they cross $d_p$.
4.  **Simulate the Local Pocket:** Model a local region where the "Binding Density" $\rho_b$ increases based on the influx of $E_{shed}$.
5.  **Observe Acceleration:** Plot the local expansion rate $\dot{a}_{local}$ vs. time.

## Result
(To be filled)

## Audit (2026-12-07, Claude)

Written by gemma4:12b in an unreviewed session. Run as saved in a scratch copy with the dependencies supplied by hand (the `# ///script` header is malformed, so `uv run run.py` fails with `No module named 'numpy'`).

- **Output:** `Current dot_a_local behavior: Accelerating`.
- **That line is not computed from a simulation.** It is the test `(beta + 1) > 1` on `beta = 0.5`, a number typed in at the top of the script. Nothing in the Method above is in the script: no standard background expansion, no horizon, no energy crossing it.
- **The kill condition cannot fire.** `[derived]` The script sets the rate of growth to a power of time, `t^(beta+1)`, and calls that accelerating when the power is above 1. A growth rate that rises at all is acceleration, so any power above 0 accelerates; the rule in the script (and in the `settlement-math` note) mixes up the size with its rate of change.
- **The model never slows down.** `[derived]` Size goes as `t^2.5`, so the deceleration parameter is -0.6 at every moment. In the standard model fitted to the measurements, the universe slowed for its first 7.6 billion years (`astropy.cosmology.Planck18`, astropy 8.0.3: deceleration parameter +0.49 at age 1 Gyr, 0 at 7.6 Gyr, -0.53 today).
- **The "observed" curve is three typed numbers.** `[numeric]` `0.9 * 77.6 * t^0.022` gives 73.99 at t = 13.8. The numbers were evidently picked to land on one popular measurement of today's rate, about 74 km/s/Mpc (Claude's inference). The curve rises with time; the measured rate falls with time (Planck18: 652 km/s/Mpc at age 1 Gyr, 67.7 today).
- The plot puts that curve (km/s/Mpc) and the pocket's growth rate (no units) on one axis.

Verdict: the result is an input. Nothing was tested.
