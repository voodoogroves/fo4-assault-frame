# Release notes: 1.0 (draft)

**Draft, 2026-12-06.** Written for the people who will download the mod. Facts marked **[check]** need confirming before upload; the mod's public name is **[TBD]** (the working name is FO4-Assault).

## What it is

BE AN ASSAULTRON (kinda).

The **Assaultron Frame** is an underarmor that replaces the player's body with the robot's torso, legs and arms (the head, hands and a neck collar stay yours, so guns and your face work as normal). Over it you can wear **seven pieces**, each with its own armor model slot: chest, back, waist, left and right arm, left and right leg. Every model is replica of the robot workbench kit (Factory, Actuated, Voltaic, Hydraulic and the Wasteland plate tiers from Primal to Warmonger, named as the workbench names them), 81 models in all. Paint comes from the robot workbench's 18 colors. Each piece takes the game's own metal armor linings. 

The frame takes a **module**: Tesla Coils, Radiation Coils or Infiltration Systems - the stealth one is tweaked to instead of being a stealth field, provide a stealth-like function (similar to Chineses Stealth Suit / Power Armor)

Vanilla female body only for now, though this also works on the Vanilla male - you just will look like an assaultron ;-) 

## What you need

- Fallout 4 with the **Automatron** and **Far Harbor** DLC. **[check]**
- No scripts and no other mods. A light plugin (ESL-flagged); it adds no Papyrus.

## Getting started

- Craft the frame and the pieces at the **Chemistry Station**, in their own **Assaultron** tab. The frame needs **Armorer 1, Science 1** and the same unlocks the robot workbench asks for the Assaultron's body: the Assaultron legs and the right arm. A crafted piece starts with its Factory model; install any other model at the armor workbench. The waist starts empty (the robot has no factory waist). Everything unlocks at the end of Automatron. 
- Model recipes cost what the robot workbench charges for that part, with the same perks and unlocks.
- Tesla Coils, Radiation Coils and Infiltration Systems are crafted at the armor workbench, on the frame, with the robot torso mods' own recipes (Infiltration borrows the Stealth Field recipe).

## What the pieces do

- **Resistance, weight and effects** are from the robot parts' values: damage and energy resistance per piece, melee targets bleed / are irradiated / are poisoned on the spiked, toxic and noxious plates, Voltaic's extra energy damage, Hydraulic's chance to stagger. Every model's description says what it adds, in the robot's wording, with the numbers.
- **Hand armor** is folded into the arms: the robot's Hydraulic, Primal and Warmonger hands give their resistance to the matching arm. I've kept the hands so you can, you know, use a weapon. Post 1.0 I'll probably make the hands and armor a mod on the arms w/o a visualization (the current visualization is all 3 pronged claw, etc.)
- **Melee damage:** +5% on each Actuated, Voltaic and Hydraulic arm, on one-handed, two-handed and unarmed weapons. NOTE: I suspect some of the riders will be too powerful on fast / very fast melee weapons and may re-scope to just work with unarmed (and make an unarmed version of the assaultron blade). 
- **Carry weight:** Actuated, Voltaic, storage and Hydraulic pieces add capacity as the robot's do. **The robot's carry-weight penalty on the Wasteland plates is not used** (it would leave a survival-mode player with nothing to carry); see the questions below.
- **Speed:** the Actuated legs make you a little faster - 5% each (this is the value from the robot workbench mod) and together are 10%. 
- The frame itself gives +2 Strength, 10 damage and energy resistance, 500 radiation resistance (a damaged Hazmat Suit's value) and 25 poison resistance. Assaultrons are immune to radiation and poison, but that seemed too much; we can adjust in later versions based on feedback.

## Known issues

- Idle and some weapon animations can clip through the bulkier hardware; there is no fix, just an FYI. Many of the frames and pieces are big and bulky.
- Pieces can be worn without the frame; they then sit over your own body. Most of the Wasteland plates look fine that way; the Factory, Actuated, Hydraulic and Voltaic legs look worst. Later version I may put in a script to hard-require the underarmor be equipped - but I wanted to test this look and behavior on my PlayStation first. 
- The frame replaces the body slot, so other body armor does not layer with it.
- Several on-hit effects on one piece applied only one per hit in testing; the plugin shares one effect per piece. Poison does little against targets that resist it.
- Vanilla female body only really tested. 
- Slots **56 and 57** (back and waist) can clash with backpack mods that use them (Wearable Backpacks and Pouches uses 54 to 57). **[check against current versions]**

## Please tell me what you think

We would like feedback on:

1. **Locking the pieces to the frame** underarmor, or leaving them usable over other underarmors. Refitting other armors on top of the assaultron body, while fun, would be tedious. I am considering a small mechanic that helps activate the on/off capability. 
2. **Keeping or dropping the armor linings** (Weighted, Strengthened, Dense, Pocketed, Deep Pocketed, Lighter Build, Ultra-Light Build and the rest). Some may be too strong; however some may be necessary to really deal with weight in survival. 
3. **How to handle radiation** on the frame (it is a machine body: no RadAway? a slow decay? higher resistance?).
4. **How to handle survival mode and any tuning**, including the carry-weight penalties we are not using. I've not included the carry weight penalties from the wasteland pieces (Primal, Warmonger, etc.). You could end up with about 140-160 reduction in carry weight just equipping them all. As a player, especially on survival, this would make them pretty useless. See feedback item 2 above. Also considering how this would / should interact with stimpacks, robot repair kits, chems, etc. Right now these all work "as human".

## Permissions and credits

Free to use. Patches welcome. Please ask before re-uploading or reusing any part. Never to be sold. Published as voodoogroves. No donation links. The build scripts are MIT licensed. *This material is not made, guaranteed or supported by ZeniMax or its affiliates.* **[check wording with docs/decisions.md 2026-11-26]**

This was made on my Steam Deck using ModOrganizer2, the CreationKit, VSCode w/ a CladueCode extension. Testing was done on the Steam Deck, and screenshots are in-game from there.
