# assaultron-armor: release notes

Newest first. One short section per version, a few lines each; add the next version above the last. This is the source for the Nexus changelog and the Bethesda.net release-notes field. What the mod is, install steps and known issues are in [`mod-description.md`](mod-description.md); the per-channel upload records are in [`releases/`](releases/).

## 1.3
- Added the Novatron set (needs Nuka-World): six Novatron pieces and a Novatron Torso on the frame. Each gives 14 damage and 8 energy resistance; the full set gives +25% damage (you need the full set worn for the bonus). Recipes need Armorer 4 and Robotics Expert 3. Note you can use non-Novatron paints on the body if you want a later-game stealth/black version to run around in.
- The frame's Waist slot is now the Torso slot (Standard Torso is the default and replaces No Waist; nothing else changes for your waist options).
- Added the Novatron Paint (cosmetic): gold frame, white plates, and the Hydraulic Hand and the Primal and Sinister guards tinted to match.
- **Now needs all the DLCs** (Nuka-World is a fourth master). Tested loading a save on older versions and it worked on my dev environment; but can't promise this will work on PlayStation.

## 1.2
- The waist is now a frame option at the armor workbench (No Waist, Hydraulic, Primal, Factory Storage, Primal Storage), not a separate piece. A waist can be taken off again (there was a bug where the waist got stuck and couldn't unequip or change model; this change should help with that).
- Every waist works with every hand option and every paint color; numbers and recipes are the same as the old Waist piece.
- Removed the Waist piece from the Chemistry Station; a Waist piece in a 1.0 save disappears on load. Install a waist on the frame instead.

## 1.1
- Added a Hand Armor slot on the frame: Factory Hand (default), Primal Hand, Sinister Hand, Hydraulic Hand. They should take all basic paint colors. Hand armor values are now tied to this slot.
- Since the robot hand models and armor are all geared around non-human-like hands, I'm just using metal armor forearm for Primal, heavy metal fore arm (with the spike) for Sinister and the Mechanist gloves for Hydraulic.
- The Hydraulic shows on the left hand, but not the wrist / fore-arm to leave room for the PipBoy. All of them show on the right arm. 
- Known: the Primal and Sinister guards only show on the right forearm; Hydraulic has no bracer on the left arm. Gotta leave room for that PipBoy!

## 1.0 (2026-12-07): initial release
- The Assaultron Frame: the robot body as underarmor, with four modules (Default, Tesla Coils, Radiation Coils, Infiltration Systems) that function like the Robot's "misc torso mod" but scoped for a player.
- Seven armor pieces (chest, back, waist, arms, legs), 81 models from the robot workbench kit, paints, and armor linings.
- Resistances, effects, recipes and descriptions based on what is on the robot pieces; +5% melee damage on the Actuated, Voltaic and Hydraulic arms, on-hit damage riders on many of the wasteland pieces (like Sinister, etc.)
- Crafted in a "MISC - ASSAULTRON ARMOR" tab at the Chemistry Station. No scripts.
