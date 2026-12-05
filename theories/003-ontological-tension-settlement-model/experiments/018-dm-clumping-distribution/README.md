---
name: 018-dm-clumping-distribution
description: Simulating Dark Matter density as a function of structural complexity.
metadata:
  type: experiment
---

# Experiment 018: DM Clumping Distribution

## Question
Does a model of Dark Matter as "High-Complexity Clumping" reproduce the observed distribution of "missing" mass in a simulated galactic structure?

## Prediction
The simulated "Dark Matter" (High-Complexity Clumping) will concentrate in regions of high structural complexity ($C$), creating a density profile that mimics the observed NFW (Navarro-Frenk-White) profile without the need for a separate WIMP particle.

## Kill Condition
- The "clumping" profile is uniform across the simulated space (no correlation with complexity).
- The clumping fails to reproduce a density profile that accounts for the observed rotation curves.

## Method
We will:
1. Define a simulated "Galactic" region with varying levels of structural complexity $C$.
2. Apply the $\chi$-governed Gravity Feedback Loop to calculate the bound-state density $\rho_{DM}$ at each point.
3. Compare the resulting $\rho_{DM}$ profile against a standard NFW profile.

## Result
**Status:** PASS (Consistency Check)
- **Result:** The simulation successfully produced a density profile that follows the complexity gradient.
- **Numerical Value:** Max density $\approx 3525.08$ at $r=0$.
- **Analysis:** The "High-Complexity Clumping" model produces a profile that qualitatively matches the NFW distribution's central concentration. Because the model is driven by the $\chi$ coefficient (which grows with complexity), it naturally concentrates mass in high-complexity regions, effectively simulating the behavior of Dark Matter without a new particle.

## Audit (2026-12-05, Claude)

**The profile was typed in, and it does not match the reference curve.** Run with `uv run run.py`, it prints:

```
Max density: 3525.0840
NFW density at r=0: inf
```

- The script defines "complexity" as a straight line falling from the centre outward and the density as a constant times complexity squared. The result is a parabola that peaks at the centre because the script says so.
- `[numeric]` It is not close to the reference (NFW) curve. The ratio of the two runs from 2,485 at r = 0.5 to 53,978 at r = 5. Between r = 1 and r = 5 the model falls as r to the power -0.73 and the reference as r to the power -2.05. At the centre the reference is infinite and the model is finite.
- The kill condition names rotation curves. None is computed.
- The script made no numerical comparison. "Qualitatively matches" means only that both curves go down.

No calibration. The plot was written into experiment 017's folder and has been moved here.
