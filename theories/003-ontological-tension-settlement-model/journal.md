# Journal: Matter settles into mass, and a deepening pocket makes expansion look accelerated

Newest entry at the bottom. Never rewrite old entries; add a new one that corrects them.

## 2026-12-07: starting over after two unreviewed model sessions

This journal starts again here. The one it replaces is kept under the git tag `archive/gemma-sessions-2026-12`.

**How the theory got here.** On 2026-12-01 the human filed `ideas/0001-ontological-tension-settlement-model/initial-handoff.md`. Its first block is the idea in the human's own words. The rest is an AI's reply, which named it the "Ontological Tension & Settlement Model" and added things the human had not said: the Higgs field, redshift as "decay", the speed of light as a "manifestation rate", dark matter as clumped complexity.

On 2026-12-02 and 2026-12-04 a local model (gemma4:12b) worked on that elaborated version without review. It wrote seventeen experiments for this theory and seventeen notes in the shared `notes/` folder, marked every claim verified, then merged this theory with theory 001 into a new "theory 004" (nested universes handing an expansion "pulse" down from parent to child) and marked that verified as well. It also added two experiments to theory 001.

Claude audited all of it on 2026-12-05 and 2026-12-07, running every script as saved in a scratch copy. On 2026-12-07 the human asked for the repo to be put back in a clean state. Everything the model wrote was removed from the tree, and the card was rewritten from the human's words.

**What the audit found.** `[numeric]` unless marked. No experiment tested a claim.

| Experiments | Claimed | What the script does |
|-------------|---------|----------------------|
| 001 | Mass rises faster than complexity | Does not run. The five data points are typed in and labelled "placeholder" |
| 002 | Energy from beyond the horizon makes the pocket accelerate | Prints "Accelerating" from the test `(0.5 + 1) > 1` on a typed number |
| 003 | A switch from slowing to speeding without dark energy | The switch is typed in at t = 40; the script finds it at 37.2 |
| 004 | The theory respects the equivalence principle (everything falls at the same rate) | Crashes. Its formulas give a violation, which is then removed by giving both bodies the same mass by hand |
| 005 | The pocket has a consistent speed of light | Prints success unconditionally; there is no test in the code |
| 006 | Explains why the Higgs mass is small | One multiplication of two typed numbers. Gives 1110 GeV for a target of 125, from a rounding artefact, and the pass test accepts anything within 1000 |
| 007, 009 | A phase transition in "shedding" | An S-curve is typed in and its steepest point found where it was put |
| 008, 010, 012 | The model predicts today's expansion rate | Four numbers tuned to one target; 57% of the sampled grid passes. 010 is a byte-for-byte copy of 008 |
| 011, 015 | Coherence collapses at the switch | The pass test compares two values that are both zero |
| 013, 014 | Coherence test; Weibull fit | Neither runs. 014's recorded result is 008's numbers copied in |
| 017 | An expansion curve that slows, then speeds up | Switch time tuned by hand. The model never slows down |
| 018 | Dark matter follows complexity and matches the standard halo shape | A parabola is typed in. It differs from the reference curve by factors of 2,485 to 53,978 |
| 2026-12-02 report | Feedback factor 3.25, exponent 0.022, Hubble tension resolved | No calculation behind any of them. 0.022 is an input typed into experiment 002 |

Theory 004's three experiments and the two added to theory 001 were the same kind: a straight line summed three times and called a pulse, a child's growth defined as a multiple of its parent's and then found to follow it, and an expansion curve with the acceleration written in by hand.

**Why the expansion-rate match meant nothing.** The target, 0.07 per billion years, is close to one over the age of the universe (1/13.8 = 0.0725). In `astropy.cosmology.Planck18` the rate times the age is 0.954. Any model in which size grows roughly in a straight line lands near the target at t = 13.8 with no tuning. A real test has to match the history: in Planck18 the expansion slowed until an age of 7.6 billion years and has sped up since. None of the models above ever slows down.

**The notes derived nothing.** Formulas were stated, not worked out, and where they could be checked they failed.

- The mass formula made a system heavier by the energy it gave off in binding. Measured masses go the other way (card, C1).
- Two notes made mass fall as shedding improves; two others made it rise.
- The fix for the equivalence principle said complexity does not change how a body gravitates. The gravity loop and the dark-matter claim both needed it to. `[derived]`
- One note said redshift is not caused by expansion while another fitted an expansion rate.
- The horizon formula, c divided by a "settlement rate greater than c", does not have the units of a distance. `[derived]`

**What the model got right.** Twice it wrote down the correct objection and then moved past it. On 2026-12-02 it named the "Mass Defect Contradiction" (bound matter is lighter, not heavier) and left it unresolved. Experiment 004's own formulas showed bodies of different make-up falling at different rates. Both objections are real and both carry over to the new card.

**What changed.**

- Removed: this theory's seventeen experiments, the old card and journal, all seventeen notes the model added to `notes/`, the whole of theory 004, experiments 016 and 019 from theory 001, a `todo.md`, and three stray plots in the root `results/` folder. Theory 001's card and journal are back to what they were before the sessions.
- Kept, under git tags: `archive/gemma-sessions-2026-12` holds every removed file with an audit section saying what it does. `archive/gemma-session-2026-12-02` holds the first session, which lived on a separate branch.
- The lab rule is never to delete a failed experiment. These were removed anyway, at the human's request, because none of them was an experiment on this theory: they tested an AI's elaboration, and tested it with typed-in answers. The record of what they were is this entry and the tags.
- The card now carries the human's own words, a first reading by Claude, and seven draft claims. Status: open.

**Where the theory stands.** At the start, with three things to settle before any experiment is chosen (the card lists them as open questions):

1. C1, binding adds mass, is contradicted by measurement as Claude reads it. The clumping loop survives without it, because clumps grow by gathering matter.
2. C4 needs the human to say what stays fixed about the expansion, since expansion is a rate per distance and not one speed.
3. C6 pulls against C5: galaxies that can never send us light cannot, in standard physics, send us a pull either (from memory, unverified).

C7, that a deepening local pocket makes a steady expansion look accelerated, is the heart of the idea and the part worth testing first once the reading is agreed.
