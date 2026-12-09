# Handoff: fo4-assault

Current state only. History is in [`handoff-log.md`](handoff-log.md): when you rewrite this file, move anything no longer current there (dated, at the top) rather than deleting it. Keep this file under about 60 lines.

Updated: 2026-12-08. Mod name **assaultron-armor** (working name FO4-Assault).

## Start here

1. Context prep: `python3 ~/Repos/Rhodes/scripts/memory/memindex.py ~/Repos/fo4-assault-frame`, read the "Read now" docs.
2. This file, then [`roadmap.md`](roadmap.md) and the 1.1 spec [`v1.1.md`](v1.1.md) ("The hands").
3. **Before reading code, read [`build/MAP.md`](../build/MAP.md)**: which script makes what, where the records and tables are.
4. Numbers live in [`values.md`](values.md) (the build reads it); the model table is `build/kits.py`.

## State

- **1.0 is released** (2026-12-07): Nexus and PlayStation (Bethesda.net). Record: `docs/releases/1.0.md`. Its Nexus upload URL is still blank, and the `v1.0` tag waits on it.
- **1.1 (hands) is in progress.** The hands are a Hand Armor slot on the frame: Factory, Primal 10, Sinister 28, Hydraulic 50 / 50.
  - Merged in `main`: the slot plumbing (PR #33), with every option drawing the wetsuit gloves.
  - Primal Hand and Sinister Hand (`build/writehands.py`; the guard's outer plate takes the frame's paint, the trim keeps the recoloured vanilla metal; `makeforearm.py` is back in `build.sh`).
  - **Hydraulic Hand** (this round): the Mechanist gauntlet and glove on both hands in the Mechanist's own silver, **unpainted**. The left tube is out (it clipped through the Pip-Boy; the slot-60 claim does not hide the Pip-Boy on the frame, and a cut window was not clean). **Paint (played 2026-12-08, works):** the metal bits are their own shape under our own material name (`HandMetal.BGSM`); each paint mod carries a second material-swap property naming our own `MSWP` for that colour, which maps it to a tinted copy of the Mechanist diffuse (`build/handpaint.py`: 16 colours from an owner-editable table, hue kept and brightness from the texture, 1024 textures, about 11 MB; the cloth is never tinted; Original and No Paint leave the gunmetal). Colours tuned by eye against the chest pieces; all passed except as retuned last (Light Blue, Aqua, Blue got a last greyer pass, unseen). The back of the hand is gunmetal in every colour (intended). **Known, accepted:** in first person the strap on the back of the hand takes the paint (a metal-group part; fix means identifying which part and moving it into `CLOTH`). The Mechanist's own texture: `DLC01/Armor/Mechanist/Mechanist_d.dds`.
- **Open bug [#29](https://github.com/voodoogroves/fo4-assault-frame/issues/29):** the Waist piece cannot go back to default. Idea (untested): a model-less None entry in `kits.py`. Probably 1.0.1.
- **Parked:** stagger on the Hydraulic chest (the owner: "I have no idea what is going on"). What is known is in the log, 2026-12-08, "Stagger: PARKED".

## Next, in order

1. Release notes for the hands (1.0 frames lose gloves until a hand mod is installed; guards are right-only; Hydraulic is unpainted) and a `package.py` dry run with the new hand files (not yet done).
2. Checks not yet done: a frame crafted in 1.0 (slot, numbers); Hydraulic in first person; clipping with big arm pieces.
3. The rest of 1.1 (`roadmap.md`): riders on unarmed melee only, new unarmed hand weapons, the Novatron paint, a backdoor to turn the mod on.
4. Bug #29 (1.0.1). Later: clean-paint option, painted Hydraulic, synth hand.

## Dev install and testing

- Build `bash build/build.sh`. Install only once the owner says the game is closed: `bash build/install-mo2.sh` checks that Fallout 4 is not running, does a clean copy into the MO2 mod `Assault` and diffs it. Back up `mods/Assault` first to `~/Games/assault-build/backup-installed-<time>/`.
- Profile **Assaultron Test**: `Assault` ticked, `assaultron-armor` and `assaultron-armor loose` unticked. After a rename, MO2 lists the plugin unticked: tick it. Unlock with `bat assault_unlock`.
- Release: `python3 -B build/package.py VERSION` after a build without `ASSAULT_RIDER_TEST` (writes `work/releases/VERSION/`).

## Rules that bite

- Ids are derived (`buildplugin.py` docstring). **After a release, ids and the points a model adds never change**; `kits.py` rows are append-only.
- One change per round; say what was played and what was not. Never commit to `main`: typed branch, PR, merge when the owner asks (`gh` is `~/.local/bin/gh`).
