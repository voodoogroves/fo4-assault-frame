# Handoff: fo4-assault

Current state only. History is in [`handoff-log.md`](handoff-log.md): when you rewrite this file, move anything no longer current there (dated, at the top) rather than deleting it. Keep this file under about 60 lines.

Updated: 2026-12-10 (1.3 done, merged and tagged; 1.4 next, in a new session). Mod name **assaultron-armor** (working name FO4-Assault).

## Start here

1. Context prep: `python3 ~/Repos/Rhodes/scripts/memory/memindex.py ~/Repos/fo4-assault-frame`, read the "Read now" docs.
2. This file, then [`roadmap.md`](roadmap.md). The 1.3 spec [`v1.3.md`](v1.3.md) is the model for a version spec (rounds, what was played).
3. **Before reading code, read [`build/MAP.md`](../build/MAP.md)**: which script makes what, where the records and tables are.
4. Numbers live in [`values.md`](values.md) (the build reads it); the model table is `build/kits.py`.

## State

- **Released versions: 1.0, 1.1, 1.2, 1.3, all tagged** (`v1.0` to `v1.3`), all merged to `main` (last PR #52). Only **1.0 is uploaded** (Bethesda.net, PlayStation, 2026-12-07; Nexus not yet). **Owner, 2026-12-10: no upload at 1.3; we may upload after 1.4.** A tag never waits on a channel.
- **1.3 = Novatron** (details in `docs/v1.3.md`, `docs/releases/1.3.md`): six paintable Novatron pieces (14 DR / 8 ER, Armorer 4 + Robotics Expert 3, level 44, Nuka-World unlock); the frame's Torso slot (the waist renamed) with a Novatron Torso; +25% damage while the full set (six pieces and the torso) is worn (hidden perk, seven keywords); a cosmetic Novatron Paint (frame gold, plates white, Hydraulic Hand and the Primal and Sinister guards cream-grey). **All DLCs are required from 1.3** (four masters). Packaging dry run passed; release notes, description, page facts and Bethesda text are updated for 1.3 (the owner rewrites the page voice).
- **Parked:** stagger on the Hydraulic chest (the owner: "I have no idea what is going on"; log, 2026-12-08, "Stagger: PARKED"). No legendary slot (decisions, 2026-12-09). Scope is one concept per release (owner, 2026-12-09).

## Next: 1.4 = equip only with the frame, and lock out other armor

Owner's words (2026-12-09): the pieces refuse to wear without the frame, and other body armor does not layer over it. Not started: write `docs/v1.4.md` first (rounds, what is played), then a branch `feature/v1.4-...`.
- **Needs a script; the mod has none today** (1.0's page text says it needs none: update the text). Base Papyrus has no F4SE: it cannot list worn items, but an item's `ActiveMagicEffect` (`OnEffectStart` on equip), `WornHasKeyword`, `IsEquipped` and `UnequipItem` work (Alexandria `fo4-modular-armor-mods`, "Testing riders: a Papyrus logger"). Look at `papyrus/Assault/RiderLog.psc` and `RiderProbe.psc` for a working pattern, and how `build/` compiles and ships them (`compile.sh`; the rider probe is NOT shipped).
- Open questions for the spec: the frame carries `ma_Assault_*` keywords and slots 33 to 40; the pieces 41 to 45 and 56. Test what an engine-only answer (slot conflicts, an exclusion list) can do before writing a script. The pieces and the frame must still work with a cheat terminal's unlocks.
- Not in 1.4: the other Later items in [`roadmap.md`](roadmap.md).

## Dev install and testing

- Build `bash build/build.sh` (about 2 min). **Standing order (owner, 2026-12-06 and 2026-12-09): when a build is ready and the game is not running, install it in the same turn; do not ask the owner to say it is closed.** `bash build/install-mo2.sh` is the check (it refuses while Fallout 4 runs, and a plain process search can miss the Proton one), then does a clean copy into the MO2 mod `Assault` and diffs it. If the game is running, ask them to close it. Back up `mods/Assault` first (to `~/Games/assault-build/backup-installed-<mmdd-hhmm>/`).
- Profile **Assaultron Test**: `Assault` ticked, `assaultron-armor` and `assaultron-armor loose` unticked. After a rename, MO2 lists the plugin unticked: tick it. Unlock with `bat assault_unlock`.
- Release: `ASSAULT_RIDER_TEST=0 bash build/build.sh`, then `python3 -B build/package.py VERSION` (writes `work/releases/VERSION/`; it refuses an existing folder: move it away). Rebuild normally afterwards.
- Deploy is separate: rewrite the page text (owner), `python3 build/make-bethesda-description.py`, `docs/release-page.md`, channel records under `docs/releases/`, then the Creation Kit upload (1.0's content id is in `docs/releases/1.0.md`).

## Rules that bite

- Ids are derived (`buildplugin.py` docstring). **After a release, ids and the points a model adds never change**; `kits.py` rows are append-only. The master order is Fallout4, DLCCoast, DLCRobot, DLCNukaWorld, then our file (`OWN = 0x04000000`).
- One change per round; say what was played and what was not. Never commit to `main`: typed branch, PR, merge when the owner asks (`gh` is `~/.local/bin/gh`).
- Page text is the owner's voice: make factual edits, they rewrite and paste back.
