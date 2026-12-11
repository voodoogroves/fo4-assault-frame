# assaultron-armor: release notes

Newest first. One short section per version, a few lines each; add the next version above the last. This is the source for the Nexus changelog and the Bethesda.net release-notes field. What the mod is, install steps and known issues are in [`mod-description.md`](mod-description.md); the per-channel upload records are in [`releases/`](releases/).

## 1.3
- Added the Novatron set (needs Nuka-World): six Novatron pieces and a Novatron Torso on the frame. Each gives 14 damage and 8 energy resistance; the full set gives +25% damage. Recipes need Armorer 4 and Robotics Expert 3.
- The frame's Waist slot is now the Torso slot (Standard Torso is the default and replaces No Waist; nothing else changes for your waist options).
- Added the Novatron Paint (cosmetic): gold frame, white plates, and the Hydraulic Hand and the Primal and Sinister guards tinted to match.
- **Now needs all the DLCs** (Nuka-World is a fourth master). A save made on 1.2 loads; the new Novatron options appear at the workbenches.

## 1.2
- The waist is now a frame option at the armor workbench (No Waist, Hydraulic, Primal, Factory Storage, Primal Storage), not a separate piece. A waist can be taken off again (resolves bug #29).
- Every waist works with every hand option and every paint color; numbers and recipes are the same as the old Waist piece.
- Removed the Waist piece from the Chemistry Station; a Waist piece in a 1.0 save disappears on load. Install a waist on the frame instead.
- A frame crafted in 1.0 has the Waist slot too (starts as No Waist), and shows your own hands until you install a hand option.

## 1.1
- Added a Hand Armor slot on the frame: Factory Hand (default), Primal Hand, Sinister Hand, Hydraulic Hand. Hydraulic Hand takes 16 paint colors.
- Hand armor numbers now come from the hands, not the arm pieces.
- A cheat terminal that unlocks all robot mods opens the recipe gate without playing Automatron.
- Known: the Primal and Sinister guards are on the right forearm only; Hydraulic Hand has no tube on the left arm.

## 1.0 (2026-12-07): initial release
- The Assaultron Frame: the robot's own body as underarmor, with four modules (Default, Tesla Coils, Radiation Coils, Infiltration Systems).
- Seven armor pieces over it (chest, back, waist, arms, legs), 81 models from every robot workbench kit, paint on every piece, and 52 armor linings.
- The robot's own resistances, effects, recipes and descriptions; +5% melee damage on the Actuated, Voltaic and Hydraulic arms.
- Crafted in a "MISC - ASSAULTRON ARMOR" tab at the Chemistry Station. No scripts.
