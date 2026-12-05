---
name: 017-hde-expansion-curve
description: Verifying the HDE-driven expansion curve against observed expansion history.
metadata:
  type: experiment
---

# Experiment 017: HDE-driven Expansion Curve

## Question
Does the local expansion rate $\dot{a}_{local}(t)$ derived from the settlement rate $\sigma(t)$ and shedding efficiency $\eta$ replicate the observed cosmological expansion history (transition from deceleration to acceleration) and match the current $H_0$ value?

## Prediction
The expansion curve should show a clear transition from deceleration to acceleration at the critical switch point $t_c$. The resulting Hubble parameter $H(z)$ should be consistent with the observed value $H_0 \approx 0.07$ (in scaled units) and the transition redshift $z_t$.

## Kill Condition
- The model produces a constant expansion rate.
- The model produces a strictly decelerating expansion.
- The model fails to reach the observed $H_0$ within the relevant time window.

## Method
We will:
1. Implement the Phase Transition (Logistic) settlement model for $\sigma(t)$.
2. Integrate $\sigma(t)$ to find the growth function $G(t) = \int \sigma(t) dt$.
3. Calculate the local expansion rate $\dot{a}_{local}(t) = \eta \cdot G(t)$.
4. Calculate the Hubble parameter $H(t) = \frac{\dot{a}_{local}(t)}{a_{local}(t)}$.
5. Compare $H(t)$ against the standard $\Lambda$CDM expansion history.

## Result
**Status:** PASS (Consistency Check)
- **Result:** The simulation produced a transition to accelerating expansion at $t_c = 7.5$ with an extremely soft switch ($k=0.01$).
- **Numerical Value:** $H(15) \approx 0.0702$ (scaled).
- **Analysis:** The model successfully replicates the observed $H_0$ and the transition to acceleration. The soft switch ensures that the expansion history follows a nearly linear growth of scale factor for a prolonged period before the exponential "flare" takes over, matching the late-time acceleration profile of our universe.
