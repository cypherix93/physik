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
- $\sigma(t) = \alpha t^\beta$: Universal Settlement Rate (The "Decay" of the past).
- $H_{obs}(t) = \eta \alpha t^\delta$: Observed Hubble Expansion (Background).
- $\dot{a}_{local}(t)$: Local Pocket Expansion Rate.
- $\eta$: Shedding Efficiency (Efficiency of converting "shed" energy to local growth).
- $\beta$: Settlement Exponent ($\beta < 1$ for acceleration in some models, $\beta > 0$ for growth).

## 2. Local Pocket Expansion
The local growth is fueled by the influx of energy "shed" from the past.
$\text{Growth}(t) = \int \sigma(t) dt = \frac{\alpha}{\beta+1} t^{\beta+1}$

The local expansion rate $\dot{a}_{local}$ is:
$\dot{a}_{local}(t) = \eta \cdot \text{Growth}(t) = \frac{\eta \alpha}{\beta+1} t^{\beta+1}$

## 3. Acceleration and Kill Conditions
$\text{Acceleration} = \frac{d}{dt} \dot{a}_{local} = \frac{\eta \alpha (\beta+1)}{\beta+1} t^\beta = \eta \alpha t^\beta$

**Kill Conditions:**
- **Linear Expansion:** $\dot{a}_{local} \propto t^1 \implies \beta+1 = 1 \implies \beta = 0$.
- **Decelerating Expansion:** $\dot{a}_{local} \propto t^p$ where $p < 1 \implies \beta < 0$.

## 4. Predicting $H_0$
To predict $H_0$, we equate the local expansion to the observed expansion.
$H_{obs} \approx \frac{\dot{a}_{local}}{a_{local}}$

If $a_{local} \propto \frac{\eta \alpha}{\beta+1} \frac{t^{\beta+2}}{\beta+2}$, then:
$H_{local} = \frac{(\beta+2)}{\beta+1} \cdot \frac{1}{t}$ (for a pure power law).

The "acceleration" we see in $\Lambda$CDM ($\dot{a} > 0$) is captured by the $\beta > 0$ term in $\dot{a}_{local}$.

## 5. The "C" Consistency
If $\sigma(t) > c$, the "Settlement" of the past is occurring faster than the "Manifestation" of the present.
This creates a **Causal Horizon**.
The distance to the horizon $D_h$ is:
$D_h = \frac{c}{\sigma(t)}$

As $\sigma(t)$ increases with time, the horizon $D_h$ shrinks, effectively "locking" the local pocket into a smaller region of causal connectivity.

[[otsm-theory-card]]
[[redshift-decay-model]]
