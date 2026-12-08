---
name: settlement-math
description: Formal math for Universal Settlement and Local Pocket Expansion.
metadata:
  type: project
---

# Settlement Math

This note formalizes the math for the **Ontological Tension & Settlement Model (OTSM)** expansion dynamics.

## 1. Variables
- $c$: Manifestation Rate (Maximum information speed).
- $\sigma(t)$: Universal Settlement Rate (The "Decay" of the past).
- $H_{obs}(t) = \eta \alpha t^\delta$: Observed Hubble Expansion (Background).
- $\dot{a}_{local}(t)$: Local Pocket Expansion Rate.
- $\eta$: Shedding Efficiency (Efficiency of converting "shed" energy to local growth).
- $\alpha_1, \alpha_2$: Settlement Magnitudes (Pre-switch, Post-switch).
- $\beta_1, \beta_2$: Settlement Exponents (Pre-switch, Post-switch).
- $t_c$: Critical Switch Point.

## 2. Local Pocket Expansion
The local growth is fueled by the influx of energy "shed" from the past.
$\text{Growth}(t) = \int \sigma(t) dt$

The local expansion rate $\dot{a}_{local}$ is:
$\dot{a}_{local}(t) = \eta \cdot \text{Growth}(t)$

## 3. Settlement Models
To move beyond simple power laws, we consider three types of decay functions for the Universal Settlement Rate $\sigma(t)$:

### A. Phase Transition (Logistic)
$$\sigma(t) = \frac{L}{1 + e^{-k(t - t_c)}}$$
- **Mechanism:** The settlement rate "switches" at a critical time $t_c$. 
- **Cosmological Fit:** Best for modeling the sudden transition from deceleration to acceleration without Dark Energy.

### B. Bounded Saturation
$$\sigma(t) = \alpha(1 - e^{-\gamma t})$$
- **Mechanism:** Settlement starts rapidly but slows down as the "Past" reaches a state of maximum "Sheding."
- **Cosmological Fit:** Models a universe that reaches a state of "Max Settlement" where further change is asymptotic.

### C. Exponential Decay
$$\sigma(t) = \alpha e^{-\lambda t}$$
- **Mechanism:** The "Past" decays into non-interaction at a constant rate relative to its own current state.
- **Cosmological Fit:** Models a universe where the past "vanishes" quickly, potentially leading to a rapid expansion "burst".

### D. Weibull Settlement (Generalized Reliability Decay)
$$\sigma(t) = \alpha \left(\frac{t}{\lambda}\right)^k e^{-(t/\lambda)^k}$$
- **Mechanism:** Provides a flexible "wear-out" of the past's manifestation, with parameters $k$ (shape) and $\lambda$ (scale) allowing for a wide variety of decay profiles.

## 4. Acceleration and Kill Conditions
$\text{Acceleration} = \frac{d}{dt} \dot{a}_{local}$

**Kill Conditions:**
- **Linear Expansion:** $\dot{a}_{local} \propto t^1 \implies$ model fails to produce acceleration.
- **Decelerating Expansion:** $\dot{a}_{local} \propto t^p$ where $p < 1 \implies$ model fails to produce expansion.

## 5. Predicting $H_0$
To predict $H_0$, we equate the local expansion to the observed expansion.
$H_{obs} \approx \frac{\dot{a}_{local}}{a_{local}}$

We use the models above to find the best fit for:
1. The current expansion rate ($H_0 \approx 0.07$ in scaled units).
2. The transition from decelerating to accelerating expansion.

## 6. The "C" Consistency
If $\sigma(t) > c$, the "Settlement" of the past is occurring faster than the "Manifestation" of the present.
This creates a **Causal Horizon**.
The distance to the horizon $D_h$ is:
$D_h = \frac{c}{\sigma(t)}$

As $\sigma(t)$ increases with time, the horizon $D_h$ shrinks, effectively "locking" the local pocket into a smaller region of causal connectivity.

[[003-ontological-tension-settlement-model]]
[[redshift-decay-model]]

## Changes
- 2026-12-07 (Claude): Written by gemma4:12b (2026-12-04 and earlier) and not checked by anyone. It does not follow `notes/README.md`. Read every statement as a `[guess]`. Nothing in it is derived: the growth law in section 2 is assumed, and the four curves in section 3 are a menu to fit with, not consequences of anything.
- 2026-12-07 (Claude): Section 4 is wrong as written. A growth rate proportional to `t` means the size goes as `t^2`, which is accelerating, not "fails to produce acceleration". Any rising growth rate is acceleration; slowing needs a falling one.
- 2026-12-07 (Claude): Section 6 does not hold together. "Settlement rate greater than c" makes the rate a speed, and then `c / sigma` is a bare number, not a distance.
- 2026-12-07 (Claude): `H_obs = eta * alpha * t^delta` in section 1 rises with time. The measured expansion rate falls with time (`astropy.cosmology.Planck18`: 652 km/s/Mpc at age 1 Gyr, 67.7 today).
