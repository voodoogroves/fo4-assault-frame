# assaultron-armor: mod description (1.3 draft)

**Version 1.3.** Written for the people who will download the mod. Facts tagged "check" in square brackets need confirming before upload; the mod is called **assaultron-armor**. What changed in each version is in [`release-notes.md`](release-notes.md).

## What it is

BE AN ASSAULTRON (kinda).

The **Assaultron Frame** is an underarmor that replaces the player's body with an assaultron's. The head and a neck collar stay, so your face works as normal; the hands are the frame's too, using wetsuit gloves from Far Harbor so that weapons can still be equipped and used. Over it you can wear assaultron-modeled armor in the following slots: chest, back, left and right arm, left and right leg. The frame itself takes a **Hand Armor** option and a **Torso** option at the armor workbench (hands were fiddly to work separately; torso has the things like "Storage" options). Every model is a replica of a robot workbench kit (Factory, Actuated, Voltaic, Hydraulic and the Wasteland plate tiers from Primal to Warmonger). Paint comes from the robot workbench's 18 colors, and every piece should take its own paint. The chest, arms and legs each can be modified with metal armor lining mods (dense, strengthened, etc.). 

The frame also takes a **module**: Default (nothing), Tesla Coils, Radiation Coils or Infiltration Systems. The module SHOULD name the frame in your inventory when equipped ("Tesla Assaultron Frame"). The stealth one is tweaked: instead of a stealth field that boosts your allies (which is what the default robot misc torso mod does), it provides a stealth-like function (similar to the Chinese Stealth Suit).

Vanilla female body only for now, though this also works on the Vanilla male - you will just look like an Assaultron ;-) 

## What you need

- Fallout 4 with **all the DLCs** (Automatron, Far Harbor and Nuka-World are the ones this mod uses; the plugin's masters are Fallout4.esm, DLCRobot.esm, DLCCoast.esm and DLCNukaWorld.esm). No script extender.
- No scripts and no other mods. A light plugin (ESL-flagged); no Papyrus.

## Install

Add the zip with your mod manager, or copy `assaultron-armor.esp` and the two `.ba2` files into the game's Data folder. Enable `assaultron-armor.esp`. It is a light (ESL-flagged) plugin and adds no scripts. You can add it to an existing game; a new game is the cleanest start, since a later update may change numbers on pieces you already wear.

## Getting started

- Craft the frame and the pieces at the **Chemistry Station**, in the **MISC - ASSAULTRON ARMOR** tab. The frame needs **Armorer 1, Science 1** and the same unlocks the robot workbench needs for the Assaultron's body: the Assaultron legs and the right arm. The frame costs what the robot's own Assaultron torso, legs and arms cost at the robot workbench. A crafted piece starts with its Factory model; install any other model at the armor workbench. The waist is not a piece: install one on the frame at the armor workbench (a new frame starts with No Waist). Everything unlocks at the end of Automatron. **To skip that** (or if you never played Automatron): the gate is the robot mod unlocks, and the cheat terminal that unlocks all robot mods opens it (tested on PlayStation). The perk requirements (Armorer and so on) still apply. 
- Model recipes cost what the robot workbench charges for that part, with the same perks and unlocks. The hand options are the same: install one on the frame at the armor workbench (Primal needs the Wasteland unlock, Sinister the Wasteland unlock and Armorer 4, Hydraulic the Construction unlock and Armorer 3).
- Tesla Coils, Radiation Coils and Infiltration Systems are crafted at the armor workbench, on the frame, with the robot torso mods' recipes (Infiltration borrows the Stealth Field recipe).

## What the pieces do

- **Resistance, weight and effects** are from the robot parts' values: damage and energy resistance per piece, melee targets bleed / are irradiated / are poisoned on the spiked, toxic and noxious plates, Voltaic's extra energy damage, Hydraulic's chance to stagger (unconfirmed, see Known issues). Every model's description says what it adds, with the numbers.
- **Hands.** The frame has a **Hand Armor** slot at the armor workbench; each option replaces both of the frame's hands and adds the robot's own hand armor numbers for the pair:
- **Torso and waist.** The frame has a **Torso** slot at the armor workbench (the waist slot): **Standard Torso** (the default), Hydraulic, Primal, Factory Storage, Primal Storage or Novatron.
- **Novatron (needs Nuka-World).** A set built on the Factory plates: six Novatron pieces (chest, back, both arms, both legs) and the **Novatron Torso** on the frame. Each gives increased ER/DR and needs the Nuka-World robot-part unlock. The whole set (six pieces and the Novatron Torso) gives **+25% damage** (you need to equip all Novatron pieces to get this bonus). You can paint them other colors; they are essentially the factory shape but a later-level boost. 
- **Other Boosts** Different robot pieces add things like extra carry capacity, increased melee damage, etc. These have all been moved over to the best of my ability to the armor piece. Hydraulic has great carry weight, DR, ER, etc. 
- The base frame  gives +2 Strength, 10 damage and energy resistance, 500 radiation resistance (a damaged Hazmat Suit's value) and 25 poison resistance. Assaultrons are immune to radiation and poison, but that seemed too much; I may  adjust in later versions based on feedback.

## Known issues

- The Primal and Sinister guards are on the **right** forearm only (the left has the Pip-Boy). Hydraulic Hand has no tube on the left arm: it clipped through the Pip-Boy. On Hydraulic Hand the back of the hand stays gunmetal in every paint color.
- Idle and some weapon animations can clip through the bulkier hardware; there is no fix, just an FYI. Many of the frames and pieces are big and bulky.
- Pieces can be worn without the frame; they then sit over your own body. Some of the Wasteland plates look fine that way because they are kinda honking big; the Factory, Actuated, Hydraulic and Voltaic legs look worst. Later version I may put in a script to hard-require the underarmor be equipped - but I wanted to test this look and behavior on my PlayStation first. 
- The frame replaces the body slot, so other body armor does not layer with it well, and will clip / look funky. 
- Vanilla female body only really tested.
- The Hydraulic chest's chance to stagger a melee target I had a hard time verifying in testing, so treat it as unconfirmed. The other on-hit effects (bleed, radiation, poison) were confirmed. 
- **Body slots in use.** The frame takes slots 33 to 40 (the body, and the hands on 34 and 35); the pieces take 41 (chest), 42 and 43 (arms), 44 and 45 (legs), and 56 (back). Anything else you wear in those slots will not wear together with the one that overlaps: gloves, other underarmor and body armor from other mods are the likely ones. Not tested against other mods, but I tried to look at the other mods I use / used and keep slots aligned. 
- **Backpacks and the Back piece.** The Back piece uses body slot 56. A backpack worn with it can clip through the Back piece (seen with a survival backpack over the Factory Storage back), and mods that use those slots (Wearable Backpacks and Pouches uses 54 to 57) may conflict or hide it. Wear one or the other if it looks wrong.

## Please tell me what you think

Things I'd like other player's opinoins on

1. **Locking the pieces to the frame** underarmor, or leaving them usable over other underarmors. Refitting other armors on top of the Assaultron body, while fun, would be tedious. I am considering a small mechanic that helps activate the on/off capability lock.
2. **Keeping or dropping the armor linings** (Weighted, Strengthened, Dense, Pocketed, Deep Pocketed, Lighter Build, Ultra-Light Build and the rest). Some may be too strong; however some may be necessary to really deal with weight in survival. 
3. **How to handle radiation** on the frame (it is a machine body: no RadAway? a slow decay? higher resistance?).
4. **How to handle survival mode and any tuning**, including the carry-weight penalties we are not using. I've not included the carry weight penalties from the wasteland pieces (Primal, Warmonger, etc.). You could end up with about 140-160 reduction in carry weight just equipping them all. As a player, especially on survival, this would make them pretty useless. See feedback item 2 above. Also considering how this would / should interact with stimpacks, robot repair kits, chems, etc. Right now these all work "as human".

## Permissions and credits

Free to use. Patches that require this mod are welcome. Please ask before re-uploading it or reusing any part of it, including for AI training or forks. Never sell it or put it behind payment. Published as voodoogroves. No donation links. The build scripts are MIT licensed.

This was made on my Steam Deck using ModOrganizer2, the CreationKit, VSCode w/ a Claude Code extension. Testing was done on the Steam Deck, and screenshots are in-game from there.

## AI use

Claude (Anthropic) used for the various scripts, build and assembly. Models, materials, textures and plugin are from in-game assets (Assaultron and robot parts, Marine Wetsuit, Mechanist Armor, Novatron, etc.). The names and descriptions are the robot workbench's with our numbers and tweaks. No image-generation model made anything in the mod - all in-game screenshots only.

## Credits

Bethesda: Fallout 4 and the Automatron, Far Harbor and Nuka-World DLC, whose models and textures this mod uses and recolors.
BSArch and FO4Edit: ElminsterAU and the xEdit team. baunpack, from fo76utils: used to read the game's archives.
Claude (Anthropic): build scripts.

THIS MATERIAL IS NOT MADE, GUARANTEED OR SUPPORTED BY ZENIMAX OR ITS AFFILIATES.
