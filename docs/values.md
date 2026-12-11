# Values: starting numbers for every piece model

The **starting values are the robot workbench's own** (owner, 2026-12-06: "to start we should use the base values; I'm sure we'll tweak some, as they won't translate to the player in all cases"). This is a spec to edit, like the old `tiers.md` (now `archive/tiers.md`) was: change any cell; **blank means undecided**. Generated once from the game and `docs/tiers.md`; it is not regenerated, so edits are safe.

**The build reads this table (2026-12-06).** In **Every model**, the columns DR, ER, RR, Weight and Value (blank = nothing added), Materials, Perks and Robot unlock become the model mod's numbers and its recipe: change a cell, rebuild, and `build/check_values.py` fails the build if the plugin does not carry what the table says. Perks are written `Armorer 3` (several joined with `+`); materials `4 steel, 2 ceramic` (steel, rubber, ceramic, adhesive, screws, copper, aluminum, cloth); Robot unlock is `Construction`, `Wasteland` or `none` (the robot workbench's own unlock). A piece itself adds nothing and costs its Factory model's materials (the waist, which has no Factory model, one steel). **Weights are a proposal** (the robot parts have none): the 0.8 whole-set weights spread over a set's pieces, by kit.

**How to read it.** DR / ER are the **damage and energy resistance each piece adds** (the robot's per-piece numbers; the frame under them already has 10 / 10 / 500 radiation (a damaged Hazmat Suit's) / 25 poison). A full outfit adds its seven pieces. *Robot effect* is the game's own wording for that part; *Ours* is for you to fill: what the player version does. *Earliest level* = the highest perk level the recipe asks for, never below 15 (the Automatron questline starts at about level 15). *Robot unlock* is the quest unlock the robot workbench also needs (`Construction` = the Hydraulic / Actuated / Voltaic frames, `Wasteland` = the plate kits; our pieces will be gated by the robot workbench being craftable instead, as the frame is).

**Perk levels** (from the 0.8 spec, `archive/tiers.md`): Armorer 1 / 2 / 3 / 4 = level 1 / 13 / 25 / 39; Science 1 to 4 = 1 / 17 / 28 / 41; Blacksmith 1 to 3 = 1 / 16 / 29; Robotics Expert 1 to 3 = 1 / 19 / 44 (each also has a SPECIAL requirement).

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
| Fury (fury) | 12 | 0 | 12 | 0 | 1 (back only, hidden) | Armorer 3 | 25 |
| Warmonger Serrated; Warmonger Toxic (w10) | 14 | 0 | 84 | 0 | 6 | Armorer 4 | 39 |
| Factory Storage (sf) | 4 | 2 | 12 | 6 | 3 | Armorer 1 | 15 |
| Primal Storage; Warmonger Serrated Storage; Warmonger Storage (sw) | 14 | 0 | 33 | 0 | 3 | Armorer 4 | 39 |

## Every model

| Piece | Model | DR | ER | RR | Weight | Value | Robot effect (the game's words) | Ours | Materials (robot recipe) | Perks | Robot unlock | Earliest level | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chest | Factory | 4 | 2 | | 2.5 | | Improves Damage and Energy Resistance. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber | none | none | 15 |  |
| Chest | Novatron | 14 | 8 | | 2.5 | | Improves Damage and Energy Resistance. | | 6 steel, 3 rubber, 2 ceramic, 2 adhesive, 1 screws, 1 circuitry | Armorer 4 + Robotics Expert 3 | Nuka-World | 44 | 1.3 round 7: DR 14 / ER 8, priced from the vanilla Nukatron torso recipe (co_DLC04Bot_Torso_Nukatron), Armorer 4 + Robotics Expert 3. Gated on co_DLC04Bot_Torso_Nukatron_Global |
| Chest | Actuated | 16 | 16 | | 3 | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 2 steel, 2 rubber, 2 ceramic, 1 adhesive | none | Construction | 15 |  |
| Chest | Voltaic | 20 | 20 | | 4.5 | | Improves Damage and Energy Resistance. Increases Energy damage and carrying capacity. | | 4 steel, 4 rubber, 4 ceramic, 2 adhesive | Armorer 2 | Construction | 15 |  |
| Chest | Hydraulic | 25 | 25 | | 6 | | Chance for increased stagger on melee targets. Improves Damage and Energy Resistance. Increases carrying capacity. | | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 |  |
| Chest | Primal | 5 | 0 | | 3.5 | | Improves Damage Resistance. Reduces carrying capacity. | | 6 steel, 2 screws, 4 copper | none | Wasteland | 15 |  |
| Chest | Cruel Spiked | 7 | 0 | | 4 | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 3 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Chest | Wicked Spiked | 8 | 0 | | 4.5 | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Chest | Sinister | 9 | 0 | | 4.5 | | Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Chest | Barbaric Toxic | 12 | 0 | | 5.5 | | Melee targets are irradiated. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper, 2 adhesive | Armorer 3 | Wasteland | 25 |  |
| Chest | Merciless Serrated | 13 | 0 | | 5.5 | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 |  |
| Chest | Warmonger Serrated | 14 | 0 | | 7.5 | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive | Armorer 4 | Wasteland | 39 |  |
| Chest | Factory Storage | 4 | 2 | | 3.5 | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber, 3 cloth | Armorer 1 | none | 15 | verified against the part's own enchantment |
| Chest | Warmonger Serrated Storage | 14 | 0 | | 8 | | Improves Damage Resistance. Increases carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive, 3 cloth | Armorer 4 | Wasteland | 39 | verified against the part's own enchantment |
| Left Arm | Factory | 4 | 2 |  | 2.5 |  | Improves Damage and Energy Resistance. |  | 4 steel, 2 ceramic, 2 adhesive, 3 rubber | none | none | 15 | the frame's Hand Armor slot (1.1) adds the hands' own numbers |
| Left Arm | Novatron | 14 | 8 |  | 2.5 |  | Improves Damage and Energy Resistance. |  | 6 steel, 3 rubber, 2 ceramic, 2 adhesive, 1 screws, 1 circuitry | Armorer 4 + Robotics Expert 3 | Nuka-World | 44 | 1.3 round 7: DR 14 / ER 8, priced from the vanilla Nukatron torso recipe (co_DLC04Bot_Torso_Nukatron), Armorer 4 + Robotics Expert 3. Gated on co_DLC04Bot_Torso_Nukatron_Global |
| Left Arm | Actuated | 16 | 16 |  | 3 |  | Improves Damage and Energy Resistance. Increases melee damage. |  | 2 steel, 2 rubber, 2 ceramic, 1 adhesive | none | Construction | 15 | the frame's Hand Armor slot (1.1) adds the hands' own numbers |
| Left Arm | Voltaic | 20 | 20 |  | 4.5 |  | Improves Damage and Energy Resistance. Increases Energy and melee damage. |  | 4 steel, 4 rubber, 4 ceramic, 2 adhesive | Armorer 2 | Construction | 15 | the frame's Hand Armor slot (1.1) adds the hands' own numbers |
| Left Arm | Hydraulic | 25 | 25 |  | 6 |  | Improves Damage and Energy Resistance. Increases melee damage. |  | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 | the hand armor (25 / 25) is now the frame's Hand Armor slot (1.1) |
| Left Arm | Primal | 5 |  |  | 3.5 |  | Improves Damage Resistance. Reduces carrying capacity. |  | 2 steel, 1 screws, 2 copper | none | Wasteland | 15 | the hand armor (5) is now the frame's Hand Armor slot (1.1) |
| Left Arm | Grim | 6 |  |  | 4 |  | Improves Damage Resistance. Reduces carrying capacity. |  | 2 steel, 1 screws, 3 copper | none | Wasteland | 15 | the hand armor (5) is now the frame's Hand Armor slot (1.1) |
| Left Arm | Cruel Spiked | 7 |  |  | 4 |  | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. |  | 3 steel, 1 screws, 2 copper | none | Wasteland | 15 | the hand armor (5) is now the frame's Hand Armor slot (1.1) |
| Left Arm | Wicked Noxious | 8 |  |  | 4.5 |  | Melee targets are poisoned. Improves Damage Resistance. Reduces carrying capacity. |  | 2 steel, 1 screws, 2 rubber, 2 copper | Armorer 1 | Wasteland | 15 | the hand armor (5) is now the frame's Hand Armor slot (1.1) |
| Left Arm | Sinister | 9 |  |  | 4.5 |  | Improves Damage Resistance. Reduces carrying capacity. |  | 4 steel, 2 screws, 2 copper | Armorer 1 | Wasteland | 15 | the hand armor (14) is now the frame's Hand Armor slot (1.1) |
| Left Arm | Savage | 10 |  |  | 5 |  | Improves Damage Resistance. Reduces carrying capacity. |  | 5 steel, 2 screws, 2 copper | Armorer 2 | Wasteland | 15 | the hand armor (14) is now the frame's Hand Armor slot (1.1) |
| Left Arm | Brutal | 11 |  |  | 5 |  | Improves Damage Resistance. Reduces carrying capacity. |  | 3 steel, 1 screws, 2 copper, 1 adhesive | Armorer 3 | Wasteland | 25 | the hand armor (14) is now the frame's Hand Armor slot (1.1) |
| Left Arm | Barbaric Spiked | 12 |  |  | 5.5 |  | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. |  | 2 steel, 1 screws, 2 rubber, 2 copper, 2 adhesive | Armorer 3 | Wasteland | 25 | the hand armor (14) is now the frame's Hand Armor slot (1.1) |
| Left Arm | Merciless Toxic | 13 |  |  | 5.5 |  | Melee targets are irradiated. Improves Damage Resistance. Reduces carrying capacity. |  | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 | the hand armor (14) is now the frame's Hand Armor slot (1.1) |
| Left Arm | Warmonger Serrated | 14 |  |  | 7.5 |  | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. |  | 2 screws, 2 copper, 5 aluminum, 4 adhesive | Armorer 4 | Wasteland | 39 | the hand armor (14) is now the frame's Hand Armor slot (1.1) |
| Right Arm | Factory | 4 | 2 |  | 2.5 |  | Improves Damage and Energy Resistance. |  | 4 steel, 2 ceramic, 2 adhesive, 3 rubber | none | none | 15 | the frame's Hand Armor slot (1.1) adds the hands' own numbers |
| Right Arm | Novatron | 14 | 8 |  | 2.5 |  | Improves Damage and Energy Resistance. |  | 6 steel, 3 rubber, 2 ceramic, 2 adhesive, 1 screws, 1 circuitry | Armorer 4 + Robotics Expert 3 | Nuka-World | 44 | 1.3 round 7: DR 14 / ER 8, priced from the vanilla Nukatron torso recipe (co_DLC04Bot_Torso_Nukatron), Armorer 4 + Robotics Expert 3. Gated on co_DLC04Bot_Torso_Nukatron_Global |
| Right Arm | Actuated | 16 | 16 |  | 3 |  | Improves Damage and Energy Resistance. Increases melee damage. |  | 2 steel, 2 rubber, 2 ceramic, 1 adhesive | none | Construction | 15 | the frame's Hand Armor slot (1.1) adds the hands' own numbers |
| Right Arm | Voltaic | 20 | 20 |  | 4.5 |  | Improves Damage and Energy Resistance. Increases Energy and melee damage. |  | 4 steel, 4 rubber, 4 ceramic, 2 adhesive | Armorer 2 | Construction | 15 | the frame's Hand Armor slot (1.1) adds the hands' own numbers |
| Right Arm | Hydraulic | 25 | 25 |  | 6 |  | Improves Damage and Energy Resistance. Increases melee damage. |  | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 | the hand armor (25 / 25) is now the frame's Hand Armor slot (1.1) |
| Right Arm | Primal | 5 |  |  | 3.5 |  | Improves Damage Resistance. Reduces carrying capacity. |  | 2 steel, 1 screws, 2 copper | none | Wasteland | 15 | the hand armor (5) is now the frame's Hand Armor slot (1.1) |
| Right Arm | Grim | 6 |  |  | 4 |  | Improves Damage Resistance. Reduces carrying capacity. |  | 2 steel, 1 screws, 3 copper | none | Wasteland | 15 | the hand armor (5) is now the frame's Hand Armor slot (1.1) |
| Right Arm | Cruel Spiked | 7 |  |  | 4 |  | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. |  | 3 steel, 1 screws, 2 copper | none | Wasteland | 15 | the hand armor (5) is now the frame's Hand Armor slot (1.1) |
| Right Arm | Wicked Noxious | 8 |  |  | 4.5 |  | Melee targets are poisoned. Improves Damage Resistance. Reduces carrying capacity. |  | 2 steel, 1 screws, 2 rubber, 2 copper | Armorer 1 | Wasteland | 15 | the hand armor (5) is now the frame's Hand Armor slot (1.1) |
| Right Arm | Sinister | 9 |  |  | 4.5 |  | Improves Damage Resistance. Reduces carrying capacity. |  | 4 steel, 2 screws, 2 copper | Armorer 1 | Wasteland | 15 | the hand armor (14) is now the frame's Hand Armor slot (1.1) |
| Right Arm | Savage | 10 |  |  | 5 |  | Improves Damage Resistance. Reduces carrying capacity. |  | 5 steel, 2 screws, 2 copper | Armorer 2 | Wasteland | 15 | the hand armor (14) is now the frame's Hand Armor slot (1.1) |
| Right Arm | Brutal | 11 |  |  | 5 |  | Improves Damage Resistance. Reduces carrying capacity. |  | 3 steel, 1 screws, 2 copper, 1 adhesive | Armorer 3 | Wasteland | 25 | the hand armor (14) is now the frame's Hand Armor slot (1.1) |
| Right Arm | Barbaric Spiked | 12 |  |  | 5.5 |  | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. |  | 2 steel, 1 screws, 2 rubber, 2 copper, 2 adhesive | Armorer 3 | Wasteland | 25 | the hand armor (14) is now the frame's Hand Armor slot (1.1) |
| Right Arm | Merciless Toxic | 13 |  |  | 5.5 |  | Melee targets are irradiated. Improves Damage Resistance. Reduces carrying capacity. |  | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 | the hand armor (14) is now the frame's Hand Armor slot (1.1) |
| Right Arm | Warmonger Serrated | 14 |  |  | 7.5 |  | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. |  | 2 screws, 2 copper, 5 aluminum, 4 adhesive | Armorer 4 | Wasteland | 39 | the hand armor (14) is now the frame's Hand Armor slot (1.1) |
| Left Leg | Factory | 4 | 2 | | 2.5 | | Improves Damage and Energy Resistance. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber | none | none | 15 |  |
| Left Leg | Novatron | 14 | 8 | | 2.5 | | Improves Damage and Energy Resistance. | | 6 steel, 3 rubber, 2 ceramic, 2 adhesive, 1 screws, 1 circuitry | Armorer 4 + Robotics Expert 3 | Nuka-World | 44 | 1.3 round 7: DR 14 / ER 8, priced from the vanilla Nukatron torso recipe (co_DLC04Bot_Torso_Nukatron), Armorer 4 + Robotics Expert 3. Gated on co_DLC04Bot_Torso_Nukatron_Global |
| Left Leg | Actuated | 16 | 16 | | 3 | | Improves Damage and Energy Resistance. Increases carrying capacity and movement speed. | | 2 steel, 2 rubber, 2 ceramic, 1 adhesive | none | Construction | 15 |  |
| Left Leg | Voltaic | 20 | 20 | | 4.5 | | Improves Damage and Energy Resistance. Increases Energy damage and carrying capacity. | | 4 steel, 4 rubber, 4 ceramic, 2 adhesive | Armorer 2 | Construction | 15 |  |
| Left Leg | Hydraulic | 25 | 25 | | 6 | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 |  |
| Left Leg | Primal | 5 | 0 | | 3.5 | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Left Leg | Grim | 6 | 0 | | 4 | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 3 copper | none | Wasteland | 15 |  |
| Left Leg | Sinister | 9 | 0 | | 4.5 | | Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Left Leg | Savage | 10 | 0 | | 5 | | Improves Damage Resistance. Reduces carrying capacity. | | 5 steel, 2 screws, 2 copper | Armorer 2 | Wasteland | 15 |  |
| Left Leg | Merciless Serrated | 13 | 0 | | 5.5 | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 |  |
| Left Leg | Warmonger Serrated | 14 | 0 | | 7.5 | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive | Armorer 4 | Wasteland | 39 |  |
| Right Leg | Factory | 4 | 2 | | 2.5 | | Improves Damage and Energy Resistance. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber | none | none | 15 |  |
| Right Leg | Novatron | 14 | 8 | | 2.5 | | Improves Damage and Energy Resistance. | | 6 steel, 3 rubber, 2 ceramic, 2 adhesive, 1 screws, 1 circuitry | Armorer 4 + Robotics Expert 3 | Nuka-World | 44 | 1.3 round 7: DR 14 / ER 8, priced from the vanilla Nukatron torso recipe (co_DLC04Bot_Torso_Nukatron), Armorer 4 + Robotics Expert 3. Gated on co_DLC04Bot_Torso_Nukatron_Global |
| Right Leg | Actuated | 16 | 16 | | 3 | | Improves Damage and Energy Resistance. Increases carrying capacity and movement speed. | | 2 steel, 2 rubber, 2 ceramic, 1 adhesive | none | Construction | 15 |  |
| Right Leg | Voltaic | 20 | 20 | | 4.5 | | Improves Damage and Energy Resistance. Increases Energy damage and carrying capacity. | | 4 steel, 4 rubber, 4 ceramic, 2 adhesive | Armorer 2 | Construction | 15 |  |
| Right Leg | Hydraulic | 25 | 25 | | 6 | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 |  |
| Right Leg | Primal | 5 | 0 | | 3.5 | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Right Leg | Grim | 6 | 0 | | 4 | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 3 copper | none | Wasteland | 15 |  |
| Right Leg | Sinister | 9 | 0 | | 4.5 | | Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Right Leg | Savage | 10 | 0 | | 5 | | Improves Damage Resistance. Reduces carrying capacity. | | 5 steel, 2 screws, 2 copper | Armorer 2 | Wasteland | 15 |  |
| Right Leg | Merciless Serrated | 13 | 0 | | 5.5 | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 |  |
| Right Leg | Warmonger Serrated | 14 | 0 | | 7.5 | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive | Armorer 4 | Wasteland | 39 |  |
| Back | Factory | 4 | 2 | | 2.5 | | Improves Damage and Energy Resistance. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber | none | none | 15 |  |
| Back | Novatron | 14 | 8 | | 2.5 | | Improves Damage and Energy Resistance. | | 6 steel, 3 rubber, 2 ceramic, 2 adhesive, 1 screws, 1 circuitry | Armorer 4 + Robotics Expert 3 | Nuka-World | 44 | 1.3 round 7: DR 14 / ER 8, priced from the vanilla Nukatron torso recipe (co_DLC04Bot_Torso_Nukatron), Armorer 4 + Robotics Expert 3. Gated on co_DLC04Bot_Torso_Nukatron_Global |
| Back | Actuated | 16 | 16 | | 3 | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 2 steel, 2 rubber, 2 ceramic, 1 adhesive | none | Construction | 15 |  |
| Back | Voltaic | 20 | 20 | | 4.5 | | Improves Damage and Energy Resistance. Increases Energy damage and carrying capacity. | | 4 steel, 4 rubber, 4 ceramic, 2 adhesive | Armorer 2 | Construction | 15 |  |
| Back | Hydraulic | 25 | 25 | | 6 | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 |  |
| Back | Primal | 5 | 0 | | 3.5 | | Improves Damage Resistance. Reduces carrying capacity. | | 6 steel, 2 screws, 4 copper | none | Wasteland | 15 |  |
| Back | Cruel Spiked | 7 | 0 | | 4 | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 3 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Back | Wicked Noxious | 8 | 0 | | 4.5 | | Melee targets are poisoned. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Back | Sinister | 9 | 0 | | 4.5 | | Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper | Armorer 1 | Wasteland | 15 |  |
| Back | Savage | 10 | 0 | | 5 | | Improves Damage Resistance. Reduces carrying capacity. | | 5 steel, 2 screws, 2 copper | Armorer 2 | Wasteland | 15 |  |
| Back | Brutal Spiked | 11 | 0 | | 5 | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 3 steel, 1 screws, 2 copper, 1 adhesive | Armorer 3 | Wasteland | 25 |  |
| Back | Barbaric Serrated | 12 | 0 | | 5.5 | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper, 2 adhesive | Armorer 3 | Wasteland | 25 |  |
| Back | Merciless Toxic | 13 | 0 | | 5.5 | | Melee targets are irradiated. Improves Damage Resistance. Reduces carrying capacity. | | 4 steel, 2 screws, 2 copper, 3 adhesive | Armorer 3 | Wasteland | 25 |  |
| Back | Fury | 12 | 0 | | 6.5 | | Melee targets bleed. Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 rubber, 2 copper, 2 adhesive | Armorer 3 | Wasteland | 25 | the Barbaric rear |
| Back | Warmonger Toxic | 14 | 0 | | 7.5 | | Melee targets are irradiated. Improves Damage Resistance. Reduces carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive | Armorer 4 | Wasteland | 39 |  |
| Back | Factory Storage | 4 | 2 | | 3.5 | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber, 3 cloth | Armorer 1 | none | 15 | verified against the part's own enchantment |
| Back | Warmonger Storage | 14 | 0 | | 8 | | Improves Damage Resistance. Increases carrying capacity. | | 2 screws, 2 copper, 5 aluminum, 4 adhesive, 3 cloth | Armorer 4 | Wasteland | 39 | verified against the part's own enchantment |
| Waist | Hydraulic | 25 | 25 | | 6 | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 8 steel, 8 rubber, 8 ceramic, 4 adhesive | Armorer 3 | Construction | 25 |  |
| Waist | Primal | 5 | 0 | | 3.5 | | Improves Damage Resistance. Reduces carrying capacity. | | 2 steel, 1 screws, 2 copper | none | Wasteland | 15 |  |
| Waist | Factory Storage | 4 | 2 | | 3.5 | | Improves Damage and Energy Resistance. Increases carrying capacity. | | 4 steel, 2 ceramic, 2 adhesive, 3 rubber, 3 cloth | Armorer 1 | none | 15 | verified against the part's own enchantment |
| Waist | Primal Storage | 5 | 0 | | 4 | | Improves Damage Resistance. Increases carrying capacity. | | 2 steel, 1 screws, 2 copper, 3 cloth | none | Wasteland | 15 | verified against the part's own enchantment |
| Waist | Novatron | 14 | 8 | | 2.5 | | Improves Damage and Energy Resistance. | | 8 steel, 3 rubber, 3 ceramic, 2 adhesive, 2 screws, 2 circuitry, 1 nuclear | Armorer 4 + Robotics Expert 3 | Nuka-World | 44 | 1.3 round 7: DR 14 / ER 8, priced from the vanilla Nukatron torso recipe (co_DLC04Bot_Torso_Nukatron), Armorer 4 + Robotics Expert 3. Gated on co_DLC04Bot_Torso_Nukatron_Global |

## Every hand (1.1)

The frame's **Hand Armor** slot (owner, 2026-12-08): one workbench mod per option, with the robot's own numbers, materials, perks and unlock **for both hands** (the robot gives each hand its own: Primal 5, Sinister 14, Hydraulic 25 / 25; read from `DLCRobot.esm`, the Assaultron hand armors `Claw_Armor_Wasteland01` = Primal, `Wasteland10` = Sinister, `Construction10` = Hydraulic Frame), so the pair adds twice the one-hand numbers and costs twice the one-hand materials. The default, the frame's wetsuit gloves (the 1.0 look), is the robot's "No Hand Armor": it adds nothing and costs nothing. Looks: wetsuit gloves; Primal and Sinister add the metal armor on the right forearm (Sinister with the spike); Hydraulic is the Mechanist gauntlet and glove on both hands (`docs/archive/v1.1.md`). The build reads these rows and `check_values.py` checks them.

| Piece | Model | DR | ER | RR | Weight | Value | Robot effect (the game's words) | Ours | Materials (robot recipe) | Perks | Robot unlock | Earliest level | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hand | Factory Hand | | | | | | | | | none | none | 1 | the default (the robot's No Hand Armor) |
| Hand | Primal Hand | 10 | | | | | Improves Damage Resistance. | | 4 steel, 2 screws, 4 copper | none | Wasteland | 15 | the robot's Wasteland 01 hand, both hands |
| Hand | Sinister Hand | 28 | | | | | Improves Damage Resistance. | | 4 screws, 4 copper, 10 aluminum, 8 adhesive | Armorer 4 | Wasteland | 39 | the robot's Wasteland 10 hand, both hands |
| Hand | Hydraulic Hand | 50 | 50 | | | | Improves Damage and Energy Resistance. | | 16 steel, 16 rubber, 16 ceramic, 8 adhesive | Armorer 3 | Construction | 25 | the robot's Construction 10 hand, both hands |

## Compared with the standard Assaultron (2026-12-06; read from `Fallout4.esm` and `DLCRobot.esm`)

**The bare body matches.** A robot built at the robot workbench with no armor (`DLC01RobotCompanionAssaultronDummy`) has damage resistance 10 and energy resistance 10, which is exactly the frame's own base. What the robot has that the frame does not:

| | Standard Assaultron | Player in the frame |
|---|---|---|
| Damage / energy resistance, bare | 10 / 10 | 10 / 10 |
| Radiation | **immune**: the race perk `ImmuneToRadiation` | radiation resistance 60 |
| Poison | **immune**: the race perk `ImmuneToPoison`, and `PoisonResist` 488 on the race | poison resistance 25 |
| Strength, Agility | 10, 10 (the owner has seen Strength 12 from a robot workbench build) | the player's own |
| Health, action points | 100 on the bare dummy (300 on a mid-level enemy Assaultron), 50 AP | the player's own |
| Limb features | torso "improved health", legs "superior movement speed", arms "superior melee damage, reduced carrying capacity" | **not implemented; noted 2026-12-07, to address only if balance needs it.** Read from the robot's own base Assaultron limbs (DLCRobot.esm): Fortify Health torso +25, legs +25, each arm +5 (and the same added to the radiation health cap); each arm Fortify Melee Damage +10% (+20% for both) and Reduce Carry Weight 20 (dropped, as on the plates); the legs' speed is in the text but not in their records. The owner is not worried about health (the player scales their own). |

**The two immunities are plain perks, not tied to being a robot**: each is an entry-point perk that sets incoming damage of one damage type (radiation, poison) to 0, with a condition on the damage type only. So the frame could grant the same perks to the player with the method proven in 0.8 (a constant enchantment that adds a perk), making the player immune the way the robot is. Untested on a player; it also changes how radiation areas play.

**A whole robot against our outfit**, per kit (robot totals count every part the kit has, head and hands included; ours count the pieces we offer, so **head and hands are the difference**; both include the 10 / 10 base). "Takes" is the share of a 60-damage hit that gets through, from the game's formula `(0.15 x damage / resistance) ^ 0.365`:

| Kit | Robot parts (with head / hands) | Our pieces | Robot DR / ER | Ours DR / ER | Takes (robot / ours) |
|---|---|---|---|---|---|
| Factory | 8 (2 / 0) | 6 | 42 / 26 | 34 / 22 | 57% / 62% |
| Actuated | 6 | 6 | 106 / 106 | 106 / 106 | 41% / 41% |
| Voltaic | 6 | 6 | 130 / 130 | 130 / 130 | 38% / 38% |
| Hydraulic | 10 (1 / 2) | 7 | 260 / 260 | 185 / 185 | 29% / 33% |
| Primal | 10 (1 / 2) | 7 | 60 / 10 | 45 / 10 | 50% / 56% |
| Sinister | 7 (1 / 0) | 6 | 73 / 10 | 64 / 10 | 47% / 49% |
| Savage | 5 | 5 | 60 / 10 | 60 / 10 | 50% / 50% |
| Merciless | 6 | 6 | 88 / 10 | 88 / 10 | 44% / 44% |
| Warmonger | 8 (0 / 2) | 6 | 122 / 10 | 94 / 10 | 39% / 42% |

For scale: the 0.8 calibration targets were 200 (Hydraulic) and 170 (Warmonger), and vanilla's heaviest sets (max Ballistic Weave plus five heavy pieces) reach 221 to 246, which take about 30%.

**What this says**
- **Physical resistance is closer to the robot than it looks.** The formula is flat: doubling resistance only cuts damage taken by about 22%. Our Hydraulic (185) takes 33% of a 60-damage hit where the robot (260) takes 29%, and where vanilla's best (246) takes 30%. A flat 1.25 multiplier on the Wasteland kits would change damage taken by only 8%.
- **The real gap is energy.** The robot's Wasteland plates give **0** energy resistance, so a Wasteland outfit sits at 10 and takes about **96%** of energy damage (lasers, plasma, fire is separate). The robot lives with this because it cannot be poisoned or irradiated; a player does not get that trade unless the frame gives it.
- **Head and hands cost Hydraulic the most** (75 of 260), then Warmonger (28) and Factory (8). The rest are within a few points, or equal.
- **The immunity is what the lower numbers were balanced against.** The frame has 60 radiation and 25 poison resistance; the robot has neither damage type at all. That is the "feels frail" point.

**Do bleed, poison and radiation stack on a robot? Yes, additively.** Each part carries an enchantment that adds **+1** to one shared value per effect (`DLC01Bot_BleedDamage_AV`, `..._PoisonDamage_AV`, `..._RadsDamage_AV`; Voltaic's energy adds +2 a part to `..._EnergyDamage_AV`, and the robot's perk turns that into 1% of each hit a point). Four bleed parts make a bleed worth four points, not four separate bleeds. Melee damage parts are the same kind of sum: "Fortify melee damage" of +5%, +10% or +50% a part. **Our 0.8 riders did not do this**: they were separate on-hit perks, and only one applied per hit. To stack on the player, the shared-value approach is the one that does (each piece adds points to one value of ours, and one effect reads it); whether the game lets us read such a value in a hit effect needs testing.

## Checked against the robot's own parts (2026-12-06)

Every DR and ER in this table was compared with the **enchantment on the robot part itself** (`DLC01EnchBot_FortifyResistDamage<set>` and its energy twin, read from `DLCRobot.esm`): **all 83 models match, with no differences**, including the six storage parts (Factory Storage is the factory plate's 4 / 2, Warmonger storage the Warmonger plate's 14, Primal Storage Primal's 5). The robot's values per set: Standard 4 / 2, Construction 01 16 / 16, 09 20 / 20, 10 25 / 25, Wasteland 01 to 10 from 5 to 14 (damage only; 11 to 15 also exist). So a robot built from the same parts gets exactly these numbers on top of its own 10 / 10 base, which the frame matches.

## To settle (for the owner; nothing here is decided)

1. **Scale.** The robot's numbers are small next to the 0.8 player totals, which came out near 1.25 times the robot's per-piece sums: a full Hydraulic outfit is 175 here (185 with the frame's 10), against 200 in 0.8; a full Warmonger is 84 (94 with the frame), against 170. Wasteland kits are the low end by design in the robot's own list; do you want a flat multiplier (about 1.25 to 2), a per-tier one, or the raw numbers?
2. **Energy resistance on the Wasteland plates.** The robot gives them **0**. A player in Warmonger takes full energy damage. Options: leave it (a deliberate weakness), mirror DR, or a fraction of DR.
3. **Carry weight.** The robot's Wasteland plates say "Reduces carrying capacity" and its frames and storage parts say "Increases". 0.8's rule was "never a carry penalty" (weight as frame weight instead). Keep that: a bonus on the frames and storage, nothing on the plates?
4. **The riders** (bleed, poison, irradiate, stagger, energy damage, more melee damage): per piece as the robot has them, or on the right arm only? 0.8 found several hit perks on one item apply only one rider per hit; across several worn pieces it is untested. Radiation riders were too brief to confirm in 0.8.
5. **Weight and value** are blank: the robot parts have neither.
6. **Gates.** The *Perks* and *Earliest level* columns are the robot recipes'; our pieces would be gated by the robot workbench being craftable (as the frame is) plus these perks. 0.8 asked for Armorer plus one of Science, Blacksmith or Robotics Expert; the robot asks for Armorer alone on most parts. Which?
7. **Storage rows** are verified (the parts carry the same enchantments as their plates). **Fury** is a mix and has no robot number: it takes the Merciless arm's and the Barbaric rear's.
8. **Materials.** The robot's costs are for a robot (one or two steel per part) and tiny next to our one-steel placeholders; use them as they are, or scale?

### Owner's answers (2026-12-06)

1. **Scale:** perhaps a body upgrade on the frame (ballistic weave or another upgrade, with level gates) that raises resistance without changing the frame's look. To be looked at; not decided.
2. **Energy resistance on the Wasteland plates:** same: look at it together with the body upgrade or allow mods (Asbestos lining, etc.) to be used to increase energy resistance if desired.
3. **Carry weight:** to be looked at. Full worst-case wasteland set has a 140 or so carry weight penalty; 5 pieces of deep pockets would offset some of this. Survival carry weight is the biggest problem. 
4. **Riders:** do they stack on a robot? (Answered above: yes, additively.) To be worked through after the resistances. The key is attach speed on an Assaultron is fixed; fast and very fast weapons with stacking is likely overpowered.
5. **Gates:** use what the robot workbench uses (the *Perks* and *Earliest level* columns). Anything we create ourselves (an advanced body, say) gets gates we choose.
