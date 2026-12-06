# Handoff: fo4-assault

Updated: 2026-12-06, from VS Code on Steam Deck. Rewritten after the v0.9 piece-based build and the plugin cleanup; the naming round (5k, 5l in `docs/v0.9.md`) is built; 5l not yet played. The 0.8 handoff (whole-frame Armor options, riders, logger) is in git history (`git show 07884b4:docs/handoff.md`); 0.8's spec is `docs/tiers.md`; 0.8 is tagged `v0.8`.

Working name **FO4-Assault**. Repo `~/Repos/fo4-assault-frame` (all work lives here: `docs/` handoff and spec, `build/` scripts, `papyrus/` (the retired 0.8 test logger, unused), `work/` git-ignored for renders, proofs and throwaway scripts). Never commit game assets (`docs/decisions.md` in Rhodes, 2026-11-24). Only the owner asks for commit, push and merge. Never commit to `main`: work on `feature/v0.9-pieces`, PR, merge when asked.

## Start here (new session)

1. Run context prep (`python3 ~/Repos/Rhodes/scripts/memory/memindex.py ~/Repos/fo4-assault-frame`), read the "Read now" docs, then **`docs/v0.9.md`** (the design and the log of every round, 5a to 5j) and this file.
2. **State:** v0.9 is a **piece-based mod**, built and played piece by piece. Everything below is **played in game and verified by the owner**, except the cleanup round (5j), which is built and checked but waits for one in-game pass (see "Install state").
3. The owner tests and sends screenshots; say "game is closed, go ahead and install" to them as the go-ahead line.

## What it is

- **The Assault Frame**: the Assaultron's own metal body as underarmor (slots 33 to 40, vanilla female body only). Paint only (18 robot-workbench colours), plus some poison and radiation resistance and base defenses (damage 10, energy 10, radiation 60, poison 25). Built at the chemistry station once the robot workbench is craftable (`DLC01MQ01` stage 3000) and Armorer 1.
- **Seven pieces**, each its own armor item over it, each with an **Armor Model** slot (one workbench mod per robot-workbench kit that has that part, **named as the robot workbench names it** minus the side, the piece and the filler words; a crafted piece starts with Factory installed; pieces are named plainly (Assaultron Left Arm, Assaultron Back, ...) with the installed model's name as a prefix, "Voltaic Assaultron Left Arm"; bracketed names were tried and dropped, see 5k and 5l): Chest (front plate, slot 41), Left Arm 42, Right Arm 43, Left Leg 44, Right Leg 45, **Back 56**, **Waist 57** (56 and 57 are free in the game, DLC, Creation Club and the installed mods; only Wearable Backpacks and Pouches uses them; a compatibility table goes in when we share). Chest, arms and legs also have their own **Lining** slot (vanilla's metal armor linings, cloned at build time). Back and waist have none yet.
- **83 models**: chest 13, each arm 15, each leg 10, back 16, waist 4. A crafted piece starts with Factory installed, except the waist, which starts empty (no plain factory waist exists; a mesh-less placeholder addon misbehaved in game). The table is **`build/kits.py`** (one row per kit; a kit's row number is its id key: append at the end, never reorder). Kits: Factory Armor, Actuated Frame, Voltaic Frame, Hydraulic Frame, Primal Plate, Grim, Cruel Spiked, Wicked, Sinister, Savage, Brutal, Barbaric, Merciless, **Fury Plate** (the owner's one kept mix: Merciless arm with the Grim shoulder cap; the Barbaric back pulled in), Warmonger, Factory Storage and Warmonger storage (pouches).
- **Right arms** carry the generated metal forearm so they do not look bare: light up to Sinister (05), heavy from Savage (06) up (`CUFF_BY_KIT`, `writehydra.py`). Every arm model has a trimmed first-person file (`make1st.py`); the build fails if one is missing (`check_build.py`).
- **Placeholders**: every recipe is one steel (the console lists only about 8 lines); no DR, weight or built-in effects on the pieces yet (the owner: "models first, abilities later").

## Ids (cleaned up 2026-12-06; fresh start, no 0.8 saves)

Derived, never counted: see the layout in the `buildplugin.py` docstring. Piece p's block is `0xD00 + 0x50 * p` (ARMO +0, attach point +1, model keyword +2, piece recipe +3, model mods +0x08+k, loose mods +0x20+k, recipes +0x38+k); piece addons `0x900 + 0x20 * p + k`; frame 800 to 80E; paints 830 and 850; linings A00, B00, C00; `0x880..0x8FF` reserved for effects; `0xF30..0xFFF` free. A piece holds 24 kits. **After the first release ids can never change** (saves hold them), so this layout is the one to keep. Group numbers in the model mods are `k + 1` and so have gaps (a kit a piece lacks leaves one): tested in game only after the cleanup install (see below).

## Install state

The MO2 mod holds the round before the cleanup (storage parts, 150 models). The cleanup build (`~/Games/assault-build/Assault`: 116 models, 562 records) is **built, not installed**. Checks it passed: all 116 models are byte-identical to the installed, verified ones; the ground model, forearm material and texture are identical; `work/scripts/compare_plugins.py` shows every piece mod, loose mod, recipe, addon, paint and lining carries the same content as before (only ids and EDIDs differ); `work/scripts/check_plugin.py` shows ids unique, every reference resolves, every model mod installs the model its name says. **To test**: "game is closed, go ahead and install", then craft a few pieces, install several models (including kits that skip a piece, e.g. Grim on the chest has none, Savage on the back), swap them, check the workbench lists, wear all seven together. Expect nothing visibly different.

## Build and install

```
cd ~/Repos/fo4-assault-frame/build
bash build.sh            # extracts from the installed game, writes models, first-person arms, the ground model and the plugin, then check_build.py (about a minute)
bash install-mo2.sh      # game CLOSED: clean install into MO2's mod "Assault"; refuses if Fallout4.exe runs
```
- One build at a time, `ulimit -v 6000000`, a `timeout`. **Install ritual:** the owner says "game is closed, go ahead and install" (or "build", meaning build and install). Check the game is not running (`flatpak-spawn --host pgrep -fa 'Fallout4\.ex[e]'` from `~`), copy `mods/Assault` to `~/Games/assault-build/backup-installed-<time>/`, run the installer, confirm `diff -rq -x meta.ini` is empty and count the models.
- **`gh` is `~/.local/bin/gh`** (not on PATH, logged in): commit on the working branch, push, `gh pr create`, `gh pr merge <n> --merge` only when asked.
- Pictures and proofs go in `work/renders/<topic>/` and `work/proofs/`; throwaway scripts in `work/scripts/` (`compare_plugins.py`, `check_plugin.py`). Game-derived: never commit.
- Console ids are not the file ids (light plugin): `help "Assault Left Arm" 4 ARMO` and the like; recipes mean the console is rarely needed.

## Scripts (`build/`)

`kits.py` (the model table), `buildplugin.py` (the plugin), `check_build.py` (fails the build on a missing model or first-person file), `writebody.py` (the body and factory plates), `writehydra.py` (one run per kit: models and the forearm), `make1st.py`, `makeforearm.py`, `make_ground.py`, `hydraplace.py` and `fitlib.py` / `writeframe.py` / `writelegs.py` (libraries; **`hydraplace` takes each shape's own skin data**, which the storage parts need), `compile.sh` (Papyrus; unused now). `reference/buildplugin_pre0.9.py` is the 0.8 plugin builder, **not run**: the 0.8 Armor options, hit effects (own perks and spells that fixed the rider crowding), the Voltaic energy and EMP, Infiltrator's stealth and the effect cloning from vanilla legendary mods all live there, for mining when per-model effects are designed. Several older tools in `build/` (renderers, mockups, `armturn.py`, `makecuff.py`) are unused by the build.

## The robot's rider system (prototype, merged 2026-12-06, off by default)

`ASSAULT_RIDER_TEST=1 bash build.sh` builds the **riders**: each model that the robot gives an effect to adds the robot's own points to its shared values (`kits.RIDERS`, read from the parts' descriptions: bleed +1, poison +1, radiation +1, stagger +1, Voltaic energy +2), and carries an enchantment that adds the robot's own common perk and energy perk. **Played in game:** in a new game the values add exactly (six Voltaic read 12; four Cruel Spiked plus two Warmonger legs read 6 bleed), Voltaic's energy bonus shows (29 on the dummy at 10 points, a gun and a swing), poison shows on melee, bleed is present. **The perk reaches the player only through a model mod's Enchantments property**, not the frame's built-in one. A default build is unchanged and byte-identical to the installed plugin. **Not yet tested:** drift from swapping a model on a worn piece; bleed rung growth at known counts; several effects in one hit; stagger on a live enemy. **Never change the points a model adds after a release** (a save drifts; see 5p). The 0.8 test logger is retired (`papyrus/`); a new one that shows the five values and the effects on a target would help the damage-over-time tuning, since the dummy cannot show scale.

**The probe** (`papyrus/Assault/RiderProbe.psc`, test build only): `cgf "Assault:RiderProbe.Run" 12` spawns a still target, waits for your first hit and reports the hit and the damage in each following second; `cgf "Assault:RiderProbe.Show"` shows the five rider values. Names: the frame is "Assaultron Frame" and pieces are "Assaultron Left Arm" and so on, prefixed by the installed model ("Voltaic Assaultron Left Arm").

## Next, in order

1. **Install and play the cleanup build** (above), then commit it. Open a PR for `feature/v0.9-pieces` when the owner asks: it is large (about ten commits).
2. **Compatibility table and notes** for sharing (slots 56 and 57 vs backpack mods; Alexandria `fo4-materials-and-models` has the slot survey and the unverified community convention).
3. **Values and effects per model**: `docs/values.md` is the starting table (the robot workbench's own numbers, recipes, gates; the owner edits it, its last section lists the open questions); then the build reads it (DR, ER, RR, weight, built-in effects, real recipes and perk gates). Talked through piece by piece. Constraints from 0.8: several hit perks on one item apply only one rider per hit (across several pieces untested), so riders probably live on one piece (the right arm); a body-mods note from the owner is in `docs/notes-naming-and-body-mods.md` (untracked; **not yet folded into the spec**: model-prefixed naming, "Arm (left)" style names, body mods). The Strength boost for the base frame (an Assaultron from the robot workbench starts at Strength 12) is open.
4. **Wish list** (bottom of `docs/v0.9.md`): a Tier slot (hardened / advanced) on every piece, for the Infiltrator.
5. Left out on purpose: heads and hands; leg falling-damage lining (a Hydraulic leg effect or lining, later); a script that makes pieces equip only with the frame; a discovery quest and clothing (`docs/post-v0.8.md`).

## Working with the owner (see `refs/working-with-chris.md`)

- Terse, opinion first; **replies about one screen**; long material goes in a file. They test in game and send screenshots. **One change per round**; build several options when unsure; a recommendation, not a survey.
- **Measure, do not guess**; read the game's own records first. Say what a render cannot show and what has not been run in game.
- Ask before installing; Alexandria memory may be written without asking; `docs/decisions.md` needs approval ("log this").
- Models only until the owner says otherwise; every model is named as the robot workbench names it (not the old aggregate names).
