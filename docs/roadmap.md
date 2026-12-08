# Roadmap after 1.0

Owner, 2026-12-07. 1.0 (the base values release) shipped today. **Only 1.1 is scheduled; everything else is "later" and unordered.** Each later item has its notes where it was written; this page is the index.

## 1.1: hands ([`docs/v1.1.md`](v1.1.md))

- **Hands (owner, 2026-12-08, redesigned):** a Hand Armor slot on the frame (Factory Hand, Primal Hand, Sinister Hand, Hydraulic Hand), each its own look and its own numbers for both hands (`docs/v1.1.md`, "The hands"). Factory, Primal and Sinister are played; Hydraulic (the Mechanist gauntlet and glove, both hands) is next.
- Riders on unarmed melee only.
- New hand weapons (unarmed).
- **A backdoor to turn the mod on** (owner, 2026-12-07): skips the robot unlocks and the Automatron quest need, not the perks; replaces the old console batch file; mechanism not designed (`docs/v1.1.md`, item 5).
- **Novatron look** (owner, 2026-12-07: "sure"): the Nuka-World Assaultron as a paint option, via `DLC04Spacebots` `010170C3`. Armor values: checked, it wears the plain Factory plates, so no new numbers (`docs/v1.1.md`).

## Later (not scheduled, no order)

- **Body and quest:** the discovery quest and the frame as a body (a conversion), and clothing over the frame (`docs/post-v0.8.md`, items 1 and 3).
- **Sets and balance:** the "Armageddon" set (Fury arms, legs and the rest peeled out of 1.0), the Tier slot (`docs/v0.9.md` wish list), carry weight penalties coming back, the base Assaultron limbs' own features (health +60, +20% melee), local tunings (`docs/v1.0.md`).
- **Scripts:** the equip-only-with-frame script, reshaping pieces to fit, the survival rework.
- **Looks:** Nukatron options (owner, 2026-12-07); a **clean paint option** with no wear or rust (owner, 2026-12-08); a synth (not-flesh) hand option (`docs/v1.1.md`, "Open").
  - **Novatron:** moved into 1.1 (above).
  - **Nukatron** is a different robot: separate part models (`meshes/actors/dlc04/nukatron/`, with the Nira variants) and their own materials, no paint record. Needs its own models. Not looked at.
  - A Nuka-Girl-style helmet in place of the head, a stealth build, the left forearm plate, Fury's arms and legs.
- **Release notes' known limits:** pieces worn without the frame, clipping with bulky hardware, several on-hit effects on one piece (`docs/release-notes-1.0.md`).
