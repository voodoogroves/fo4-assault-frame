# Handoff log: fo4-assault

History, newest first. **Not the current state**: read [`handoff.md`](handoff.md) for that. When a handoff is rewritten, the entries it no longer needs move here, dated, at the top. Nothing here is deleted; git history has the rest.

## 2026-12-09, release record split per channel

The handoff said "1.0 is released: Nexus and PlayStation" and "the `v1.0` tag waits on the Nexus URL"; `releases/1.0.md` and `release-page.md` also gated the tag on the Nexus upload. Wrong on both counts: Nexus was never uploaded, and a version tag does not wait on a channel (Rhodes `decisions.md`, 2026-12-05). Fixed: `v1.0` tagged on `b608ec9`; the record has a section per channel.

## 2026-12-08, Hydraulic Hand paint (branch `feature/hand-paint`)

Our own MSWP per paint plus a tinted Mechanist diffuse per colour; no UV re-wrap. Palette sampling of the robot paints gave nonsense, so the colours are a table. Per-channel scaling clipped pale paints and turned their hue; replaced by a hue-keeping tone (brightness from the texture, eased, lifted to hold the mean). Played: second swap property applies, the swap matches our material name, 7 post-build checks pass (Original/No Paint gunmetal, first person, 1.0 frame, both hands, repaint, big arm pieces). Open: first-person strap takes the paint.

## 2026-12-08, Hydraulic Hand (branch `feature/hand-hydraulic`)

Built in the Mechanist's silver. Tried and dropped, in order: the slot-60 claim on the hand addon (does not hide the Pip-Boy on the frame); a window cut in the left tube around the Pip-Boy (136 then 81 triangles; clipping and an ugly edge); the tube removed (kept). Paint: the metal bits moved onto the frame's plating material with a flat UV (solid neon), a planar projection (smear), a per-part cylinder wrap from several atlas patches (worn grey, riveted panel, plain bottom strip: best, front good, sides melted). Parked behind `PAINT_METAL`.

## 2026-12-08, from branch `feature/hand-hydraulic` (not yet merged when the log was split)

**1.1 Primal Hand done (2026-12-08, played, branch `feature/hand-primal`):** `build/writehands.py` writes `AssaultHandsPrimal.nif` (+ `_1st`): both wetsuit hands plus the light metal forearm on the right, in the Mechanist container; the frame's tier 2 draws it (`HAND_MODELS` in `buildplugin.py`, addon `0x9E1`). **The frame's own paint swap reaches the guard** (played: it took the blue); the guard is wrapped in the frame's plating material, so hinges and clasps take the paint too (owner's note: **to split in the Sinister round**: plate in the frame material, small parts in the recoloured vanilla metal, needs `makeforearm.py` back in `build.sh`). **Sinister Hand done too (played, branch `feature/hand-sinister`):** the heavy forearm with the spike. **Both guards now split plate from trim** (owner: the paint was on the inner pieces too): only the outer plate (`writehydra.PLATE_PARTS`: light 2 and 8, heavy 5 and 15) takes the frame's material, wrapped from a plain panel of the Construction kit atlas (`BARREL_SPOT` set in `writehands.py`, texture space u 0.755, v 0.20); the tube, straps, rivets and spike keep the recoloured vanilla metal (`makeforearm.py` is back in `build.sh`). Next: **Hydraulic** (Mechanist gauntlet and glove on both hands). Roadmap: a clean (no wear) paint option later.

## The whole handoff as of 2026-12-08, before the split into handoff and log



Updated: 2026-12-06, end of a long session, from VS Code on the Steam Deck. The 0.8 handoff is in git history (`git show 07884b4:docs/handoff.md`); 0.8's spec is `docs/tiers.md`; 0.8 is tagged `v0.8`.

Working name **FO4-Assault**. Repo `~/Repos/fo4-assault-frame` (all work lives here: `docs/` handoff and specs, `build/` scripts, `papyrus/` the probe, `work/` git-ignored for renders, proofs and throwaway scripts). Never commit game assets (Rhodes `docs/decisions.md`, 2026-11-24). Only the owner asks for commit, push and merge. **Never commit to `main`**: a typed branch, a PR, merge when asked (`gh` is `~/.local/bin/gh`, logged in).

### Latest (2026-12-08): 1.0 is released; the post-1.0 plan is written

**Start here for post-1.0 work:** [`docs/roadmap.md`](roadmap.md) (1.1 and "later") and [`docs/v1.1.md`](v1.1.md) (the 1.1 spec, with every decision and what is unproven). `main` holds everything (1.0 shipped 2026-12-07). Branch per task, PR, merge when the owner asks.

**1.1 scope (owner):**
1. **Hand armor slot** on each arm piece, with the robot's hand options (None / Primal 5 / Sinister 14 / Hydraulic 25 / 25) and new hand **models**: a base glove-plate, then the **Mechanist gauntlet** (hand left out), some with extras. The base is undecided between the Railroad Armored Coat gloves and Kellogg's gloves (Armored Coat read and drawn, Kellogg not looked at). The left arm addon claims slot 60 (the Pip-Boy's) as the Mechanist suit does (read from the records; untested on our pieces). The generated metal forearm comes out where the gauntlet goes. Details: `docs/v1.1.md`, "The hand models".
2. **Riders on unarmed melee only.**
3. **New unarmed hand weapons** (the robot's hand weapons; the spike on the glove is a maybe).
4. **Novatron look** as a paint option (`DLC04Spacebots` `010170C3`); its armor is the plain Factory kit, no new numbers.
5. **A backdoor to turn the mod on:** skips the robot unlock globals and the Automatron quest need, **not** the perks. Mechanism undecided (PC batch file `build/console/assault_unlock.txt`, a perk book, or a script).

**1.1 step 1 done (2026-12-08, played, branch `feature/remove-right-arm-plate`):** the right-arm generated metal forearm (cuff, spike, clasps) is removed from every arm (`writehydra.RIGHT_FOREARM = False`; the recolour step in `build.sh` is commented out, `makeforearm.py` stays for the hand tiers). Left and right match; first person looks fine. Not checked: whether a piece crafted in 1.0 updates in place. **Plan agreed with the owner:** (2) a hand slot with the default glove (a, 0 DR); the arm models lose the hand values baked in 1.0 (a one-time drift on old saves is accepted) and each tier carries its own DR/ER: (b) Primal 5, heavy metal glove; (c) Sinister 14, same plus a spike (maybe); (d) Hydraulic 25/25, Mechanist gauntlet. (3) the models, one object per round. Base glove: Armored Coat (Kellogg's unseen). Dev install: MO2 mod `Assault`, profile `Assaultron Test` with `Assault` ticked and `assaultron-armor` and `assaultron-armor loose` unticked.

**1.1 step 2 done (2026-12-08, played, branch `feature/hand-slot`):** the Hand slot is on both arms (Glove default and free, Primal Hand 5, Sinister Hand 14, Hydraulic Hand 25 / 25, the robot's own recipes), the baked hand numbers are out of the arm rows (`docs/values.md`, "Every hand"; `check_values.py` checks it), and every hand still draws the plain arm. Mechanism proven (`docs/v1.1.md`, "Hand slot mechanism"): arm-model and hand mods both add into `AddonIndex` (index = kit + 1 + 32 x tier), ids `0xF72`, `0xF80` to `0xF97` (left), `0xFA0` to `0xFB7` (right). **Next, step 3: the hand models, one per round**, starting with the default glove (Armored Coat or Kellogg's: render both first, `work/renders/hands/`); a hand's look goes in its `INDX` entries as an extra `MODL` (`piece_records()`, the "1.1" loop). Not checked: an arm crafted in 1.0 (slot, numbers).

**1.1 hands, redesigned (2026-12-08, plumbing played, branch `feature/hand-armor-frame-slot`):** the hands are a **Hand Armor slot on the frame** (Factory Hand = the 1.0 wetsuit gloves by default, Primal Hand 10, Sinister Hand 28, Hydraulic Hand 50 / 50 for both hands, the robot's own recipes doubled), not a slot on each arm (removed) and not a separate piece (tried, dropped). Every option still draws the wetsuit gloves; each look is its own round: **Primal** (wetsuit hands plus the light metal forearm on the right, `farmr_lite_1`), **Sinister** (the heavy one with the spike), **Hydraulic** (Mechanist gauntlet and glove on both hands). Container for all combined models: `mechanistbody.nif` (it has every bone). Plan, findings and steps: `docs/v1.1.md`, "The hands". The engine facts (one addon per index and per slot, slot 34 hides both skin hands, 35 never drew, `LNAM` needed) are in Alexandria `fo4-modular-armor-mods`. Experiments are saved in `work/scripts/hands/*.diff` (git-ignored). A 1.0 frame in a save has no hand mod: release note.

**Open bug: [#29](https://github.com/voodoogroves/fo4-assault-frame/issues/29)** the Waist piece cannot go back to default (seen on PlayStation). Cause read from `build/kits.py`: the waist has no factory model and no None option. A model-less None entry is the idea, untested. Probably 1.0.1.

**Nothing in 1.1 is built.** Suggested first step: make the two hand models (A and B) as clean single-hand models, mock the extras as pictures, then build them as a hand slot. The robot hand parts do not place on an arm without bone work; the player-body files (Mechanist, gloves) do. Pictures and mockup scripts are in `work/` (git-ignored, on this machine): `work/renders/hands/`, `work/scripts/hands/`.

**Later (unordered):** Nukatron options, the discovery quest and frame-as-body, clothing over the frame, the Tier slot, carry weight penalties, the Armageddon set, the equip-only-with-frame script, a Nuka-Girl helmet and the rest (`docs/roadmap.md`).

### Start here (new session)

1. Run context prep: `python3 ~/Repos/Rhodes/scripts/memory/memindex.py ~/Repos/fo4-assault-frame`; read the "Read now" docs, then this file, then **`docs/v0.9.md`** (the design and a log of every round, 5a to 5w) and **`docs/values.md`** (the numbers table the build reads).
2. **State of the branches.** `main` holds everything merged: the piece-based mod (PRs #10 to #14: frame, seven pieces, 83 models, kit table, names, the rider prototype, the probe). **Branch `feature/piece-values` is not merged** (pushed): the values pass (recipes, resistances and weights read from `docs/values.md`, `check_values.py`) plus the frame's radiation 500. **It is built (a test build with the riders on, in `~/Games/assault-build/Assault`) but NOT installed and not played.** What is installed in MO2 is the earlier test build (names and probe, before the values pass).
3. The owner tests in game and sends screenshots. The go-ahead line is "game is closed, go ahead and install". **Install ritual:** check Fallout4.exe is not running (`flatpak-spawn --host pgrep -fa 'Fallout4\.ex[e]'` from `~`), back up `mods/Assault` to `~/Games/assault-build/backup-installed-<time>/`, run `bash build/install-mo2.sh`, confirm `diff -rq -x meta.ini` is empty. Never install while the game runs (a hung game leaves the process alive: ask the owner to close it).

### What it is

- **The Assaultron Frame**: the Assaultron's own metal body as underarmor (slots 33 to 40; vanilla female body only). Paint only (18 robot colours). Base defenses: damage 10, energy 10 (= a base robot), **radiation 500 (a damaged Hazmat Suit's; the intact suit's 1000 is immunity), poison 25**. Built at the chemistry station (Armorer 1, `DLC01MQ01` stage 3000).
- **Seven pieces** over it, each its own item with an **Armor Model** slot (one workbench mod per robot-workbench kit that has that part): Assaultron Chest (41, the front plate), Left Arm 42, Right Arm 43, Left Leg 44, Right Leg 45, Back 56, Waist 57. Chest, arms and legs also have a Lining slot. The installed model's name prefixes the piece ("Voltaic Assaultron Left Arm"). A crafted piece starts with Factory installed; the waist starts empty (no factory waist exists; a mesh-less placeholder hung the game).
- **83 models**, `build/kits.py` is the table (one row per kit; a kit's row number is its id key: **append, never reorder**). Right arms carry the generated metal forearm (light up to Sinister, heavy from Savage up); every arm model has a trimmed first-person file. Fury Plate is the one kept custom mix.
- **Ids are derived** (layout in the `buildplugin.py` docstring; 0x880 to 0x8FF reserved for effects). **After a release ids and the points a model adds must never change** (saves drift).
- **The build reads `docs/values.md`** ("Every model"): DR, ER, RR, weight, value (blank = nothing added), materials, perks, robot unlock. `check_values.py` fails the build if the plugin differs. Every DR and ER there matches the robot parts' own enchantments (83 of 83). Weights are a proposal (the robot parts have none).

### The robot's rider system (prototype; `ASSAULT_RIDER_TEST=1`, off by default; a default build is riders-free)

How the robot does it (Alexandria `fo4-perks-and-damage`): every part adds points to shared values (`DLC01Bot_BleedDamage_AV` and so on) and one perk (`DLC01Bot_CommonArmorPerk`) applies one spell, a ladder of effects each gated by `GetValue(value) >= N`. Ours: each model that the robot gives an effect to adds the same points (`kits.RIDERS`) and carries the add-perk enchantment through its mod's Enchantments property (**not** the frame's built-in one: that is ignored, the frame has mod slots). **Measured with the probe** (new game, clean save): values add exactly; **bleed is about 1.5 damage a second per point for 3 seconds, only the highest rung applies, flat (does not scale with the weapon); radiation +20 at one point (ladder 20, 25, 30, 35: 2 to 4 points not yet run); bleed and radiation land together in one hit; poison is near worthless against resistant targets (left as is, the owner's call); Voltaic's energy bonus works on a gun and a swing (about +12% for a full set).** Stagger not measured. **Open:** whether to ship the riders in the real mod (they are test-only today).

**The probe** (`papyrus/Assault/RiderProbe.psc`, test build only; compile with `build/compile.sh Assault:RiderProbe`): `cgf "Assault:RiderProbe.Show"` shows the five values; `cgf "Assault:RiderProbe.Run" 12` takes whoever is fighting you, waits for your first hit and reports the damage in each following second. Setup that works: far from any settlement (settlers and Codsworth attack the target and spoil numbers), god mode `tgm`, place a target, swing **once**. **Targets:** a feral ghoul (`player.placeatme 0022B62D`) resists poison (150) and radiation (1000): bleed and energy only; a stunted Yao Guai (`player.placeatme 000295A0`) is a good brave melee target for poison and radiation; mole rats run away; a script-spawned target came out invisible. `HasMagicEffect` is true for every effect of the ladder spell: never use it to see which rungs are active.

### Testing the values pass (when the owner is ready)

The recipes now need the robot workbench's own unlocks and perks. For a test save, one per paste:

```
set co_DLC01Bot_Torso_Assaultron_Armor_Wasteland_Global to 1
```

```
set co_DLC01Bot_Torso_Assaultron_Armor_Construction_Global to 1
```

Armorer 1 to 4 by `player.addperk` ids `0004B254`, `0004B255`, `0004B256`, `001797EA` (Warmonger needs 4; Hydraulic, Merciless, Brutal and Barbaric need 3). Check: the Pip-Boy totals follow the table (a full Hydraulic outfit shows about 185 with the frame's 10; the frame's radiation reads 500); weights add up (Hydraulic 42 lb, Voltaic 27); a crafted piece costs its Factory recipe; each model lists with its own cost.

### Built 2026-12-06, not yet played (uncommitted on `feature/piece-values`)

Frame +2 Strength (played, works: STR shows 2). Then, in the next build: model descriptions are the robot's own text; frame recipe asks Science 1 + Armorer 1 + the legs and arm Assaultron globals (`co_DLC01Bot_Legs_Assaultron_Global`, `co_DLC01Bot_Arm_Assaultron_Global`; the DLC01MQ01 stage check is gone; the robot's own Limb recipes ask for exactly these); riders on by default (`ASSAULT_RIDER_TEST=0` builds without); **carry weight, melee damage and speed** per `kits.EXTRAS` (read from the robot parts' enchantments: carry +20 on Actuated/Voltaic chest, back, legs, +10 Hydraulic back, waist, legs, +20 storage; melee +5% on every Actuated, Voltaic and Hydraulic arm; speed +5 on the Actuated legs). **Owner decision: no carry penalty** (the robot's Wasteland plates took 20 a piece; survival base capacity is about 135). Played: carry (Pip-Boy 260 to 270 with a Hydraulic waist) and speed (`player.getav SpeedMult` 110 with both Actuated legs) work with actor values 0x2DC and 0x2DA. **The robot's melee value (0x2DE) does not work on the player** (no record, no console name, no change on the dummy): each arm now adds a hidden perk instead (`melee_records()`: a copy of Big Leagues' melee entry at x1.05, left and right separate, given by an add-perk enchantment; ids 0x890 to 0x895). **Played 2026-12-06:** the perk loads and `player.addperk FE0A7890` takes (our light-plugin ids are `FE0A7xxx` in the owner's order; the console cannot find our records by name), and with arms worn the Pip-Boy shows the baton's damage up. It did nothing for a Power Fist: Big Leagues' conditions name only WeaponTypeMelee1H and 2H, and unarmed weapons carry WeaponTypeUnarmed (`0005240E`). **Fixed (a third OR condition), installed and played: Power Fist 32 base, 33 with one arm, 35 with two, dummy hits agree.** 5% of a 16 damage baton hit is too small to see on the dummy: judge on a bigger weapon (Power Fist).

### Frame modules (played 2026-12-06: Tesla Coils and Radiation Coils both work; the robot's own enchantments act on a player, a yao guai nearly died standing next to the player; note creatures take radiation as health damage, `getav Rads` stays 0)

A new frame attach point "Module" (0x813) with Null, Tesla Coils and Radiation Coils (`chassis_records()`; ids 0x814 to 0x81F; Infiltration Systems is the fourth, reserved and not built). Tesla and Radiation use **the robot's own field enchantments** (`DLC01EnchBot_Cloak_EMP` / `_Radiation`, 20 per second in a radius of 20) as they are, with the robot torso mods' own recipes and perks (Tesla: Robotics Expert 2 and Science 1; Radiation: Robotics Expert 1). Vanilla's player-armor field generators use the same condition checks (function 0x121), so they should work for a player; if not, fall back to vanilla's `pa_mod_Lining_FieldGen_EMP_CloakEnchantment` (`00249D6B`, 20 a second, radius 10). Infiltration Systems (`stealth_ench()`, ids 0x817 and 0x896; 0.8's Chinese Stealth Suit field: Chameleon 50 while sneaking with AP above 1, drain 2 only while moving; recipe borrowed from the robot's Stealth Field) is installed, not yet played. The melee perks are now marked hidden (they showed as two blank rows in the perk list); built, not installed. Hacking, Lockpick and Recon Sensors wait until after 1.0 (owner).

### Rider tests (played 2026-12-06: radiation ladder confirmed, 20 at 1 point and 35 at 4 points, the same on a Power Fist and a baton; 2 and 3 points not run, the robot's own ladder; stagger not measured, one model has it)

Build: `ASSAULT_RIDER_TEST=1 bash build/build.sh` adds `Scripts/Assault/RiderProbe.pex` (compiled copy at `~/Games/papyrus/out/Assault/RiderProbe.pex`). Radiation points per model: chest Barbaric Toxic, left and right arm Merciless Toxic, back Merciless Toxic or Warmonger Toxic, one point each, so 1 to 4 points. Stagger: Hydraulic chest only (1 point). Setup: far from settlements, `tgm`, `player.placeatme 000295A0` (stunted yao guai), `cgf "Assault:RiderProbe.Show"` for the values, `cgf "Assault:RiderProbe.Run" 12` then swing once to measure each following second. Stagger needs a live enemy and many hits (a chance, not a certainty).

### Played in the clean profile (Assaultron Test, zip install), 2026-12-07

Works: the **MISC - ASSAULTRON ARMOR** tab with the frame and pieces; the frame recipe (Armorer 1, Science 1, the robot body cost); paint per piece (pink, white, yellow sets seen; "per arm color works"). Gotcha: the plugin must be **ticked in MO2's plugin pane** after the rename (MO2 lists it unticked); `bat assault_unlock` must follow. Still being checked by the owner: the Wasteland right arm (the generated forearm), first-person arms, module names on the frame. Screenshots: `work/renders/screenshots/` (git-ignored).

### PlayStation (open, 2026-12-07)

The owner plays on PlayStation and plans to test there after uploading. Console rules: external assets were barred on PlayStation from 2016 and, by several 2026 reports (Bethesda update notes for 1.45, a NoobFeed article, a Google summary citing Bethesda.net and r/FalloutMods; dates differ, the Reddit thread noted "mixed opinion"), are allowed now; storage 15 GB on PS5; no scripts and no sounds in our mod; zip is 5.5 MB. **Unconfirmed.** The firm check is to open `assaultron-armor.esp` in the Creation Kit on the Deck (our plugin is built by a script and has never been through the CK) and try an upload to Bethesda.net, which accepts or rejects the custom models. Also look at the in-game Creations menu for PlayStation armor mods with new models. Nexus is unaffected.

### PlayStation: uploaded (2026-12-07)

The Creation Kit loaded `assaultron-armor.esp` (via an MO2 executable) with only a slot warning: the back and waist pieces use body slots 56 and 57, which `HumanRace` leaves unnamed (24 harmless warnings). The CK builds console archives from **loose** files, so a temporary MO2 mod "assaultron-armor loose" (the built folders, no plugin) was needed; PlayStation archives packed fine; **the upload to Bethesda.net completed** (content "Assaultron Armor", PlayStation only), Content ID in `docs/releases/1.0.md`. **Published 2026-12-07; Bethesda reviews it first** (page URL in `docs/releases/1.0.md`). The process is written up in Alexandria `fo4-publishing-bethesda`. To do: find it in the PlayStation Creations menu, play it, and tell the assistant what it looks like; delete the generated console archives from MO2's overwrite folder and turn off or delete the temporary loose mod.

### Name (owner, 2026-12-07)

The mod is **assaultron-armor**: the plugin is `assaultron-armor.esp` (was `Assault.esp`; saves made with the old name will not load), its archives `assaultron-armor - Main.ba2` and `- Textures.ba2`, the zip `assaultron-armor-VERSION.zip`, the MO2 mod `assaultron-armor`. The dev install (`install-mo2.sh`) still goes to the MO2 mod folder `Assault` (loose files) and now writes `assaultron-armor.esp` there; the profile **Assaultron Test** (clean, own saves, cheat terminal, SKK dummy and fast start) uses the zip-extracted `assaultron-armor` mod instead. **The asset folders are renamed too** (so they cannot clash with another mod's generic "Assault" folder): `Meshes/assaultron-armor/Armor/`, `Materials/assaultron-armor/`, `Textures/assaultron-armor/`; the build scripts that name them are `build.sh`, `buildplugin.py` (`FRAME_GROUND`, the addon path), `writehydra.py`, `makeforearm.py`, `make1st.py`, `make_ground.py`, `check_build.py`, `package.py`. The old study scripts (`writelegs.py`, `writeframe.py`, `makeblack.py`, `makeshadow.py`) still say `Assault` and are not run. To check in game: the right forearm's metal (the recoloured material and texture under the new folder).

### Release packaging (2026-12-07, tested as a dry run)

`python3 -B build/package.py VERSION` (a release build first: `bash build/build.sh` with no `ASSAULT_RIDER_TEST`). It refuses on a Scripts folder (the probe), a plugin that is not ESL-flagged, a model the plugin names that is missing, a build file nothing names, or an unresolved `[check]` / `[TBD]` in `docs/release-notes-1.0.md`; packs `assaultron-armor - Main.ba2` (111 meshes and the material; 113 files) and `assaultron-armor - Textures.ba2` with BSArch under Proton, unpacks and compares both, and writes `work/releases/VERSION/assaultron-armor-VERSION.zip` with a readme made from the release notes (about 5.5 MB). `--dry-run` lets it run while marks remain. The sensor found three strays on its first run, now fixed in the build: Fury's arms (`writehydra.py`) and `AssaultPlateChest.nif` (the ground model's source, now deleted by `build.sh` after `make_ground.py`). Console unlock file: `build/console/assault_unlock.txt` (copy at the game folder, `bat assault_unlock`).

### Every arm has a hand (2026-12-07)

The game's Assaultron hand armor: Primal Plate 5, Sinister Plate (Wasteland 10, our Warmonger) 14, Hydraulic Frame 25 / 25, none (no factory, Actuated or Voltaic hand). Rule (owner): every arm has a hand, using the best lower one: so every arm that had none (Factory, Actuated, Voltaic, Grim, Cruel, Wicked, Sinister, Savage, Brutal, Barbaric, Merciless) takes **Primal's 5 damage resistance**, in `docs/values.md` (22 arm rows). The summary tables at the top of values.md still show the old per-piece numbers.

### Paint on every piece (installed 2026-12-07, not played)

0.9 had left paint on the frame alone. Each piece now carries `MA_PAINT` and the Paint attach point (`AP_PAINT`), so it lists the same 18 colors. Test: at the workbench, open a piece, pick a color; check the plating changes on that piece.

### Frame naming (installed 2026-12-07, not played)

The frame takes its module's name through the pieces' naming rule (`MODULE_PREFIX`, `all_prefixes()`; the frame has an INRD, each module adds a marker keyword; 29 rules) and the "Null" module is now "Default". Test: install each module, read the frame's name in the inventory and at the workbench.

### Stagger: PARKED (owner, 2026-12-07; "I have no idea what is going on")

State: the Hydraulic chest's stagger does not show on a clean save with the robot's own rung (15%): a fresh frame and a fresh Hydraulic chest, no staggers, 40 to 50 hits on a Protectron. What is known: (1) a Power Fist power attack staggers the Protectron; (2) casting our stagger spell on the target (`player.cast FE0A7897 <ref> Instant`, with the 100% build) staggers it, and on the player; (3) **our own chain** (`stagger_records()`: perk, hit spell with vanilla's legendary Staggering melee effect, ids 0x897 to 0x89A, switch `ASSAULT_STAGGER_OWN=1`, chance `ASSAULT_STAGGER_CHANCE`) staggered **every hit at 100%** with only the frame and the chest worn, and then not with other things worn (the owner suspected the Radiation Coils; unproven, and a later "clean save" test of the robot's rung at 15% showed none); (4) 15% is a low chance to judge by eye, so a **100% build with the robot's own rung** (not tried) would separate "the rung does not fire" from "bad luck". Next time: build the robot's rung at 100% (it needs a patched copy of the robot's spell, which we do not have yet) or keep our own chain and bisect the pieces one group at a time. Installed now: the robot's rung at 15%. Not blocking 1.0: only one model has it; the release notes can say it is unmeasured.

### Next, in order

0. **Review the 52 linings case by case (owner, 2026-12-06): some may be overpowered, move many off the pieces.** The ones that undercut the weight and carry decisions come first: Pocketed, Deep Pocketed (carry capacity), Lighter Build and Ultra-Light Build (weight and AP), also check Lead Lined (radiation), Dense and Padded (explosions), Pneumatic (stagger) and Asbestos (fire, energy). They are cloned vanilla mods in `lining_records()` / `LINING_SLOTS`.

1. **Install and play the values pass**, then commit and merge `feature/piece-values` when the owner says.
2. **BUILT, NOT PLAYED (2026-12-06, plugin-only build checked; uncommitted on `feature/piece-values`):** `body_records()` in `build/buildplugin.py` adds the Body attach point (0x810), mod association keyword (0x811) and the OMOD `AssaultBodyMod` (0x812, +2 Strength), installed by the frame's default template; the frame carries the keyword and the attach point. Test: `player.getav Strength` rises by 2 with the frame worn, not without. The rest of this item is the design it follows. **The frame's +2 Strength (owner, decided 2026-12-06: "+2 STR, radiation as a damaged hazmat suit, keep poison").** Radiation 500 is done; Strength is not. It needs a **default body mod** on the frame, as 0.8's "Hydraulic Systems" (`build/reference/buildplugin_pre0.9.py`, `chassis_records(systems=True)` and `omod_systems`): a new attach point keyword (kind 2, name "Body"), a mod association keyword on the frame, an OMOD with the property `p_pair(10, 0x2C2 (Strength), 2.0)` (the ActorValues property, proven by the rider values) and no loose mod so it cannot be removed, the frame's APPR gaining the attach point, and a default object template (OBTE / OBTS) installing it. Test: `player.getav Strength` rises by 2 with the frame worn and not without it.
3. **(d)** every "increases melee damage" on a robot part becomes a Strength bonus (the owner's lean): the arms of Actuated, Voltaic and Hydraulic carry "Fortify melee damage" of 5% to 10% a part; decide the mapping (about +1 Strength a part, or a total per kit) and put it in `docs/values.md`'s "Ours" column. **(e)** carry weight: the robot's Wasteland plates "reduce carrying capacity", frames and storage "increase" it; 0.8's rule was never a penalty. **(f)** anything else: the body mods of `docs/notes-naming-and-body-mods.md` (the owner's file; **it was committed by accident** by a broad `git add docs` in `9f289b3` and is in `main` since PR #14: harmless design notes, remove it if the owner prefers; **not yet folded into the spec**: Tesla and Radiation Coils, Emergency Protocols, Reactive Plates, a hacking or lockpick module, plain Stealth; healing aura and ally-only fields dropped; the machine-body rules and the survival rework are on hold), the Tier slot wish list (bottom of `docs/v0.9.md`), the resistance scale (the owner leans to a small body boost only; a Wasteland outfit has no energy resistance by the robot's design).
4. **Decide whether the riders ship** in the real mod (promote `ASSAULT_RIDER_TEST` to default; add the radiation ladder 2 to 4 and stagger to the measurements first).
5. A compatibility table and release notes when sharing (slots 56 and 57 vs Wearable Backpacks and Pouches; Alexandria `fo4-materials-and-models` has the slot survey and an unverified community convention); the 0.8 test logger is retired.

### Findings worth keeping (all in Alexandria `fo4-perks-and-damage`, `fo4-materials-and-models`, `fo4-power-armor`)

- The damage formula is flat: `(0.15 x damage / resistance) ^ 0.365`; doubling resistance cuts damage taken only about 22%. A full Hydraulic outfit (185) takes 33% of a 60-damage hit; the heaviest vanilla sets (about 246) take 30%.
- A built-in enchantment (EITM) on an item with mod slots is ignored; enchantments reach the player through a mod's Enchantments property. Values added by mods **drift in a save** if a plugin's numbers change while pieces are worn; a new game is exact.
- The Assaultron race has the perks `ImmuneToRadiation` and `ImmuneToPoison` (plain entry-point perks keyed on damage type, grantable to a player with the add-perk method); we decided **not** to grant immunity ("as vanilla as possible"). The Hazmat Suit is radiation 1000 (immune), the damaged one 500.
- Free body slots: 56 and 57 in the game, DLC, Creation Club and the installed mods; Wearable Backpacks and Pouches uses 54 to 57 (a bag on any of them). The Modular Military Backpack (CC) is believed to use 58 (its plugin is not on this Deck).
- Papyrus: a global function runs from the console with `cgf`; it can poll with `Utility.Wait`. Offline CK wiki at Alexandria `reference/fo4-ck-wiki`.

### Working with the owner (see Rhodes `refs/working-with-chris.md`)

- Terse, opinion first; **replies about one screen**; long material goes in a file. They test in game and send screenshots. **One change per round**; models first, then values, then abilities. A recommendation, not a survey.
- **Measure, do not guess**: read the game's own records first; say what has been run in game and what has not. They use their own words for models (named as the robot workbench names them).
- Ask before installing; Alexandria memory may be written without asking; `docs/decisions.md` needs approval ("log this").

### Open questions

- Radiation ladder at 2 to 4 points, stagger, and the riders' place in the shipped mod.
- The weight proposal, the frame's Strength mapping, melee damage as Strength, carry weight.
- Whether the recipes' dependence on the robot unlocks suits players who have not met the robot workbench yet (the frame itself needs `DLC01MQ01` stage 3000).
