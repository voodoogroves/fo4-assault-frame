# Roadmap

Owner, 2026-12-09: **each release is bounded to one concept**; versions are cheap, so a version holds one thing. Three tiers: **Now** (the version in hand), **Soon** (real, will do, in a rough order) and **Later** (maybe; unordered; each has its notes where it was written, this page is the index). Released: 1.0 (2026-12-07, tagged `v1.0`; PlayStation, Nexus pending).

## Now

**1.1: hands** ([`docs/archive/v1.1.md`](archive/v1.1.md)). A Hand Armor slot on the frame: Factory Hand (default), Primal Hand (10), Sinister Hand (28), Hydraulic Hand (50 / 50), each its own look for both hands. Built, played and tested; the strap fix is in; the page text and changelog are drafted (`docs/release-notes.md`, `docs/changelog.md`); the packaging dry run passes. Tagged `v1.1` (2026-12-09). Left: the owner's rewrite of the page text, at deploy. Deploy (the Bethesda description, `release-page.md`, the `docs/releases/` record, the uploads) is a separate step done when we release.

## Soon

1. **1.2: the waist fix.** Move the waist from its own piece (slot 57) to a frame slot like the hands. That gives bug [#29](https://github.com/voodoogroves/fo4-assault-frame/issues/29) (no way back to default) a real "none" option. Costs: one model per hand and waist combination (about 5 x 4), a second look slot on the frame (untested), and the released waist piece must stay in the plugin (ids are append-only), retired from recipes. Spec drafted, step 1 is the two-slot test: [`docs/v1.2.md`](v1.2.md).
2. **Novatron as its own piece** (owner, 2026-12-09; maybe 1.3 or 1.4): the Nuka-World Assaultron, not a paint option. It wears the plain Factory plates, so no new armor numbers; its look is probably the material swap `DLC04Spacebots` `010170C3` (notes moved to `docs/archive/v1.1.md`, "Moved out of 1.1").
3. **Equip only with the frame, and lock out other armor** (owner, 2026-12-09): the pieces refuse to wear without the frame, and other body armor does not layer over it. Version not set; needs a script (the mod has none today), which 1.0's notes advertise it does not need.

## Later (maybe; no order)

- **Riders on unarmed melee only**, and **new unarmed hand weapons** (the robot's claw, shock claw, blades and so on): a pair. Notes in `docs/archive/v1.1.md`, "Moved out of 1.1".
- **A built backdoor to turn the mod on.** Today's answer is a workaround in the page text: a cheat terminal that unlocks all robot mods opens the gate (confirmed on PlayStation, owner, 2026-12-09). A built mechanism (a perk-or-unlock gate, a holotape) is open; notes in `docs/archive/v1.1.md`.
- **Body and quest:** the discovery quest and the frame as a body (a conversion), and clothing over the frame (`docs/archive/post-v0.8.md`, items 1 and 3).
- **Sets and balance:** the "Armageddon" set (Fury arms, legs and the rest peeled out of 1.0), the Tier slot (`docs/archive/v0.9.md` wish list), carry weight penalties coming back, the base Assaultron limbs' own features (health +60, +20% melee), local tunings (`docs/archive/v1.0.md`).
- **Balance watch: Hydraulic Hand is 50 DR / 50 ER on its own** (owner, 2026-12-08): for defense many players may simply wear it, on any kit, so a Wasteland build (ER 0 to 5 a piece) gets 50 ER from two gloves, about a quarter of the "balanced" 200 to 250 band (Alexandria `fo4-survival-dr-er-benchmarks`). Left as the robot's own numbers for now; revisit on feedback.
- **Hand armor and melee (checked 2026-12-08):** the robot's hand armors carry armor only (Hydraulic +25 DR and ER, Sinister +14 and Primal +5 with a carry weight penalty we drop), read from `DLCRobot.esm`; the +5% melee boost is on the Actuated, Voltaic and Hydraulic arms, which we already carry.
- **Scripts:** reshaping pieces to fit, the survival rework.
- **Looks:** Nukatron options (owner, 2026-12-07); a **clean paint option** with no wear or rust (owner, 2026-12-08); a synth (not-flesh) hand option (`docs/archive/v1.1.md`, "Open").
  - **Nukatron** is a different robot: separate part models (`meshes/actors/dlc04/nukatron/`, with the Nira variants) and their own materials, no paint record. Needs its own models. Not looked at.
  - A Nuka-Girl-style helmet in place of the head, a stealth build, the left forearm plate, Fury's arms and legs.
- **Release notes' known limits:** pieces worn without the frame (Soon, above), clipping with bulky hardware, several on-hit effects on one piece (`docs/mod-description.md`).

## Not doing

- **A legendary slot on the pieces** (owner, 2026-12-09; Rhodes `docs/decisions.md`). Dropped, not deferred. The earlier notes (which pieces, vanilla's two routes, the open questions) are in git history, `docs/roadmap.md` before 2026-12-09.
