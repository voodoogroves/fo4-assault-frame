# Handoff: fo4-assault

Updated: 2026-12-06, end of a long session, from VS Code on the Steam Deck. The 0.8 handoff is in git history (`git show 07884b4:docs/handoff.md`); 0.8's spec is `docs/tiers.md`; 0.8 is tagged `v0.8`.

Working name **FO4-Assault**. Repo `~/Repos/fo4-assault-frame` (all work lives here: `docs/` handoff and specs, `build/` scripts, `papyrus/` the probe, `work/` git-ignored for renders, proofs and throwaway scripts). Never commit game assets (Rhodes `docs/decisions.md`, 2026-11-24). Only the owner asks for commit, push and merge. **Never commit to `main`**: a typed branch, a PR, merge when asked (`gh` is `~/.local/bin/gh`, logged in).

## Start here (new session)

1. Run context prep: `python3 ~/Repos/Rhodes/scripts/memory/memindex.py ~/Repos/fo4-assault-frame`; read the "Read now" docs, then this file, then **`docs/v0.9.md`** (the design and a log of every round, 5a to 5w) and **`docs/values.md`** (the numbers table the build reads).
2. **State of the branches.** `main` holds everything merged: the piece-based mod (PRs #10 to #14: frame, seven pieces, 83 models, kit table, names, the rider prototype, the probe). **Branch `feature/piece-values` is not merged** (pushed): the values pass (recipes, resistances and weights read from `docs/values.md`, `check_values.py`) plus the frame's radiation 500. **It is built (a test build with the riders on, in `~/Games/assault-build/Assault`) but NOT installed and not played.** What is installed in MO2 is the earlier test build (names and probe, before the values pass).
3. The owner tests in game and sends screenshots. The go-ahead line is "game is closed, go ahead and install". **Install ritual:** check Fallout4.exe is not running (`flatpak-spawn --host pgrep -fa 'Fallout4\.ex[e]'` from `~`), back up `mods/Assault` to `~/Games/assault-build/backup-installed-<time>/`, run `bash build/install-mo2.sh`, confirm `diff -rq -x meta.ini` is empty. Never install while the game runs (a hung game leaves the process alive: ask the owner to close it).

## What it is

- **The Assaultron Frame**: the Assaultron's own metal body as underarmor (slots 33 to 40; vanilla female body only). Paint only (18 robot colours). Base defenses: damage 10, energy 10 (= a base robot), **radiation 500 (a damaged Hazmat Suit's; the intact suit's 1000 is immunity), poison 25**. Built at the chemistry station (Armorer 1, `DLC01MQ01` stage 3000).
- **Seven pieces** over it, each its own item with an **Armor Model** slot (one workbench mod per robot-workbench kit that has that part): Assaultron Chest (41, the front plate), Left Arm 42, Right Arm 43, Left Leg 44, Right Leg 45, Back 56, Waist 57. Chest, arms and legs also have a Lining slot. The installed model's name prefixes the piece ("Voltaic Assaultron Left Arm"). A crafted piece starts with Factory installed; the waist starts empty (no factory waist exists; a mesh-less placeholder hung the game).
- **83 models**, `build/kits.py` is the table (one row per kit; a kit's row number is its id key: **append, never reorder**). Right arms carry the generated metal forearm (light up to Sinister, heavy from Savage up); every arm model has a trimmed first-person file. Fury Plate is the one kept custom mix.
- **Ids are derived** (layout in the `buildplugin.py` docstring; 0x880 to 0x8FF reserved for effects). **After a release ids and the points a model adds must never change** (saves drift).
- **The build reads `docs/values.md`** ("Every model"): DR, ER, RR, weight, value (blank = nothing added), materials, perks, robot unlock. `check_values.py` fails the build if the plugin differs. Every DR and ER there matches the robot parts' own enchantments (83 of 83). Weights are a proposal (the robot parts have none).

## The robot's rider system (prototype; `ASSAULT_RIDER_TEST=1`, off by default; a default build is riders-free)

How the robot does it (Alexandria `fo4-perks-and-damage`): every part adds points to shared values (`DLC01Bot_BleedDamage_AV` and so on) and one perk (`DLC01Bot_CommonArmorPerk`) applies one spell, a ladder of effects each gated by `GetValue(value) >= N`. Ours: each model that the robot gives an effect to adds the same points (`kits.RIDERS`) and carries the add-perk enchantment through its mod's Enchantments property (**not** the frame's built-in one: that is ignored, the frame has mod slots). **Measured with the probe** (new game, clean save): values add exactly; **bleed is about 1.5 damage a second per point for 3 seconds, only the highest rung applies, flat (does not scale with the weapon); radiation +20 at one point (ladder 20, 25, 30, 35: 2 to 4 points not yet run); bleed and radiation land together in one hit; poison is near worthless against resistant targets (left as is, the owner's call); Voltaic's energy bonus works on a gun and a swing (about +12% for a full set).** Stagger not measured. **Open:** whether to ship the riders in the real mod (they are test-only today).

**The probe** (`papyrus/Assault/RiderProbe.psc`, test build only; compile with `build/compile.sh Assault:RiderProbe`): `cgf "Assault:RiderProbe.Show"` shows the five values; `cgf "Assault:RiderProbe.Run" 12` takes whoever is fighting you, waits for your first hit and reports the damage in each following second. Setup that works: far from any settlement (settlers and Codsworth attack the target and spoil numbers), god mode `tgm`, place a target, swing **once**. **Targets:** a feral ghoul (`player.placeatme 0022B62D`) resists poison (150) and radiation (1000): bleed and energy only; a stunted Yao Guai (`player.placeatme 000295A0`) is a good brave melee target for poison and radiation; mole rats run away; a script-spawned target came out invisible. `HasMagicEffect` is true for every effect of the ladder spell: never use it to see which rungs are active.

## Testing the values pass (when the owner is ready)

The recipes now need the robot workbench's own unlocks and perks. For a test save, one per paste:

```
set co_DLC01Bot_Torso_Assaultron_Armor_Wasteland_Global to 1
```

```
set co_DLC01Bot_Torso_Assaultron_Armor_Construction_Global to 1
```

Armorer 1 to 4 by `player.addperk` ids `0004B254`, `0004B255`, `0004B256`, `001797EA` (Warmonger needs 4; Hydraulic, Merciless, Brutal and Barbaric need 3). Check: the Pip-Boy totals follow the table (a full Hydraulic outfit shows about 185 with the frame's 10; the frame's radiation reads 500); weights add up (Hydraulic 42 lb, Voltaic 27); a crafted piece costs its Factory recipe; each model lists with its own cost.

## Next, in order

1. **Install and play the values pass**, then commit and merge `feature/piece-values` when the owner says.
2. **The frame's +2 Strength (owner, decided 2026-12-06: "+2 STR, radiation as a damaged hazmat suit, keep poison").** Radiation 500 is done; Strength is not. It needs a **default body mod** on the frame, as 0.8's "Hydraulic Systems" (`build/reference/buildplugin_pre0.9.py`, `chassis_records(systems=True)` and `omod_systems`): a new attach point keyword (kind 2, name "Body"), a mod association keyword on the frame, an OMOD with the property `p_pair(10, 0x2C2 (Strength), 2.0)` (the ActorValues property, proven by the rider values) and no loose mod so it cannot be removed, the frame's APPR gaining the attach point, and a default object template (OBTE / OBTS) installing it. Test: `player.getav Strength` rises by 2 with the frame worn and not without it.
3. **(d)** every "increases melee damage" on a robot part becomes a Strength bonus (the owner's lean): the arms of Actuated, Voltaic and Hydraulic carry "Fortify melee damage" of 5% to 10% a part; decide the mapping (about +1 Strength a part, or a total per kit) and put it in `docs/values.md`'s "Ours" column. **(e)** carry weight: the robot's Wasteland plates "reduce carrying capacity", frames and storage "increase" it; 0.8's rule was never a penalty. **(f)** anything else: the body mods of `docs/notes-naming-and-body-mods.md` (the owner's file; **it was committed by accident** by a broad `git add docs` in `9f289b3` and is in `main` since PR #14: harmless design notes, remove it if the owner prefers; **not yet folded into the spec**: Tesla and Radiation Coils, Emergency Protocols, Reactive Plates, a hacking or lockpick module, plain Stealth; healing aura and ally-only fields dropped; the machine-body rules and the survival rework are on hold), the Tier slot wish list (bottom of `docs/v0.9.md`), the resistance scale (the owner leans to a small body boost only; a Wasteland outfit has no energy resistance by the robot's design).
4. **Decide whether the riders ship** in the real mod (promote `ASSAULT_RIDER_TEST` to default; add the radiation ladder 2 to 4 and stagger to the measurements first).
5. A compatibility table and release notes when sharing (slots 56 and 57 vs Wearable Backpacks and Pouches; Alexandria `fo4-materials-and-models` has the slot survey and an unverified community convention); the 0.8 test logger is retired.

## Findings worth keeping (all in Alexandria `fo4-perks-and-damage`, `fo4-materials-and-models`, `fo4-power-armor`)

- The damage formula is flat: `(0.15 x damage / resistance) ^ 0.365`; doubling resistance cuts damage taken only about 22%. A full Hydraulic outfit (185) takes 33% of a 60-damage hit; the heaviest vanilla sets (about 246) take 30%.
- A built-in enchantment (EITM) on an item with mod slots is ignored; enchantments reach the player through a mod's Enchantments property. Values added by mods **drift in a save** if a plugin's numbers change while pieces are worn; a new game is exact.
- The Assaultron race has the perks `ImmuneToRadiation` and `ImmuneToPoison` (plain entry-point perks keyed on damage type, grantable to a player with the add-perk method); we decided **not** to grant immunity ("as vanilla as possible"). The Hazmat Suit is radiation 1000 (immune), the damaged one 500.
- Free body slots: 56 and 57 in the game, DLC, Creation Club and the installed mods; Wearable Backpacks and Pouches uses 54 to 57 (a bag on any of them). The Modular Military Backpack (CC) is believed to use 58 (its plugin is not on this Deck).
- Papyrus: a global function runs from the console with `cgf`; it can poll with `Utility.Wait`. Offline CK wiki at Alexandria `reference/fo4-ck-wiki`.

## Working with the owner (see Rhodes `refs/working-with-chris.md`)

- Terse, opinion first; **replies about one screen**; long material goes in a file. They test in game and send screenshots. **One change per round**; models first, then values, then abilities. A recommendation, not a survey.
- **Measure, do not guess**: read the game's own records first; say what has been run in game and what has not. They use their own words for models (named as the robot workbench names them).
- Ask before installing; Alexandria memory may be written without asking; `docs/decisions.md` needs approval ("log this").

## Open questions

- Radiation ladder at 2 to 4 points, stagger, and the riders' place in the shipped mod.
- The weight proposal, the frame's Strength mapping, melee damage as Strength, carry weight.
- Whether the recipes' dependence on the robot unlocks suits players who have not met the robot workbench yet (the frame itself needs `DLC01MQ01` stage 3000).
