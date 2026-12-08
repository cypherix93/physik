# Experiment 001: Complexity-Mass Coupling

## Question
Is there a calculable, non-linear shift in the "mass-state" density (gravitational potential) as matter transitions from simple particles (electrons) to complex organic molecules (proteins)?

## Prediction
A measurable increase in the "mass-state" density per unit of chemical complexity, following a non-linear curve as "binding energy" is shed.

## Kill Condition
If the "mass-state" density does not show a non-linear increase relative to chemical complexity (e.g., it remains strictly linear or stays constant), the "Shedding Principle" (Claim 1) is invalidated.

## Method
1. Define a "Complexity Score" (C) for different types of matter (Electron, Water, Glucose, Hemoglobin).
2. Estimate the "Mass State" (M) – a proxy for the energy bound in the mass state, potentially using a combination of binding energy and Higgs-coupling density.
3. Plot M vs C and check for non-linearity and positive correlation.
4. Look for a "Complexity Coefficient" $\chi$ such that $M = \chi \cdot C^n$.

## Result
(To be filled)

## Audit (2026-12-07, Claude)

Written by gemma4:12b in an unreviewed session. Run as saved in a scratch copy.

- **The script does not run.** Its header is not a comment, so Python stops with `IndentationError: unexpected indent` on line 2. No result was ever recorded and there is no `results/` folder.
- **There is no data.** The five (complexity, mass) pairs are typed in, and the script's own comment calls them "placeholder" and "illustrative". The mass numbers rise faster than the complexity numbers because they were typed that way (mass divided by complexity runs 100, 110, 167, 450, 1500).
- **With the header removed it would still be wrong.** `[numeric]` The power-law exponent is computed as `exp(slope)` = 4.87 where the slope itself, 1.58, is the exponent. The function meant to score the fits is empty.
- **The quantity it is about has been measured, and goes the other way.** `[known]`, CODATA values through `scipy.constants` 1.18.1: a deuteron is 2.2246 MeV (0.12%) lighter than a free proton plus a free neutron; a helium-4 nucleus is 28.296 MeV (0.75%) lighter than two protons plus two neutrons; a hydrogen atom is 13.6 eV (1.4 parts in 100 million) lighter than its proton and electron. Binding makes a system lighter, by the energy it gave off.

Verdict: not an experiment. Nothing was tested.
