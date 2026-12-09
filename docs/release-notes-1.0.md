# assaultron-armor: release notes 1.0 (draft)

**Draft, 2026-12-07.** Written for the people who will download the mod. Facts tagged "check" in square brackets need confirming before upload; the mod is called **assaultron-armor**.

## What it is

BE AN ASSAULTRON (kinda).

The **Assaultron Frame** is an underarmor that replaces the player's body with the robot's torso, legs and arms (the head, hands and a neck collar stay yours, so guns and your face work as normal). Over it you can wear **seven pieces**, each with its own armor model slot: chest, back, waist, left and right arm, left and right leg. Every model is a replica of a robot workbench kit (Factory, Actuated, Voltaic, Hydraulic and the Wasteland plate tiers from Primal to Warmonger, named as the workbench names them), 81 models in all. Paint comes from the robot workbench's 18 colors, and every piece takes its own paint. The chest, arms and legs each take the game's own metal armor lining mods (dense, strengthened, etc.). 

The frame takes a **module**: Default (nothing), Tesla Coils, Radiation Coils or Infiltration Systems, and the frame is named for the module it carries ("Tesla Assaultron Frame"). The stealth one is tweaked: instead of a stealth field, it provides a stealth-like function (similar to the Chinese Stealth Suit / Power Armor).

Vanilla female body only for now, though this also works on the Vanilla male - you will just look like an Assaultron ;-) 

## What you need

- Fallout 4 with the **Automatron** and **Far Harbor** DLC (the plugin's masters are Fallout4.esm, DLCCoast.esm and DLCRobot.esm). No script extender.
- No scripts and no other mods. A light plugin (ESL-flagged); it adds no Papyrus.

## Install

Add the zip with your mod manager, or copy `assaultron-armor.esp` and the two `.ba2` files into the game's Data folder. Enable `assaultron-armor.esp`. It is a light (ESL-flagged) plugin and adds no scripts. You can add it to an existing game; a new game is the cleanest start, since a later update may change numbers on pieces you already wear.

## Getting started

- Craft the frame and the pieces at the **Chemistry Station**, in their own **MISC - ASSAULTRON ARMOR** tab. The frame needs **Armorer 1, Science 1** and the same unlocks the robot workbench asks for the Assaultron's body: the Assaultron legs and the right arm. The frame costs what the robot's own Assaultron torso, legs and arms cost at the robot workbench. A crafted piece starts with its Factory model; install any other model at the armor workbench. The waist starts empty (the robot has no factory waist). Everything unlocks at the end of Automatron. 
- Model recipes cost what the robot workbench charges for that part, with the same perks and unlocks.
- Tesla Coils, Radiation Coils and Infiltration Systems are crafted at the armor workbench, on the frame, with the robot torso mods' own recipes (Infiltration borrows the Stealth Field recipe).

## What the pieces do

- **Resistance, weight and effects** are from the robot parts' values: damage and energy resistance per piece, melee targets bleed / are irradiated / are poisoned on the spiked, toxic and noxious plates, Voltaic's extra energy damage, Hydraulic's chance to stagger (unconfirmed, see Known issues). Every model's description says what it adds, with the numbers.
- **Hand armor** is folded into the arms, using the hand armor the Assaultron's robot workbench offers (Primal Plate 5, Sinister Plate 14, Hydraulic Frame 25 / 25 damage resistance): the Grim, Cruel and Wicked arms take the Primal hand, Sinister and every heavier Wasteland arm take the Sinister hand, and the Hydraulic arms take the Hydraulic hand. Factory, Actuated and Voltaic arms have none yet. I've kept the hands so you can, you know, use a weapon. Post 1.0 I plan a hand armor slot on each arm, but as there was extra fitting and strangeness I didn't include that in this release. 
- **Melee damage:** +5% on each Actuated, Voltaic and Hydraulic arm, on one-handed, two-handed and unarmed weapons. NOTE: I suspect some of the riders will be too powerful on fast / very fast melee weapons and may re-scope to just work with unarmed (and make an unarmed version of the assaultron blade). 
- **Carry weight:** Actuated, Voltaic, storage and Hydraulic pieces add capacity as the robot's do. **The robot's carry-weight penalty on the Wasteland plates is not used.** It would leave a survival-mode player with no ability to carry anything; see the questions below.
- **Speed:** the Actuated legs make you a little faster - 5% each (this is the value from the robot workbench mod) and together are 10%. 
- The frame itself gives +2 Strength, 10 damage and energy resistance, 500 radiation resistance (a damaged Hazmat Suit's value) and 25 poison resistance. Assaultrons are immune to radiation and poison, but that seemed too much; we can adjust in later versions based on feedback.

## Known issues

- Idle and some weapon animations can clip through the bulkier hardware; there is no fix, just an FYI. Many of the frames and pieces are big and bulky.
- Pieces can be worn without the frame; they then sit over your own body. Most of the Wasteland plates look fine that way; the Factory, Actuated, Hydraulic and Voltaic legs look worst. Later version I may put in a script to hard-require the underarmor be equipped - but I wanted to test this look and behavior on my PlayStation first. 
- The frame replaces the body slot, so other body armor does not layer with it well, and will clip / look funky. 
- Several on-hit effects on one piece applied only one per hit in testing; the plugin shares one effect per piece. Poison does little against targets that resist it.
- Vanilla female body only really tested.
- The Hydraulic chest's chance to stagger a melee target (the robot's own, 15% a hit) did not show up in testing, so treat it as unconfirmed. The other on-hit effects (bleed, radiation, poison) were confirmed. 
- **Body slots in use.** The frame takes slots 33 to 40 (the body, and the hands on 34 and 35); the pieces take 41 (chest), 42 and 43 (arms), 44 and 45 (legs), 56 (back) and 57 (waist). Anything else you wear in those slots will not wear together with the one that overlaps: gloves, other underarmor and body armor from other mods are the likely ones. Not tested against other mods.
- **Backpacks and the Back and Waist pieces.** The Back and Waist pieces use body slots 56 and 57. A backpack worn with them can clip through the Back piece (seen with a survival backpack over the Factory Storage back), and mods that use those slots (Wearable Backpacks and Pouches uses 54 to 57) may conflict or hide a piece. Wear one or the other if it looks wrong.

## Please tell me what you think

I would like feedback on:

1. **Locking the pieces to the frame** underarmor, or leaving them usable over other underarmors. Refitting other armors on top of the Assaultron body, while fun, would be tedious. I am considering a small mechanic that helps activate the on/off capability. 
2. **Keeping or dropping the armor linings** (Weighted, Strengthened, Dense, Pocketed, Deep Pocketed, Lighter Build, Ultra-Light Build and the rest). Some may be too strong; however some may be necessary to really deal with weight in survival. 
3. **How to handle radiation** on the frame (it is a machine body: no RadAway? a slow decay? higher resistance?).
4. **How to handle survival mode and any tuning**, including the carry-weight penalties we are not using. I've not included the carry weight penalties from the wasteland pieces (Primal, Warmonger, etc.). You could end up with about 140-160 reduction in carry weight just equipping them all. As a player, especially on survival, this would make them pretty useless. See feedback item 2 above. Also considering how this would / should interact with stimpacks, robot repair kits, chems, etc. Right now these all work "as human".

## Permissions and credits

Free to use. Patches that require this mod are welcome. Please ask before re-uploading it or reusing any part of it, including for AI training or forks. Never sell it or put it behind payment. Published as voodoogroves. No donation links. The build scripts are MIT licensed.

This was made on my Steam Deck using ModOrganizer2, the CreationKit, VSCode w/ a Claude Code extension. Testing was done on the Steam Deck, and screenshots are in-game from there.

## AI use

Claude (Anthropic) wrote the build scripts that make the models, materials, textures and plugin from Fallout 4's own Assaultron and robot parts. I directed the design and tested it in game. The names and descriptions are the robot workbench's own wording with our numbers. No image-generation model made anything in the mod.

## Credits

Bethesda: Fallout 4 and the Automatron and Far Harbor DLC, whose models and textures this mod uses and recolors.
BSArch and FO4Edit: ElminsterAU and the xEdit team. baunpack, from fo76utils: used to read the game's archives.
Claude (Anthropic): build scripts.

THIS MATERIAL IS NOT MADE, GUARANTEED OR SUPPORTED BY ZENIMAX OR ITS AFFILIATES.
