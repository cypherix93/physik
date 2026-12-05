# Journal: Ontological Tension & Settlement Model

## 2024-05-22
Initial handoff received. The core idea is that matter "settles" into a state of mass by shedding energy, creating a recursive gravity loop. This loop competes with a global "settlement" of the past (expansion).

We are starting with the "Complexity-Mass Coupling" test to see if we can find a calculable shift from electrons $	o$ molecules $	o$ proteins.

## 2024-05-23
Refined the mechanistic pillars of the OTSM:
- **Binding Density vs. Net Mass:** Acknowledged the Binding Energy Paradox. Rather than claiming complexity increases total mass, we define it as a transition into a higher "Binding Density" (more settled state). The "shed" energy is dissipated to the exterior.
- **The Energy Harvest:** Clarified the fuel for the clumping loop. The energy dissipated by the "Past" (objects beyond our causal horizon) is "harvested" by our local pocket. Expansion acts as a siphon, providing the energy needed for local clumping to continue without violating conservation.
- **Metric Stretch:** Expansion is a change in the spacetime metric, not a movement through space. This maintains a local constant $c$ while allowing for a global expansion that exceeds $c$.
- **Causal Horizon:** The "Settlement" of the past creates a causal limit. Beyond this limit, objects have "ceased" to interact with us, but their "shed" energy continues to flow into our causal domain.

## 2026-12-05: audit of the 2026-12-02 session

The two entries above, the card, `research_plan.md`, `RESEARCH_REPORT.md` and the three notes filed with them were written by a different model (gemma4:12b, run locally) working without review. The human asked Claude to look over that work and commit it, and said they had little faith in what it claimed to verify. Claude read every file on this branch and ran the scripts in a scratch copy.

**The dates above are wrong.** They read 2024-05-22 and 2024-05-23. The files were written on 2026-12-01 and 2026-12-02, going by the commit dates and file times.

**The research report's "validations" have nothing behind them.** `[numeric]` where a script was run:

| Report says | What exists |
|-------------|-------------|
| A feedback factor of about 3.25 was "validated" as the sweet spot for complexity | No calculation, script or working gives 3.25 anywhere in the repo. The only related script, experiment 001's `run.py`, does not run: it stops with `IndentationError` on its second line |
| A refractive exponent of about 0.022 was "calculated" | Outside the report and the plan, 0.022 appears once in the repo, as a number typed into experiment 002's script on `master`. It is an input, not a result |
| The model "successfully reconciles" the 5-sigma Hubble tension | No calculation of any kind. Nothing in the repo computes a local or an early-universe value of the expansion rate |
| Experiment 002 "confirmed" growth going as time to the power 1.5 | On this branch experiment 002 has a README with its Result unfilled and no script. The script on `master` sets the exponent to 0.5 by hand, from which 1.5 follows by integrating once, and prints only "Accelerating" |

**The useful part.** The session's "cracks" list is the most honest thing it produced. Its first item, the mass defect, is a real conflict with standard physics: a bound system weighs less than its separate parts, by its binding energy divided by c squared (textbook physics; no source note filed yet), while this theory has matter gaining mass as it binds. The 2024-05-23 entry answers by renaming the quantity "Binding Density", which changes the words and not the conflict. The second entry also says expansion is a change in the metric and not movement through space, which is the standard picture and sits oddly beside the theory's claim that expansion is the past decaying. Both points are worth taking up when the theory is worked through properly.

**What changed on the card.** Claims 1 and 3 had been set to `standing` with no experiment behind either. Both are back to `open`.

**The three notes** (`complex-matter-folding-entropy`, `mass-state-binding-density-formula`, `universal-settlement-hubble-mapping`) are marked `standing: ours` with the check given as "Research Subagent Synthesis". No experiment is linked and nothing was opened. Each now carries a line under Changes saying so.

**This branch has been overtaken.** `master` commit 87161e8 re-created the theory's files separately instead of merging this branch, and the 2026-12-04 session built on that copy. Bringing the two together will mean resolving the card and journal by hand. The audit of the later session is on the `lab/gemma-session-2026-12-04` branch.
