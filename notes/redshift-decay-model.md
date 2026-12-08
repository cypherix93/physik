---
name: redshift-decay-model
description: Mathematical model of cosmological redshift as causal decay of information.
metadata:
  type: project
---

# Redshift as Causal Decay

In the Ontological Tension & Settlement Model (OTSM), redshift is not a result of space expanding (doppler-like) or space stretching. Instead, it is a **Decay of Manifestation Rate.**

## The Concept
- **Manifestation Rate ($c$):** The maximum speed at which information can be "written" into our local pocket of reality.
- **Settlement Rate ($\sigma$):** The rate at which the past "decays" into a state of non-interaction.
- **Redshift ($\mathcal{Z}$):** The loss of information density as a signal travels from a region of higher "Settlement" to our local "Pocket."

## The Math
Let $I_0$ be the initial information density of a photon at emission time $t_e$.
As the signal travels, it "decays" because the "past" is settling.

$\mathcal{Z} = \frac{\lambda_{obs} - \lambda_{emit}}{\lambda_{emit}} = \frac{\sigma(t) - \text{Manifestation Rate}}{c}$ (Simplified)

More formally, if the settlement rate $\sigma(t)$ follows a power law $\alpha t^\beta$:
The information density $I(t)$ decays as:
$I(t) = I_0 \cdot e^{-\int \sigma(t) dt}$

The observed redshift $\mathcal{Z}$ is the ratio of information lost to the local manifestation rate $c$:
$\mathcal{Z} \propto \frac{\int_{t_e}^{t_o} \sigma(\tau) d\tau}{c}$

## Tension with $\Lambda$CDM
- **$\Lambda$CDM:** Redshift is $1+z = \frac{a(t_o)}{a(t_e)}$.
- **OTSM:** Redshift is a function of the **Shedding of Information** into the "Settled" state.

**Win:** This explains why redshift is observed even in "empty" space—it is the literal "death" of the past's signal as it fails to manifest in the present.

[[003-ontological-tension-settlement-model]]
[[settlement-math]]

## Changes
- 2026-12-07 (Claude): Written by gemma4:12b and not checked by anyone. It does not follow `notes/README.md`. Read every statement as a `[guess]`.
- 2026-12-07 (Claude): It contradicts `settlement-math`, which it links to. This note says redshift is not caused by expansion; that note fits an expansion rate, a quantity that is read off redshifts. It also contradicts the human's own statement of theory 003, in which spacetime does expand.
- 2026-12-07 (Claude): The first formula subtracts a "manifestation rate" from a "settlement rate" without defining either in units. The idea that light loses energy on the way instead of space stretching is an old one, usually called tired light, and is regarded as ruled out (from memory, unverified).
