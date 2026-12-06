# Handoff: fo4-assault

Updated: 2026-12-05 (rough-frame rebalance, see the 2026-12-05 block below; the tier table and rider text further down are partly older). Earlier: 2026-12-04 (night), from VS Code on Steam Deck. Rewritten after the **first in-game test of the table-driven build** (the test logger worked; riders fixed; Voltaic verified). Every Armor option in `docs/tiers.md` is built into the plugin, with its own on-hit effects, a first-person arm rule, a workbench picture and a test logger. The earlier handoffs are in git history; snapshots of the mod are in `~/Games/assault-build/snapshots/` and every install is backed up in `~/Games/assault-build/backup-installed-<time>/`.

Working name **FO4-Assault**. Repo: `~/Repos/fo4-assault-frame` (everything lives here since 2026-12-04: `docs/` the handoff and spec, `build/` the scripts, `papyrus/`, and `work/`, which is git-ignored, for renders and proofs; Rhodes holds only cross-project things). Never commit game assets (`docs/decisions.md`, 2026-11-24). Only the owner asks for commit, push and merge; they have asked each time this session. Never commit to `main`: work on `dev`, PR, merge when asked.

## Start here (new session)

1. Run context prep for the project (`python3 ~/Repos/Rhodes/scripts/memory/memindex.py ~/Repos/fo4-assault-frame`), read the "Read now" docs, then this file and `docs/tiers.md`.
2. **State: v0.8, locked 2026-12-04 (tag `v0.8`, playable, no quest to start).** The installed mod equals the latest build (`diff -rq ~/Games/assault-build/Assault ~/Games/mo2-lint/mo2-fallout4-steam/mods/Assault` is empty). **Played in game and verified:** the base frame recipe (hidden until `DLC01MQ01` stage 3000 is done, then shown with Armorer 1 and the right cost; a craft gave the bare frame with its lining slots); every Armor option's equip popup (riders, STR / END, DR / ER / RR match the table); bleed and poison riders, including options with both; Fortifying at +1 and Merciless at +2; Voltaic's energy bonus (a pistol did 26 on the SKK dummy in Actuated, 29 in Voltaic) and EMP field; Infiltrator's stealth; Hydraulic's jump. **Ranged attacks carry no riders, by design.** The old bound frames and their recipes are gone (only model addons stay). Everything is merged to `main`; the lessons are in Alexandria `fo4-modular-armor-mods`. **Versions and releases are separate** (`docs/decisions.md`, 2026-12-05): `v0.8` is our own tag; nothing has gone to Nexus or Creation Club, so there is no release record yet. A release to a channel gets `docs/releases/<channel>-<version>.md` (build commit, rebuild command, game and DLC versions, SHA-256 of the files, upload URL and date, changelog); its zip is built with `ASSAULT_TEST_LOG=0 bash build/build.sh` and kept in the ignored `work/releases/<version>/`. Release prep: the owner wants the plugin cleaned first, and a logging build kept for ongoing work (the logger is a build switch, on by default).
3. The owner will test and send screenshots. Give them a go-ahead line to say: "game is closed, go ahead and install". The logger gives them OK popups to screenshot (worn option on equip; seen / not seen when a fight ends).

## START HERE, next session: v0.9 is a piece-based design (2026-12-05, late)

**Read `docs/v0.9.md` first**: the design, what the prototype proved, the first-person rule, the plan and the open questions. Version 0.8 is frozen at the `v0.8` tag; everything below this block describes 0.8 plus the rebalance that landed in PRs #7 and #8 (on `main`).

- **Direction (owner):** the frame becomes the body / underarmor (slots 33 to 40); every piece (chest, both arms, both legs) is its own item in 41 to 45 with a style slot; the whole-frame Armor option is retired; every piece of every kit is made, including ones skipped before; heads and hands stay the player's; each piece has a built-in effect; new arms must have a trimmed first-person model; an equip-only-with-the-frame script comes later.
- **Branch:** `feature/right-arm-prototype` holds the proven Right Arm prototype behind the build switch `ASSAULT_PIECE_TEST=1` (off by default, so a normal build is the 0.8 mod). `main` is the 0.8 state plus the rebalance.
- **Install state:** the prototype build is **installed in MO2 right now**. To go back to the normal mod: `bash build/build.sh` (no switch) then `bash build/install-mo2.sh` with the game closed. Backups are in `~/Games/assault-build/backup-installed-*`. To rebuild the prototype: `ASSAULT_PIECE_TEST=1 bash build/build.sh`. Prototype console items (last three digits): the arm E00, styles E20 / E21 / E22 (`help "Assault Right Arm" 4 ARMO`, `help "Right Arm Style" 4 MISC`).
- **Findings to keep** (also in Alexandria `fo4-modular-armor-mods`): group 0 is always drawn; a piece lists at the workbench only if its style mods have a recipe; the first-person model needs `MOD4` / `MOD5` on the addon; the robot body needs its own first-person model.
- **Untested and shaping the effects:** on-hit riders probably crowd across several worn pieces (0.8 found it on one item). Proposal: riders on the right arm only, passive effects on every other piece.
- **First task:** the piece audit (which models exist against the robot kit table in `docs/v0.9.md`), then the frame change and a style table for all five pieces.
- **Owner's rules for 0.9:** heads and hands stay as they are (so guns work); DR and effects are no longer balanced as a whole frame, the player combines pieces; talk through each piece's effect with them; one change per round; they say "game is closed, go ahead and install" before any install.

## 2026-12-05 session: what changed (all built, installed and played; the spec in `docs/tiers.md` matches)

- **One hit perk per frame:** a second perk on the same item crowded the first out in game. Every effect on a frame shares one perk, so a frame is **melee-only** (bleed can be in it) or **any-weapon** (fire, poison, stagger only; they refresh, bleed stacks). Melee: Grim (poison), Merciless (bleed + Kneecapper, the script's 20%), Fury (bleed + poison + fire). Any weapon: Devil (fire, plus burn attackers), Warmonger (fire + Staggering, the vanilla chances, looked right, automatic-weapon scaling not confirmed). Devil lost bleed and poison; Warmonger lost bleed and gained Titan's. Fortifying is +2 Strength and Endurance on Merciless, Fury and Warmonger.
- **DR / weight now:** Grim 60 / 28 lb, Devil 75 / 32, Merciless 90 / 36, Fury 140 / 45, Warmonger 170 / 53, Voltaic 155 / 195 at 32 lb, Hydraulic 200 at 40 lb; Armored 71 / 18, Actuated 120 / 20, Invader 100 / 18, Infiltrator 145 / 18. (The table below this block still shows the 2026-12-04 numbers where they differ.)
- **Frame name:** a naming rule (`AssaultFrameNaming`, `03000D70`) puts the Armor option in front: "Fury Assault Frame". Prefix only; a suffix is not possible.
- **Slot order** in the workbench list (linings, Armor, Paint) is odd; reversing the slot list scrambled it, so it is back to the original. The game's rule for the order is unknown.
- **Logger** now tallies fire and crippled legs (kneecap); stagger is not tracked; a crippled leg from a pistol can read as a false kneecap.
- New ids: any-weapon fire `D30`, poison `D38` (unused), bleed + poison + fire `D50`, bleed + kneecap `D58`, fire + stagger **`D68`** (the logger keeps `D60` / `D61`); perk = chain id + 1.
- **First person, fixed and verified in game (2026-12-05):** the `_1st` files were never used, because the arm and body addons had no first-person model fields. Now `MOD4` / `MOD5` (male / female first person, as vanilla's arm addons) name them: the rough and Voltaic arm addons (`FIRST_PERSON` in `buildplugin.py`) and every body addon (`AssaultChassis_1st.nif`, forearms only). The shared robot body was the cause of the big left slab while sneaking or with the Pip-Boy up, on every frame. Warmonger's and Voltaic's camera is clean. **Not covered:** Actuated, Hydraulic and the factory-plate arms have no trimmed first-person file (they looked fine once the body was fixed); the old arm-turn test frame points at a missing `_1st`.
- **Open:** Warmonger's stagger by weapon type (axe against an automatic); Warmonger's offense is the thinnest of the tier 3 rough frames; Hydraulic / Voltaic weights unplayed at 40 / 32; Nukatron; release prep.

## What it is: ONE frame, everything is a mod

**`Assault Frame`** (ARMO file id `03000920`, plugin edid `AssaultFrameModular`): the Assaultron's own metal body as underarmor, a bound item (slots 33 to 45), vanilla female body only. The owner gets it by console. Everything else is a mod at the armor workbench:

| Slot | What it holds |
|---|---|
| **Armor** | 12 options (tiers below). Each swaps the whole visible frame (`AddonIndex` group) and adds DR / ER / RR, weight, value, effects and a recipe with two perk gates |
| **Paint** | the 18 free robot-workbench colours |
| **Chest, Left Arm, Right Arm, Left Leg, Right Leg Lining** | 52 options cloned at build time from vanilla's METAL armor linings (utility, not armor) |

**The frame itself carries** (owner: "assume the poison resist is on the FRAME"): 10 / 10 / **60** (damage / energy / radiation) and **25 poison resistance**. Every option's DR / ER / RR in the table is the **total**; the plugin subtracts the frame's 10 / 10 / 60.

**Loose mods:** every option has a `miscmod_` item; removing a mod returns it and reinstalling costs nothing.

**Console ids are not the file ids** (light plugin): `FE` + load-order number (three digits, changes) + the **last three digits** of the file id. `help "Assault Frame" 4 ARMO`, then `player.additem <id> 1`. The ARMO ending `920` is the modular one. Give the owner the last three digits only.

**Ghouls for testing:** `player.placeatme 0022B62D 5` (leveled feral ghouls, no legendaries), or in game with the logger: `cgf "Assault:RiderLog.SpawnGhouls" 5`.

## The spec: `docs/tiers.md` is the source of truth (the owner edits it OFF the Deck)

One table, **"The spec"**: every option with look, role, lean, DR / ER / RR, effects, carry weight, gate (two perks and the level they imply), materials, include, status. Below it: a robot-workbench reference table, the sources (per-piece numbers, the robot's "magical" effects), the vanilla effect menu and the notes (calibration, tuning decisions, dropped options). **The plugin's `OPTIONS` tuple in `buildplugin.py` is written from this table by hand: change both together.** Tiers as built (level = the perk gate, Automatron starts at about 15 so gates under 15 mean "at once"):

| Tier | Option | DR / ER / RR | Gate (level) | Effects (poison resistance is on the frame) |
|---|---|---|---|---|
| 0 | Unarmored | 10 / 10 / 60 | free | console item, separate bound frame `910` |
| 1 | Armored | 71 / 71 / 60 | Armorer 1 + Science 1 | Bolstering, Troubleshooter's |
| 1 | Grim (was Raider) | 54 / 54 / 60 | Armorer 1 + Blacksmith 1 | poison on melee hit, Hunter's; +14 lb |
| 2 | Devil | 63 / 63 / 60 | Armorer 2 + Blacksmith 2 (16) | bleed + poison on melee, Assassin's, Cunning; +21 lb |
| 2 | Invader | 100 / 100 / 75 | Armorer 2 + Science 2 (17) | Chameleon, Cunning, Cloaking |
| 2 | Actuated | 120 / 120 / 75 | Armorer 2 + Robotics Expert 2 (19) | Sprinter's, Fortifying |
| 2 | Merciless | 100 / 100 / 60 | Armorer 3 + Blacksmith 2 (25) | bleed, Fortifying at +2 STR / END, Titan's; +21 lb |
| 3 | Voltaic | 155 / 195 / 90 | Armorer 3 + Science 3 (28) | +10% energy damage on every attack, EMP field, Powered, Sharp, VATS Enhanced |
| 3 | Fury | 150 / 150 / 75 | Armorer 3 + Blacksmith 3 (29) | bleed + poison, Fortifying, Sprinter's, Powered; +35 lb |
| 3 | Hydraulic | 200 / 200 / 75 | Armorer 4 + Robotics Expert 2 (39) | Strength +2, Endurance +2, higher jumps, no falling damage |
| 3 | Infiltrator | 145 / 145 / 75 | Armorer 4 + Science 3 (39) | the Chinese suit's stealth (own enchantment), Powered, Sprinter's, Cunning |
| 3 | Warmonger | 170 / 170 / 90 | Armorer 4 + Blacksmith 3 (39) | bleed on melee, Fortifying, Punishing, Duelist's, burns attackers; +35 lb |

**Dropped:** Gorgon (too like Fury; its legs live on in Fury, its slot is reserved), Primal (no option; its waist plate is on every rough frame and its flat back and left arm are in Devil). Their old bound frames are still in the plugin.

**Rules the owner set:** carry weight is **frame weight per piece, never a carry penalty** (+2 / +3 / +5 lb a piece for tier 1 / 2 / 3 rough frames, seven pieces); effects budget about 1 to 2 / 3 / 5 by tier; DR varies inside a tier (bleed earns armour); gates are two perks (Armorer plus one of Science / Blacksmith / Robotics Expert); materials come from the robot recipes for the same pieces and rise with tier (Armored 42, Actuated 66 etc.); **the on-hit riders stay melee-only** (the owner chose a ranged-friendly extra effect on a frame over ranged riders); calibration targets are Ballistic Weave 110 + five heavy shadowed 221, heavy polymer 246, light shadowed 169 (Hydraulic 200 is "very right").

**Waist plate:** every rough frame (Warmonger, Merciless, Fury, Devil, Grim) wears Primal's waist plate (the only Wasteland waist piece the robot has).

## How the build makes it

- **Effects cloned from vanilla legendary armor mods** (`EFFECTS`, `vanilla_effects()`): the enchantment, effect keyword and actor-value properties are copied from the OMOD (generic "is legendary" keywords dropped): Bolstering, Sprinter's, Fortifying, Cunning, Sharp, Powered, VATS Enhanced, Chameleon, Duelist's, Punishing, Troubleshooter's, Hunter's, Assassin's, Titan's, plus Far Harbor's Cloaking, burn and freeze attackers (`DLCCoast.esm`, our second master).
- **Own on-hit effects, no script** (`own_effect_records()`, ids from `03000D00`): bleed, poison, and **one combined perk and spell for an option with several** (`HIT_COMBOS`: bleed + poison, id `D20`). **The game applied only one of several separate hit perks per hit** (in game: Devil showed poison, never bleed), so riders share one perk and spell. **Radiation is dropped from every option** (seen in one fight of six, too short to confirm; Fury and Warmonger took Fortifying, Merciless took it at +2 via `EFFECT_SCALE`); its chain `D10`-`D13` stays in the plugin, unused, so the ids after it keep their place. A constant enchantment adds a hidden perk; the perk applies a spell on a hit (perk entry 51, "apply combat hit spell") **only when the weapon is 1H, 2H or unarmed** (three `HasKeyword` conditions joined by OR, type byte 1); the spell holds the effect entries of a vanilla weapon enchantment (bleed `EnchWeapModBleed`, poison `ench_mod_LegendaryWeapon_DamagePoison`, radiation `dtRadiationEnchDeathclaw`). The method was proven in PAX (the bladed arm, in game).
- **Voltaic's energy** *(in game)*: reuses the **robot's own perk** (`DLCRobot.esm` `DLC01Bot_EnergyDamagePerk`, local `001291`) through our own add-perk enchantment, and sets the robot's value (`DLC01Bot_EnergyDamage_AV`, `001292`) to 10 on the option (the perk reads 1% a point: +10% of each hit as energy damage, melee and ranged; the owner said it boosts ranged on robots). **The EMP field** is vanilla's `mod_Lining_FieldGen_EMP_CloakEnchantment_4` (`000BA46C`): the same effect Nuka-World's Overboss torso carries (energy damage 4 a second nearby), without a fourth master.
- **Infiltrator's stealth** (`STEALTH_ENCH`): one constant enchantment: Chameleon 50 (`000976E0`) while sneaking and AP above 1 (conditions 286 and 14), plus a 2-point AP drain (`0003E060`) only while sneaking and moving (conditions 25 and 286). Written from the Chinese Stealth suit's spell, no script, no CC dependency.
- **Ground and workbench picture** (`make_ground.py`): the workbench hologram is the item's ground model, so the frame uses `Meshes/Assault/AssaultFrameGO.nif`: a **static** copy (20-byte vertices) of the chassis (without the wetsuit sleeves and collar) and the five factory plates, in the shell of the wetsuit's own ground model (collision, shader, texture layout), scaled 0.22 and lifted 6, with the factory rear plate's antenna triangles removed (they skewed the centre). Every mod shows the same picture (the preview comes from the item).
- **First-person arms** (`make1st.py`): the game shows an armor's arm model at the camera and uses `<name>_1st.nif` beside the model if present. Rule: keep only parts skinned mostly to the forearm or hand (via Rhodes `scripts/nif/trimparts.py`), for Voltaic, Warmonger (Rough10), Merciless (Rough09), Grim (Raider), Fury, Devil, Gorgon; Hydraulic and Actuated untouched. A left arm (all upper arm) becomes one tiny part.
- **Marker keywords** (`03000D40` + option index): one per option so a script can name the worn option.
- **Test logger** (`papyrus/Assault/RiderLog.psc`, `build/compile.sh Assault:RiderLog`, built in unless `ASSAULT_TEST_LOG=0`): an `ActiveMagicEffect` on every option (the Medic Pump effect's data with our script, as PAX). On equip: an OK popup with frame worn, option (from the markers), riders present, the energy value, fields and STR / END / PER / AGI. While fighting it watches `GetAllCombatTargets()` and tallies bleed / poison / radiation effects; **when the fight ends an OK popup says seen / not seen against what the option should do**. Debug.Trace also writes lines (only if script logging is on in the ini). Limits: base Papyrus cannot list worn items or read the console target (needs F4SE); radiation may be too brief to see; hits on you (burn, freeze, Punishing, Cloaking) are not covered; **none of it has run in game yet**.
- Plugin ids (light plugin, `0x800` to `0xFFF`): ARMO `920`, keywords `921` to `927`, Armor OMODs `930`, recipes `950`, lining OMODs `A00`, loose mods `B00` / `B10`, lining recipes `C00`, own effects `D00` (bleed `D00` to `D03`, poison `D08` to `D0B`, radiation `D10` to `D13` unused, energy `D18` to `D1B`, bleed + poison `D20` to `D23`, stealth `D28`), option markers `D40`, logger `D60` / `D61`. Masters: `Fallout4.esm`, `DLCCoast.esm`, `DLCRobot.esm`. **Do not reorder `OPTIONS`** (saves hold the ids; Gorgon is skipped by `DROPPED` but keeps its slot).

## Build and install

```
cd ~/Repos/fo4-assault-frame/build
bash build.sh            # extracts from the installed game; writes models, first-person arms, the ground model, the plugin, the forearm material; copies the compiled logger (a few minutes)
bash install-mo2.sh      # game CLOSED: clean install into MO2's mod "Assault"; refuses if Fallout4.exe runs
bash compile.sh Assault:RiderLog   # Papyrus (Proton's Wine); the build copies ~/Games/papyrus/out/Assault/RiderLog.pex
```
- One build at a time, `ulimit -v 6000000`, a `timeout`. The installer's check once refused right after the game closed (it was still shutting down): wait a moment and rerun. `flatpak-spawn --host pgrep -fa 'Fallout4\.ex[e]'` from `~` (not from a missing directory).
- **Install ritual:** the owner says "game is closed, go ahead and install" (they have also said "build it", meaning build and install). Check the game is not running, copy `mods/Assault` to `~/Games/assault-build/backup-installed-<time>/`, run the installer, confirm `diff -rq` is empty and the model count. Never install while the game runs.
- **`gh` is `~/.local/bin/gh`** (not on PATH, logged in): `git add` the project files, commit on `dev`, push, `gh pr create`, `gh pr merge <n> --merge` only when the owner says merge.
- Pictures and proofs go in `~/Repos/fo4-assault-frame/work/renders/<topic>/` (git-ignored, never `~/Downloads`); give the full path when showing one. Throwaway experiment scripts go in `work/scripts/`. Game-derived: never commit (models, plugin, strings).

## Scripts (`build/`)

**Run by `build.sh`:** `writebody.py`, `writehydra.py` (all frame models: construction tiers, Wasteland tiers, kits; the forearm piece; the Voltaic glow; the waist plate on every rough frame), `buildplugin.py`, `makeforearm.py`, `make_ground.py`, `make1st.py`. **Tools:** `compile.sh`, `renderframe.py`, `renderpart.py`, `rendertiers.py`, `rendercatalog.py`, `renderfront.py`, `renderstorage.py`, `measurecatalog.py`, `makecuff.py` (shelved). Libraries: `hydraplace.py`, `fitlib.py`, `writeframe.py`.

## Unverified (say so; do not claim in game)

- The owner is **not worried about the static effects copied from vanilla legendaries** (Far Harbor Cloaking, burn and freeze; Assassin's, Titan's, Hunter's, Troubleshooter's; Sharp, Powered, VATS Enhanced): they are vanilla's own records, left untested on purpose.
- The recipes' perk gates and materials; Hydraulic's weight (28 lb); tier 1 and 2 against vanilla armor.
- First-person arms after the `make1st.py` rule (Voltaic's wires, Warmonger's power attacks, Grim's block, Merciless' swing were the complaints); the workbench picture's position (lifted by 6).
- Paint on the rough frames' plating and the forearm's base plate; male characters; clipping with capes and backpacks behind the wide backs; the dropped item's physics.

## Next, in order

1. Remaining table items: Infiltrator's materials (a Voltaic-sized stand-in), the carry-weight column for non-rough frames, Hydraulic's weight (28 lb is light for 200 DR; try 35), tier 1 and 2 against vanilla mid-game armor, a version of the table for release.
2. *(done and verified in game 2026-12-04)* Old bound frames and their recipes removed; the base frame has a chemistry station recipe (`recipe_base()`, gate: `DLC01MQ01` stage 3000 and Armorer 1; cost 12 steel, 9 rubber, 6 ceramic, 6 adhesive is my pick). **Test it in game**: the recipe appears at the chemistry station, crafts `Assault Frame`, and the old Hydraulic / Actuated recipes are gone. The Primal / Gorgon addons and the unused radiation chain remain.
3. **Nukatron** (extract Nuka-World's `meshes/actors/dlc04/nukatron/`; a white suit source for hands and collar).
4. Release prep: description and notes (idle animations may clip; wide backs; ranged attacks carry no riders), licensing per `docs/decisions.md` (2026-11-26); turn the logger off (`ASSAULT_TEST_LOG=0`). Consider logging the combined-perk and radiation findings in `docs/decisions.md` (the owner says "log this").

## After v0.8

The owner's ideas for later (a discovery quest and the frame as a body, building individual limbs, wearing clothing) are in `docs/post-v0.8.md`. **Not scheduled; do not work on them unless asked.**

## Working with the owner (see `refs/working-with-chris.md`, memory notes)

- Terse, opinion first; **replies about one screen** (long material goes in a file; a table they will edit goes in markdown). They test in game and send screenshots, sometimes several at once, and may reply and keep posting. **One change per round**; build several options when unsure; offer a recommendation, not a survey.
- **Measure, do not guess**; read the game's own records before designing (this session's best moves: reading vanilla legendary mods, the robot's energy perk, the Chinese suit's spell, the PAX hit-effect chain). Say what a render cannot show; say what has not been run in game.
- Ask before installing (they say "game is closed, go ahead and install"); Alexandria memory may be written without asking; `docs/decisions.md` needs approval.

## Open questions

- The tier 3 DRs and weights after more play (Hydraulic's 28 lb; Voltaic and Infiltrator may be strong).
- Ranged riders: tested, the riders do not apply to ranged hits; the owner is content (they chose extra effects instead).
- Per-option workbench pictures are not possible (one picture per item); a loose-mod picture per frame is the only variant.
- Nukatron's white suit source.
