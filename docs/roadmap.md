# Roadmap

Owner, 2026-12-09: **each release is bounded to one concept**; versions are cheap, so a version holds one thing. Three tiers: **Now** (the version in hand), **Soon** (real, will do, in a rough order) and **Later** (maybe; unordered; each has its notes where it was written, this page is the index). Released: 1.0 (2026-12-07, tagged `v1.0`; PlayStation, Nexus pending).

## Now

**1.3: the Novatron Factory tier** (owner, 2026-12-09; spec [`v1.3.md`](v1.3.md)). Not a paint: a real kit of six pieces on the Factory plate geometry with the Nuka-World Assaultron materials named in the model (so no paint changes them), gated on the Nuka-World robot-part unlock (`co_DLC04Bot_Torso_Nukatron_Global`). Requires all the DLCs (Rhodes `docs/decisions.md`, 2026-12-09). Pieces first, numbers and perks after. Branch `feature/v1.3-novatron`.

Earlier: 1.1 (hands) and 1.2 (waist) are built, played and tested; 1.1 is tagged `v1.1`, 1.2 is waiting for the owner's tag. Deploy is a separate step done when we release.

## Soon

1. **Equip only with the frame, and lock out other armor** (owner, 2026-12-09): the pieces refuse to wear without the frame, and other body armor does not layer over it. Version not set; needs a script (the mod has none today), which 1.0's notes advertise it does not need.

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
