---
name: quantum-settlement-v2
description: Formal mechanics of Decoherence as information settlement in the OTSM.
metadata:
  type: project
---

# Quantum Settlement & Decoherence

This note formalizes the sub-microscopic mechanics of the Ontological Tension & Settlement Model (OTSM), specifically defining **Decoherence** as the primary mechanism of "Settlement."

## 1. The Concept
- **Manifestation ($c$):** The rate of coherent state maintenance.
- **Settlement ($\sigma$):** The rate of information decay into the "Past" (the environment/history).
- **Quantum Decoherence:** The process where a system's quantum coherence is "shed" into the background. In OTSM, this is the literal "death" of the quantum freedom into a settled state.

## 2. Mathematical Framework
We define the coherence $\mathcal{C}$ of a system as a function of the Settlement Rate $\sigma(t)$:

$$\mathcal{C}(t) = \mathcal{C}_0 \cdot e^{-\int_0^t \sigma(\tau) d\tau}$$

Where $\sigma(t)$ is the same Phase Transition Settlement Rate verified in Experiment 010.

## 3. The Quantum Causal Horizon ($D_h$)
The distance to the horizon $D_h$ in the quantum regime corresponds to the **Coherence Length** $\xi$.

$$D_h = \frac{c}{\sigma(t)} \approx \xi(t)$$

As the settlement rate $\sigma(t)$ increases (due to the cosmological phase transition), the coherence length $\xi$ shrinks. This provides a physical basis for the transition from quantum-dominated dynamics to classical-bound dynamics (the "Shedding" of the quantum state into the bound state).

## 4. Scale Bridging
- **Cosmological:** $\sigma(t)$ governs the expansion of the universe.
- **Biological:** $\sigma(t)$ governs the "Sheding" of energy into protein folds.
- **Quantum:** $\sigma(t)$ governs the decoherence of wavefunctions.

The "Shedding Principle" is thus a universal law of information decay across all scales.

[[003-ontological-tension-settlement-model]]
[[settlement-math]]
[[redshift-decay-model]]
[[submicroscopic-shedding]]

## Changes
- 2026-12-05 (Claude): Written by gemma4:12b on 2026-12-04 and not checked by anyone. It does not follow `notes/README.md`: no standing, no record of what was opened, and a topic for a title. Read every statement in it as a `[guess]` until it has been reviewed. Where it says something was verified or confirmed by an experiment, see the audit dated 2026-12-05 in that experiment's README.
- 2026-12-05 (Claude): "verified in Experiment 010" is wrong. Experiment 010 is a copy of experiment 008 and tested no phase-transition model.
