# Roadmap

Owner, 2026-12-09: **each release is bounded to one concept**; versions are cheap, so a version holds one thing. Three tiers: **Now** (the version in hand), **Soon** (real, will do, in a rough order) and **Later** (maybe; unordered; each has its notes where it was written, this page is the index). Released: 1.0 (2026-12-07, tagged `v1.0`; PlayStation, Nexus pending).

## Now

**1.1: hands** ([`docs/archive/v1.1.md`](archive/v1.1.md)). A Hand Armor slot on the frame: Factory Hand (default), Primal Hand (10), Sinister Hand (28), Hydraulic Hand (50 / 50), each its own look for both hands. Built, played and tested; the strap fix is in; the page text and changelog are drafted (`docs/release-notes.md`, `docs/release-notes.md`); the packaging dry run passes. Tagged `v1.1` (2026-12-09). Left: the owner's rewrite of the page text, at deploy. Deploy (the Bethesda description, `release-page.md`, the `docs/releases/` record, the uploads) is a separate step done when we release.

## Soon

1. **1.2: the waist fix.** Move the waist from its own piece (slot 57) to a frame slot like the hands. That gives bug [#29](https://github.com/voodoogroves/fo4-assault-frame/issues/29) (no way back to default) a real "none" option. Costs: one model per hand and waist combination (about 5 x 4), a second look slot on the frame (untested), and the released waist piece must stay in the plugin (ids are append-only), retired from recipes. Spec drafted, step 1 is the two-slot test: [`docs/v1.2.md`](v1.2.md).
2. **Novatron as its own piece** (owner, 2026-12-09; maybe 1.3 or 1.4): the Nuka-World Assaultron, not a paint option. It wears the plain Factory plates, so no new armor numbers; its look is probably the material swap `DLC04Spacebots` `010170C3` (notes moved to `docs/archive/v1.1.md`, "Moved out of 1.1").
3. **Equip only with the frame, and lock out other armor** (owner, 2026-12-09): the pieces refuse to wear without the frame, and other body armor does not layer over it. Version not set; needs a script (the mod has none today), which 1.0's notes advertise it does not need.

## Later (maybe; no order)

- **Riders on unarmed melee only** as fast and very fast melee is likely over-powered
- **new unarmed hand weapons** (the robot's claw, shock claw, blades and so on)
- **A built backdoor to turn the mod on.** Today's answer is a workaround in the page text: a cheat terminal that unlocks all robot mods opens the gate (confirmed on PlayStation, owner, 2026-12-09). A built mechanism (a perk-or-unlock gate, a holotape) is open; notes in `docs/archive/v1.1.md`.
- **Body and quest:** the discovery quest and the frame as a body (a conversion), and clothing over the frame (`docs/archive/post-v0.8.md`, items 1 and 3).
- **Survival** survival tuning - how does hunger, thirst, disease, chems, etc. work
- A **Nuka-Girl-style helmet** in place of the head - possibly making it a full "set"
- **Customizations**
  - a stealth build
  - a better end-game wasteland look
  - "clean" armor paints
- **Release notes' known limits:** pieces worn without the frame (Soon, above), clipping with bulky hardware, several on-hit effects on one piece (`docs/mod-description.md`).

## Not doing

- **A legendary slot on the pieces** (owner, 2026-12-09; Rhodes `docs/decisions.md`). Dropped, not deferred. The earlier notes (which pieces, vanilla's two routes, the open questions) are in git history, `docs/roadmap.md` before 2026-12-09.
