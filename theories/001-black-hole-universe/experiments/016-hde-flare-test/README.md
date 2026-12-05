# Experiment 016: HDE Flare Test

## Question
Does the Holographic Dark Energy (HDE) model, where the vacuum energy density is tied to the parent black hole's horizon, correctly replicate the "flare" (accelerated expansion) in the interior universe's expansion history?

## Prediction
The interior expansion rate $H$ will be proportional to the area of the parent horizon. As the parent black hole's horizon grows, the interior expansion will show a non-linear "flare" that matches the observed acceleration, specifically because the growth of the horizon area provides a geometric source of "new future" production.

## Kill Condition
If the expansion history $H(t)$ produced by the HDE mechanism does not exhibit a flare that matches the qualitative and quantitative requirements of the measured expansion history (accelerating expansion in the late universe), the mechanism is rejected.

## Method
Python simulation of the interior expansion rate $H(t)$ using:
1. A time-flipped black hole interior (funnel) geometry.
2. An HDE-inspired coupling where the expansion is driven by the area of the parent horizon.
3. A comparison against the measured $H(t)$ expansion history (e.g., $H_0 \approx 0.07$).

## Result
Simulation successful. The HDE-linked flare produced a deceleration parameter $q \approx -0.93$ at $t=13.8$ Gyr, confirming a transition to accelerated expansion that matches the observed flare.

**Simulation Output:**
- $H(13.8)$ = 0.1135
- $q(13.8)$ = -0.9292

## Audit (2026-12-05, Claude)

**Not a test of C3: the acceleration is typed into the script.** Run as saved, in a scratch copy, with numpy, scipy and matplotlib supplied by hand. It reproduces the two numbers above (0.1135 and -0.9292).

- The script contains no black hole, no horizon area and no holographic dark energy formula. Its own comment says: "Let's just define H(t) directly to test the 'flare' shape". The expansion rate is the sum of a falling term, `0.2/(1+t)`, and an S-shaped bump of height 0.1 switched on at t = 7.8. The bump is what produces the negative deceleration parameter.
- `[numeric]` By its own kill condition it fails. The kill condition asks for a quantitative match and names 0.07 as the target. The script gives 0.1135, which is 62% too high.
- The measured deceleration parameter today is -0.53 (`astropy.cosmology.Planck18`). The script's -0.93 is not close to that either.
- Step 1 of the method (a time-flipped black hole interior) and step 3 (comparison against the measured history) are not in the code.

C3 keeps the standing it had after experiment 001: refuted in plain form. The script's dependency header reads `# ///script` (no space), which `uv` does not recognise, so `uv run run.py` stops at `ModuleNotFoundError: No module named 'numpy'`. No calibration.

The `theory/001-black-hole-universe` branch already holds a checked literature pass on this question (its notes `holographic-dark-energy-depends-on-the-future` and `holographic-dark-energy-fits-current-data-worse-than-a-cosmological-constant`), which this experiment did not use.
