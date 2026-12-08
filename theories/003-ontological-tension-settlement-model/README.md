# 003: Matter settles into mass, and a deepening pocket makes expansion look accelerated

**Status:** open
**Started:** 2026-12-01

Also filed as the "Ontological Tension & Settlement Model" (OTSM). That name came from an AI's elaboration of the idea, not from the human; the folder keeps it so links do not break.

## The idea, in the human's words

Handed in 2026-12-01 and copied unchanged from the first block of `ideas/0001-ontological-tension-settlement-model/initial-handoff.md`. The rest of that file is an AI's elaboration and is not part of the statement.

> idk if I was thinking exactly in those terms as complexity, but maybe we can define it
>
> my point was that as matter of mass clump together, the clumped mass increases the gravity of the region, which in turn attract other objects that interact with gravity, as in other objects with mass
>
> basically gaining mass can be defined as losing masslessness, if that makes sense - so maybe matter that behaves the LEAST like energy would inherently have more mass (essentially high energy density in matter form) and I think particles becoming atoms becoming molecules becoming organic molecules becoming highly complex proteins etc. would somehow be shedding a lot of their "energetic state" and gaining their "mass state" -- I guess I'm thinking that if atoms clump together with molecules to attain a more "stable" state, then that process can loop until more and more stable matter is formed in their lowest energy state, goes up in mass, and increases gravity and becoming a high attractor of other gravity-bearing objects, thereby forming a loop until blackhole
>
> if you're following me there, then imagine if spacetime was always expanding at the same rate/acceleration/whatever function, and that function was static but strictly greater than C, then after the big bang in that highly condensed state of the universe, spacetime was tiny so all existence happened inside it with almost NO matter (i.e. NO gravity) and spacetime did its thing as it does, it expanded around the whole system, but by the time that could happen, matter had already started forming and creating loops as I mentioned above - but not the entirety of the universe could be kept together, so most of the matter parts of the universe drifted away from each other and the parts that were close enough, started forming galaxies and such - if the expansion of spacetime made it impossible for light from the outermost galaxies to ever reach the insides, then essentially for any observer inside, those galaxies have already died bc NO matter there could ever interact with anything here, and eventually that gravity loop will cause them to collapse into black holes or whatever that finishes the cycle of matter's existence, so the edge of the universe could just be very distant primordial galaxies that have started collapsing from our perspective bc their existence could never be observed from here, which would create a persistent tension on the spacetime around us
>
> essentially bundling this concept with the "pocket" concept, we can probably say that in a local system, if matter always tends to clump together and gain more and more mass, they would perpetually increase gravity inside the system as long as there's new mass coming in (or being produced) and this creates a local tension against the overall spacetime expansion tension which would create the effect of the accelerating expanse from someone within the ever deepening pocket
>
> help me construct the idea here, I'm throwing stream of consciousness intuition out here but I dont know how much of it can hold up

## Claude's reading

Draft, not yet confirmed by the human. The statement has two halves.

The first is about matter. As matter settles into more stable, bound forms (particles to atoms to molecules and on up), it becomes less like energy and more like mass. More mass means more gravity, which pulls in more matter, and the loop runs until a black hole.

The second is about the universe. Spacetime expands by one fixed rule, faster than light. Matter began clumping before the expansion could pull everything apart, so what was close enough stayed together as galaxies and the rest drifted out of reach. Galaxies whose light can never reach us are as good as dead to us; they go on to collapse, and that leaves a lasting tension on the spacetime around us. Meanwhile our own region keeps clumping and deepening its gravity "pocket". Seen from inside a pocket that keeps deepening, a steady expansion looks like an accelerating one.

So on this reading nothing is speeding up the expansion. The acceleration we measure is an effect of where we are looking from.

## Claims

Claude's breakdown, for the human to correct. Nothing here has been tested in this repo. Where a claim runs into established physics, the Evidence column says so.

| ID | Claim | Tag | Status | Evidence |
|----|-------|-----|--------|----------|
| C1 | Binding adds mass: matter that settles into a more stable, bound form weighs more than its parts did | `[guess]` | refuted as read | Measured masses go the other way. `[known]`, CODATA values through `scipy.constants` 1.18.1: a deuteron is 2.2246 MeV (0.12%) lighter than a free proton plus a free neutron; a helium-4 nucleus is 28.296 MeV (0.75%) lighter than its four parts; a hydrogen atom is 13.6 eV lighter than its proton and electron. A bound system weighs less, by the energy it gave off |
| C2 | More mass in a region means more gravity, which draws in more mass, and so on | `[guess]` | untested | This is standard physics and does not need C1: clumps grow by gathering more matter, not by binding (from memory, unverified; no source note yet) |
| C3 | The loop ends in a black hole | `[guess]` | untested | Standard physics says only for the heaviest clumps; pressure and spin halt the rest as stars, planets and galaxies (from memory, unverified) |
| C4 | Spacetime expands by one fixed rule, strictly faster than light | `[guess]` | untested, needs restating | Expansion is a rate per distance, not one speed. `[derived]` Things recede faster than light beyond a distance of c divided by the rate, and slower inside it. `[numeric]` With `astropy.cosmology.Planck18` (astropy 8.0.3) that distance is 14.45 billion light years today. In that fitted model the rate is not fixed: 0.667 per billion years at age 1 billion years, 0.069 today |
| C5 | Galaxies whose light can never reach us can never affect us | `[guess]` | untested | Agrees with the standard picture of a cosmic horizon (from memory, unverified) |
| C6 | Those unreachable galaxies, as they collapse, leave a lasting tension on the spacetime around us | `[guess]` | untested | Pulls against C5 as read. In general relativity gravity's influence travels at the speed of light too, so what can never send us light can never send us a pull either (from memory, unverified). Needs the human to say what the tension is and how it gets here |
| C7 | Our region keeps clumping and deepening its gravity pocket, and from inside it a steady expansion looks accelerated | `[guess]` | untested | The core of the theory. Mainstream view: the acceleration is real and driven by dark energy, whose nature is unknown. Explaining it instead by our position in an uneven universe has been tried and is not accepted (from memory, unverified) |

Claim statuses: **untested** · **supported** · **refuted** · **untestable** (with what we have) · **trivial** (true, but true of any theory, so it tells us nothing).

## What would kill it

Not set yet. C1 is already contradicted as read. If the human confirms that reading, the theory needs C2 to carry the loop on its own, which standard physics allows.

For C7, a real test would have to reproduce how the measured expansion rate changed over time: slowing for roughly the first 7.6 billion years, speeding up since (`astropy.cosmology.Planck18`). Matching today's rate alone proves nothing, because the rate is close to one over the age of the universe for any model that grows roughly in a straight line (rate times age is 0.954 in Planck18).

## Prior art

Nothing has been looked up yet. Leads to check, all from memory and unverified: gravitational instability (C2), the cosmic event horizon (C5), and attempts to explain acceleration by local unevenness, such as local-void models and "backreaction" (C7).

## Open questions

For the human:

1. C1: did you mean that binding itself adds mass, or that a clump gains mass because more matter joins it? The first is contradicted by measurement; the second is standard physics.
2. C4: what stays fixed? The expansion rate per distance, the speed at some edge, or something else?
3. C6: what is the "tension" from the unreachable galaxies, and what would we measure if it were there?

## History

Before 2026-12-07 this folder held seventeen experiments, a card and a journal written by a local model (gemma4:12b) running without review. An audit found that none of it tested anything, and it was removed. The journal has the account, and the git tag `archive/gemma-sessions-2026-12` has every file with its audit.
