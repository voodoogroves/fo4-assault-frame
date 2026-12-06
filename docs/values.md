# Values: starting numbers for every piece model

The **starting values are the robot workbench's own** (owner, 2026-12-06: "to start we should use the base values; I'm sure we'll tweak some, as they won't translate to the player in all cases"). This is a spec to edit, like `tiers.md` was: change any cell; **blank means undecided**. Generated once from the game and `docs/tiers.md`; it is not regenerated, so edits are safe.

**How to read it.** DR / ER are the **damage and energy resistance each piece adds** (the robot's per-piece numbers; the frame under them already has 10 / 10 / 60 radiation / 25 poison). A full outfit adds its seven pieces. *Robot effect* is the game's own wording for that part; *Ours* is for you to fill: what the player version does. *Earliest level* = the highest perk level the recipe asks for, never below 15 (the Automatron questline starts at about level 15). *Robot unlock* is the quest unlock the robot workbench also needs (`Construction` = the Hydraulic / Actuated / Voltaic frames, `Wasteland` = the plate kits; our pieces will be gated by the robot workbench being craftable instead, as the frame is).

**Perk levels** (from `tiers.md`): Armorer 1 / 2 / 3 / 4 = level 1 / 13 / 25 / 39; Science 1 to 4 = 1 / 17 / 28 / 41; Blacksmith 1 to 3 = 1 / 16 / 29; Robotics Expert 1 to 3 = 1 / 19 / 44 (each also has a SPECIAL requirement).

## Per kit: what a set adds

| Model (kit) | DR per piece | ER per piece | Full set DR | Full set ER | Pieces offered | Perks the recipes ask for | Earliest level (whole set) |
|---|---|---|---|---|---|---|---|
| Factory (plates) | 4 | 2 | 24 | 12 | 6 | none | 15 |
| Actuated (c01) | 16 | 16 | 96 | 96 | 6 | none | 15 |
| Voltaic (c09) | 20 | 20 | 120 | 120 | 6 | Armorer 2 | 15 |
| Hydraulic (c10) | 25 | 25 | 175 | 175 | 7 | Armorer 3 | 25 |
| Primal (w01) | 5 | 0 | 35 | 0 | 7 | none | 15 |
| Grim (w02) | 6 | 0 | 24 | 0 | 4 | none | 15 |
| Cruel Spiked (w03) | 7 | 0 | 28 | 0 | 4 | none | 15 |
| Wicked Noxious; Wicked Spiked (w04) | 8 | 0 | 32 | 0 | 4 | Armorer 1 | 15 |
| Sinister (w05) | 9 | 0 | 54 | 0 | 6 | Armorer 1 | 15 |
| Savage (w06) | 10 | 0 | 50 | 0 | 5 | Armorer 2 | 15 |
| Brutal; Brutal Spiked (w07) | 11 | 0 | 33 | 0 | 3 | Armorer 3 | 25 |
| Barbaric Serrated; Barbaric Spiked; Barbaric Toxic (w08) | 12 | 0 | 48 | 0 | 4 | Armorer 3 | 25 |
| Merciless Serrated; Merciless Toxic (w09) | 13 | 0 | 78 | 0 | 6 | Armorer 3 | 25 |
| Fury (fury) | 13 | 0 | 38 | 0 | 3 | Armorer 3 | 25 |
| Warmonger Serrated; Warmonger Toxic (w10) | 14 | 0 | 84 | 0 | 6 | Armorer 4 | 39 |
| Factory Storage (sf) | 4 | 2 | 12 | 6 | 3 | Armorer 1 | 15 |
| Primal Storage; Warmonger Serrated Storage; Warmonger Storage (sw) | 14 | 0 | 33 | 0 | 3 | Armorer 4 | 39 |

## Every model

| Piece | Model | DR | ER | RR | Weight | Value | Robot effect (the game's words) | Ours | Materials (robot recipe) | Perks | Robot unlock | Earliest level | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chest | Factory | 4 | 2 | | | | Improves Damage and Energy Resistance. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber | none | none | 15 |  |
| Chest | Actuated | 16 | 16 | | | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 2 steel, 2 rubber, 2 ceramic, 1 adhesive | none | Construction | 15 |  |
| Chest | Voltaic | 20 | 20 | | | | Improves Damage and Energy Resistance. Increases Energy damage and carrying capacity. | | 4 steel, 4 rubber, 4 ceramic, 2 adhesive | Armorer 2 | Construction | 15 |  |
| Chest | Hydraulic | 25 | 25 | | | | Chance for increased stagger on melee targets. Improves Damage and Energy Resistance. Increases carrying capacity. | | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 |  |
| Chest | Primal | 5 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 6 steel, 2 screws, 4 copper | none | Wasteland | 15 |  |
| Chest | Cruel Spiked | 7 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 3 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Chest | Wicked Spiked | 8 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Chest | Sinister | 9 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Chest | Barbaric Toxic | 12 | 0 | | | | Melee targets are irradiated. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper, 2 adhesive | Armorer 3 | Wasteland | 25 |  |
| Chest | Merciless Serrated | 13 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 |  |
| Chest | Warmonger Serrated | 14 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive | Armorer 4 | Wasteland | 39 |  |
| Chest | Factory Storage | 4 | 2 | | | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber, 3 cloth | Armorer 1 | none | 15 | assumed: the factory plate's |
| Chest | Warmonger Serrated Storage | 14 | 0 | | | | Improves Damage Resistance. Increases carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive, 3 cloth | Armorer 4 | Wasteland | 39 | assumed: the Warmonger plate's |
| Left Arm | Factory | 4 | 2 | | | | Improves Damage and Energy Resistance. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber | none | none | 15 |  |
| Left Arm | Actuated | 16 | 16 | | | | Improves Damage and Energy Resistance. Increases melee damage. | | 2 steel, 2 rubber, 2 ceramic, 1 adhesive | none | Construction | 15 |  |
| Left Arm | Voltaic | 20 | 20 | | | | Improves Damage and Energy Resistance. Increases Energy and melee damage. | | 4 steel, 4 rubber, 4 ceramic, 2 adhesive | Armorer 2 | Construction | 15 |  |
| Left Arm | Hydraulic | 25 | 25 | | | | Improves Damage and Energy Resistance. Increases melee damage. | | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 |  |
| Left Arm | Primal | 5 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Left Arm | Grim | 6 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 3 copper | none | Wasteland | 15 |  |
| Left Arm | Cruel Spiked | 7 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 3 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Left Arm | Wicked Noxious | 8 | 0 | | | | Melee targets are poisoned. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Left Arm | Sinister | 9 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Left Arm | Savage | 10 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 5 steel, 2 screws, 2 copper | Armorer 2 | Wasteland | 15 |  |
| Left Arm | Brutal | 11 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 3 steel, 1 screws, 2 copper, 1 adhesive | Armorer 3 | Wasteland | 25 |  |
| Left Arm | Barbaric Spiked | 12 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper, 2 adhesive | Armorer 3 | Wasteland | 25 |  |
| Left Arm | Merciless Toxic | 13 | 0 | | | | Melee targets are irradiated. Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 |  |
| Left Arm | Fury | 13 | 0 | | | | Melee targets are irradiated. Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 | Merciless arm; the Grim shoulder cap is ours |
| Left Arm | Warmonger Serrated | 14 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive | Armorer 4 | Wasteland | 39 |  |
| Right Arm | Factory | 4 | 2 | | | | Improves Damage and Energy Resistance. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber | none | none | 15 |  |
| Right Arm | Actuated | 16 | 16 | | | | Improves Damage and Energy Resistance. Increases melee damage. | | 2 steel, 2 rubber, 2 ceramic, 1 adhesive | none | Construction | 15 |  |
| Right Arm | Voltaic | 20 | 20 | | | | Improves Damage and Energy Resistance. Increases Energy and melee damage. | | 4 steel, 4 rubber, 4 ceramic, 2 adhesive | Armorer 2 | Construction | 15 |  |
| Right Arm | Hydraulic | 25 | 25 | | | | Improves Damage and Energy Resistance. Increases melee damage. | | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 |  |
| Right Arm | Primal | 5 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Right Arm | Grim | 6 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 3 copper | none | Wasteland | 15 |  |
| Right Arm | Cruel Spiked | 7 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 3 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Right Arm | Wicked Noxious | 8 | 0 | | | | Melee targets are poisoned. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Right Arm | Sinister | 9 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Right Arm | Savage | 10 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 5 steel, 2 screws, 2 copper | Armorer 2 | Wasteland | 15 |  |
| Right Arm | Brutal | 11 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 3 steel, 1 screws, 2 copper, 1 adhesive | Armorer 3 | Wasteland | 25 |  |
| Right Arm | Barbaric Spiked | 12 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper, 2 adhesive | Armorer 3 | Wasteland | 25 |  |
| Right Arm | Merciless Toxic | 13 | 0 | | | | Melee targets are irradiated. Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 |  |
| Right Arm | Fury | 13 | 0 | | | | Melee targets are irradiated. Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 | Merciless arm; the Grim shoulder cap is ours |
| Right Arm | Warmonger Serrated | 14 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive | Armorer 4 | Wasteland | 39 |  |
| Left Leg | Factory | 4 | 2 | | | | Improves Damage and Energy Resistance. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber | none | none | 15 |  |
| Left Leg | Actuated | 16 | 16 | | | | Improves Damage and Energy Resistance. Increases carrying capacity and movement speed. | | 2 steel, 2 rubber, 2 ceramic, 1 adhesive | none | Construction | 15 |  |
| Left Leg | Voltaic | 20 | 20 | | | | Improves Damage and Energy Resistance. Increases Energy damage and carrying capacity. | | 4 steel, 4 rubber, 4 ceramic, 2 adhesive | Armorer 2 | Construction | 15 |  |
| Left Leg | Hydraulic | 25 | 25 | | | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 |  |
| Left Leg | Primal | 5 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Left Leg | Grim | 6 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 3 copper | none | Wasteland | 15 |  |
| Left Leg | Sinister | 9 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Left Leg | Savage | 10 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 5 steel, 2 screws, 2 copper | Armorer 2 | Wasteland | 15 |  |
| Left Leg | Merciless Serrated | 13 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 |  |
| Left Leg | Warmonger Serrated | 14 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive | Armorer 4 | Wasteland | 39 |  |
| Right Leg | Factory | 4 | 2 | | | | Improves Damage and Energy Resistance. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber | none | none | 15 |  |
| Right Leg | Actuated | 16 | 16 | | | | Improves Damage and Energy Resistance. Increases carrying capacity and movement speed. | | 2 steel, 2 rubber, 2 ceramic, 1 adhesive | none | Construction | 15 |  |
| Right Leg | Voltaic | 20 | 20 | | | | Improves Damage and Energy Resistance. Increases Energy damage and carrying capacity. | | 4 steel, 4 rubber, 4 ceramic, 2 adhesive | Armorer 2 | Construction | 15 |  |
| Right Leg | Hydraulic | 25 | 25 | | | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 |  |
| Right Leg | Primal | 5 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Right Leg | Grim | 6 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 3 copper | none | Wasteland | 15 |  |
| Right Leg | Sinister | 9 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Right Leg | Savage | 10 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 5 steel, 2 screws, 2 copper | Armorer 2 | Wasteland | 15 |  |
| Right Leg | Merciless Serrated | 13 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 |  |
| Right Leg | Warmonger Serrated | 14 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive | Armorer 4 | Wasteland | 39 |  |
| Back | Factory | 4 | 2 | | | | Improves Damage and Energy Resistance. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber | none | none | 15 |  |
| Back | Actuated | 16 | 16 | | | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 2 steel, 2 rubber, 2 ceramic, 1 adhesive | none | Construction | 15 |  |
| Back | Voltaic | 20 | 20 | | | | Improves Damage and Energy Resistance. Increases Energy damage and carrying capacity. | | 4 steel, 4 rubber, 4 ceramic, 2 adhesive | Armorer 2 | Construction | 15 |  |
| Back | Hydraulic | 25 | 25 | | | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 |  |
| Back | Primal | 5 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 6 steel, 2 screws, 4 copper | none | Wasteland | 15 |  |
| Back | Cruel Spiked | 7 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 3 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Back | Wicked Noxious | 8 | 0 | | | | Melee targets are poisoned. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Back | Sinister | 9 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Back | Savage | 10 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 5 steel, 2 screws, 2 copper | Armorer 2 | Wasteland | 15 |  |
| Back | Brutal Spiked | 11 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 3 steel, 1 screws, 2 copper, 1 adhesive | Armorer 3 | Wasteland | 25 |  |
| Back | Barbaric Serrated | 12 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper, 2 adhesive | Armorer 3 | Wasteland | 25 |  |
| Back | Merciless Toxic | 13 | 0 | | | | Melee targets are irradiated. Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 |  |
| Back | Fury | 12 | 0 | | | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper, 2 adhesive | Armorer 3 | Wasteland | 25 | the Barbaric rear |
| Back | Warmonger Toxic | 14 | 0 | | | | Melee targets are irradiated. Improves Damage Resistance. Reduces carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive | Armorer 4 | Wasteland | 39 |  |
| Back | Factory Storage | 4 | 2 | | | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber, 3 cloth | Armorer 1 | none | 15 | assumed: the factory plate's |
| Back | Warmonger Storage | 14 | 0 | | | | Improves Damage Resistance. Increases carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive, 3 cloth | Armorer 4 | Wasteland | 39 | assumed: the Warmonger plate's |
| Waist | Hydraulic | 25 | 25 | | | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 |  |
| Waist | Primal | 5 | 0 | | | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Waist | Factory Storage | 4 | 2 | | | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber, 3 cloth | Armorer 1 | none | 15 | assumed: the factory plate's |
| Waist | Primal Storage | 5 | 0 | | | | Improves Damage Resistance. Increases carrying capacity. | | 2 steel, 1 screws, 2 copper, 3 cloth | none | Wasteland | 15 | assumed: Primal's |

## To settle (for the owner; nothing here is decided)

1. **Scale.** The robot's numbers are small next to the 0.8 player totals, which came out near 1.25 times the robot's per-piece sums: a full Hydraulic outfit is 175 here (185 with the frame's 10), against 200 in 0.8; a full Warmonger is 84 (94 with the frame), against 170. Wasteland kits are the low end by design in the robot's own list; do you want a flat multiplier (about 1.25 to 2), a per-tier one, or the raw numbers?
2. **Energy resistance on the Wasteland plates.** The robot gives them **0**. A player in Warmonger takes full energy damage. Options: leave it (a deliberate weakness), mirror DR, or a fraction of DR.
3. **Carry weight.** The robot's Wasteland plates say "Reduces carrying capacity" and its frames and storage parts say "Increases". 0.8's rule was "never a carry penalty" (weight as frame weight instead). Keep that: a bonus on the frames and storage, nothing on the plates?
4. **The riders** (bleed, poison, irradiate, stagger, energy damage, more melee damage): per piece as the robot has them, or on the right arm only? 0.8 found several hit perks on one item apply only one rider per hit; across several worn pieces it is untested. Radiation riders were too brief to confirm in 0.8.
5. **Weight and value** are blank: the robot parts have neither.
6. **Gates.** The *Perks* and *Earliest level* columns are the robot recipes'; our pieces would be gated by the robot workbench being craftable (as the frame is) plus these perks. 0.8 asked for Armorer plus one of Science, Blacksmith or Robotics Expert; the robot asks for Armorer alone on most parts. Which?
7. **Assumed rows.** The storage parts' DR / ER are the plate's (the game does not list them separately here); check one in game before relying on it. **Fury** is a mix and has no robot number: it takes the Merciless arm's and the Barbaric rear's.
8. **Materials.** The robot's costs are for a robot (one or two steel per part) and tiny next to our one-steel placeholders; use them as they are, or scale?
