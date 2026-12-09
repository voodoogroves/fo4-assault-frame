# Roadmap after 1.0

Owner, 2026-12-07. 1.0 (the base values release) shipped today. **Only 1.1 is scheduled; everything else is "later" and unordered.** Each later item has its notes where it was written; this page is the index.

## 1.1: hands ([`docs/v1.1.md`](v1.1.md))

- **Hands (owner, 2026-12-08, redesigned):** a Hand Armor slot on the frame (Factory Hand, Primal Hand, Sinister Hand, Hydraulic Hand), each its own look and its own numbers for both hands (`docs/v1.1.md`, "The hands"). Factory, Primal and Sinister are played; Hydraulic (the Mechanist gauntlet and glove, both hands) is next.
- Riders on unarmed melee only.
- New hand weapons (unarmed).
- **A backdoor to turn the mod on** (owner, 2026-12-07): skips the robot unlocks and the Automatron quest need, not the perks; replaces the old console batch file; mechanism not designed (`docs/v1.1.md`, item 5).
- **Novatron look** (owner, 2026-12-07: "sure"): the Nuka-World Assaultron as a paint option, via `DLC04Spacebots` `010170C3`. Armor values: checked, it wears the plain Factory plates, so no new numbers (`docs/v1.1.md`).

## Later (not scheduled, no order)

- **Waist onto the frame** (owner, 2026-12-08): move the waist from its own piece (slot 57) to a frame slot like the hands; would also fix bug #29 (no way back to default) with a real "none" option. Costs: one model per hand and waist combination (about 5 x 4), a second look slot on the frame (untested), and the released waist piece must stay in the plugin (ids are append-only), retired from recipes. Not designed.
- **Body and quest:** the discovery quest and the frame as a body (a conversion), and clothing over the frame (`docs/post-v0.8.md`, items 1 and 3).
- **Sets and balance:** the "Armageddon" set (Fury arms, legs and the rest peeled out of 1.0), the Tier slot (`docs/v0.9.md` wish list), carry weight penalties coming back, the base Assaultron limbs' own features (health +60, +20% melee), local tunings (`docs/v1.0.md`).
- **Balance watch: Hydraulic Hand is 50 DR / 50 ER on its own** (owner, 2026-12-08): for defense many players may simply wear it, on any kit, so a Wasteland build (ER 0 to 5 a piece) gets 50 ER from two gloves, about a quarter of the "balanced" 200 to 250 band (Alexandria `fo4-survival-dr-er-benchmarks`). Left as the robot's own numbers for now; revisit on feedback.
- **Hand armor and melee (checked 2026-12-08):** the robot's hand armors carry armor only (Hydraulic +25 DR and ER, Sinister +14 and Primal +5 with a carry weight penalty we drop), read from `DLCRobot.esm`; the +5% melee boost is on the Actuated, Voltaic and Hydraulic arms, which we already carry.
- **Legendary slot on the pieces** (owner, 2026-12-08): nearly all armor can take a legendary effect, even power armor (rarely), so the pieces could too. Vanilla gets one in two ways: (a) a random drop from the loot table, or (b) a function or mod that moves a legendary effect from one armor to another. For us (b) is the likely route; (a) only if a piece is in a loot list. **Which pieces (owner, 2026-12-08): at most the chest, each arm and each leg (five); not the back, waist, hands or the frame.** Open: how it interacts with the built-in effect each piece already has and with the one-on-hit-rider limit, and whether a transfer works on our records. Not designed; read Alexandria `fo4-modular-armor-mods` and the Creation Kit wiki first.
- **Scripts:** the equip-only-with-frame script, reshaping pieces to fit, the survival rework.
- **Looks:** Nukatron options (owner, 2026-12-07); a **clean paint option** with no wear or rust (owner, 2026-12-08); a synth (not-flesh) hand option (`docs/v1.1.md`, "Open").
  - **Novatron:** moved into 1.1 (above).
  - **Nukatron** is a different robot: separate part models (`meshes/actors/dlc04/nukatron/`, with the Nira variants) and their own materials, no paint record. Needs its own models. Not looked at.
  - A Nuka-Girl-style helmet in place of the head, a stealth build, the left forearm plate, Fury's arms and legs.
- **Release notes' known limits:** pieces worn without the frame, clipping with bulky hardware, several on-hit effects on one piece (`docs/release-notes-1.0.md`).
