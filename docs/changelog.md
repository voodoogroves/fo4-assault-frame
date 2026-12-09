# assaultron-armor: changelog

**Newest first.** One entry per version; add the next version above the last. This is the source for the Nexus changelog and the Bethesda.net release-notes field. The long page text (what the mod is, install, known issues) is [`release-notes.md`](release-notes.md); the per-channel upload records are in [`releases/`](releases/). Facts tagged "check" in square brackets need confirming before upload.

## 1.2 (in progress; draft 2026-12-09, the waist only)

**The waist is now a frame option.** The frame has a **Waist** slot at the armor workbench beside Hand Armor, so a waist can always be taken off again (bug #29: once a waist was installed on the old Waist piece there was no way back to nothing).

| Option | Damage / energy resistance | Carry weight |
|---|---|---|
| No Waist (default) | none | none |
| Hydraulic Waist | 25 / 25 | +10 |
| Primal Waist | 5 / 0 | none |
| Factory Storage Waist | 4 / 2 | +20 |
| Primal Storage Waist | 5 / 0 | +20 |

- Same four waist models, numbers and recipes as 1.0; they combine with every hand option (20 combined looks), and every paint color applies.
- **Removed: the Waist piece.** It is no longer craftable at the Chemistry Station, and a Waist piece in a 1.0 save disappears on load. Install a waist on the frame instead.
- Frames crafted in 1.0 have the Waist slot too (they start with nothing installed, which is No Waist).
- The Waist piece's body slot 57 is free again.

## 1.1 (draft 2026-12-09, hands only; tagged v1.1)

**Hands.** The frame now has a **Hand Armor** slot at the armor workbench. Every option replaces the frame's hands, on both hands, in third and first person:

| Option | Look | Damage / energy resistance |
|---|---|---|
| Factory Hand (default) | the wetsuit gloves of 1.0 | none |
| Primal Hand | gloves plus the light metal guard | 10 |
| Sinister Hand | gloves plus the heavy metal guard with its hooked spike | 28 |
| Hydraulic Hand | the Mechanist's steel gauntlet and glove | 50 / 50 |

- Hydraulic Hand takes 16 paint colors (Original and No Paint leave it gunmetal).
- Hand armor is no longer folded into the arm pieces; it comes from this slot. [check: confirm arm resistances against `docs/values.md` before upload]
- Frames crafted in 1.0 show your own hands until you install a hand option. New frames start with the Factory Hand.
- **Unlocking without playing Automatron:** a cheat terminal that unlocks all robot mods opens the recipe gate (tested on PlayStation). Perk requirements still apply.

**Known issues (new).**
- The Primal and Sinister guards are on the **right** forearm only (the left has the Pip-Boy).
- Hydraulic Hand has no tube on the left arm: it clipped through the Pip-Boy.
- Hydraulic Hand: the back of the hand stays gunmetal in every color.
- The hands use slots 34 and 35, inside the frame's slots 33 to 40 (full list in the page notes, "Body slots in use"). Gloves or other gear from other mods in those slots will overlap with the frame; not tested.

## 1.0 (2026-12-07): first release

The Assaultron Frame (the robot's own body as underarmor) with seven armor pieces over it, 81 models from every robot workbench kit, paint on every piece, 52 armor linings, four frame modules (Default, Tesla Coils, Radiation Coils, Infiltration Systems), the robot's own resistances, effects, recipes and descriptions, hand armor folded into the arms, +5% melee damage on the Actuated, Voltaic and Hydraulic arms, and a "MISC - ASSAULTRON ARMOR" tab at the chemistry station. No scripts. Released on PlayStation (Bethesda.net); Nexus pending.

Known issues: Hydraulic chest stagger is unconfirmed; pieces can be worn without the frame; backpacks can clip through the Back piece; vanilla female body only really tested.
