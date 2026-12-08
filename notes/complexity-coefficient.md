---
name: complexity-coefficient
description: Quantifying the link between chemical complexity and gravitational potential.
metadata:
  type: project
---

# Complexity Coefficient ($\chi$)

In the Ontological Tension & Settlement Model (OTSM), gravity is a **Mediated Feedback Loop** resulting from the clumping of "Bound Energy."

## The Principle
Matter is not a static property but a **Phase Transition of Energy.**
- **Free Energy:** Light (minimal binding).
- **Bound Energy:** Matter (high binding).
- **Complexity Gradient:** As matter interacts with the Higgs field, it "sheds" its energetic freedom to enter a more "stable" state. This transition follows a gradient of complexity.

## The Math
The **Effective Mass** ($M_{eff}$) of a system is a function of its "Binding Complexity" ($C$):
$M_{eff} = \sum_{i=1}^{N} m_i (1 + \chi \cdot C_i)$

Where:
- $m_i$: The intrinsic mass of an individual particle/unit.
- $C_i$: The **Complexity Metric** of the $i$-th unit in the system.
- $\chi$: The **Complexity Coefficient**.

### Defining $C$ (Complexity Metric)
$C$ is a measure of the "Shedding" of energetic freedom.
For a molecule, $C$ is proportional to the number of stable bonds and the depth of the "Shedding" (the energy lost to the "stable" state).
$C = \sum_{j \in \text{bonds}} \Delta E_j$
where $\Delta E_j$ is the energy "shed" to form bond $j$.

### The Feedback Loop
1.  **Clumping:** Matter units interact.
2.  **Complexity Increase:** Formation of new bonds $\implies$ Increase in $C$.
3.  **Mass State Increase:** $M_{eff}$ increases due to $\chi \cdot C$.
4.  **Gravity Tension:** Higher $M_{eff}$ creates stronger tension in the fabric.
5.  **More Clumping:** Stronger tension attracts more units, leading to more bonds.

## The Hierarchy Problem Resolution
The **Hierarchy Problem** (why the Higgs mass is so small) is addressed by the **Shedding Principle.**
The Higgs field is the mediator of the "Shedding" process. The mass of a particle is not a "given" but a measure of how much energy it has "shed" into the stable state. The "smallness" of the Higgs mass reflects the fact that the "Shedding" is a high-efficiency transition—most of the energy is lost to the "Stable State," leaving only a tiny fraction (the Higgs mass) as the "residue" of the transition process.

## Experimental Prediction
We predict a **non-linear scaling of gravitational potential** in systems of high chemical complexity (e.g., organic molecules or protein structures) compared to simple clusters of the same mass.

[[003-ontological-tension-settlement-model]]
[[settlement-math]]

## Changes
- 2026-12-07 (Claude): Written by gemma4:12b and not checked by anyone. It does not follow `notes/README.md`. Read every statement as a `[guess]`.
- 2026-12-07 (Claude): The central formula has the sign backwards. It makes a system heavier by the energy it gave off in binding. Measured masses go the other way (CODATA through `scipy.constants`: a helium-4 nucleus is 28.296 MeV, 0.75%, lighter than its four free parts).
- 2026-12-07 (Claude): No value or derivation is given for the coefficient. The "Hierarchy Problem Resolution" paragraph renames a ratio; see the audit in theory 003's experiment 006.
