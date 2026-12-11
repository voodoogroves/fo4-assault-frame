# Handoff: fo4-assault

Current state only. History is in [`handoff-log.md`](handoff-log.md): when you rewrite this file, move anything no longer current there (dated, at the top) rather than deleting it. Keep this file under about 60 lines.

Updated: 2026-12-10 (1.3 done, tagged v1.3). Mod name **assaultron-armor** (working name FO4-Assault).

## Start here

1. Context prep: `python3 ~/Repos/Rhodes/scripts/memory/memindex.py ~/Repos/fo4-assault-frame`, read the "Read now" docs.
2. This file, then [`roadmap.md`](roadmap.md) and the 1.3 spec [`v1.3.md`](v1.3.md) (Novatron).
3. **Before reading code, read [`build/MAP.md`](../build/MAP.md)**: which script makes what, where the records and tables are.
4. Numbers live in [`values.md`](values.md) (the build reads it); the model table is `build/kits.py`.

## State

- **1.3 (Novatron Factory tier) is done and tagged `v1.3`** (owner, 2026-12-10), branch `feature/v1.3-novatron`, PR #52 (open), spec `docs/v1.3.md`. Six paintable Novatron pieces (14 DR / 8 ER, Armorer 4 + Robotics Expert 3, level 44, Nuka-World unlock, priced from the vanilla Nukatron torso), the frame's Torso slot (waist renamed) with a Novatron Torso, the full-set +25% damage (hidden perk, seven worn keywords), and one cosmetic Novatron Paint that tints the frame gold, the plates white, the Hydraulic Hand and the Primal and Sinister guards cream-grey (guard swap names the Construction kit). Packaging dry run passed (2026-12-10, `docs/releases/1.3.md`, zip in `work/releases/1.3/`); release notes, mod description, release page and Bethesda description updated for 1.3 (factual edits only: the owner rewrites the page voice). Nothing uploaded.
- **Scope is bounded per release** (owner, 2026-12-09): one concept each. Tiers in [`roadmap.md`](roadmap.md): **Soon** equip-only-with-frame; **Later** the rest. A legendary slot is not planned (decisions, 2026-12-09).
- **1.0 is a version, tagged `v1.0`** (2026-12-09), and **released on PlayStation** (Bethesda.net, published 2026-12-07). **Nexus is not uploaded yet**; its URL and date in `docs/releases/1.0.md` are blank. A tag never waits on a channel.
- **1.1 (hands) is built, played and tested, and tagged `v1.1`** (2026-12-09, on `46fa6a4`; not deployed). The Hand Armor slot on the frame: Factory (default), Primal 10, Sinister 28, Hydraulic 50 / 50 (`build/writehands.py`; Hydraulic's 16 paint colours are `build/handpaint.py`; the hand straps are cloth, so they stay unpainted). All owner checks passed 2026-12-08 and 2026-12-09, strap fix included (PR #44). Not tested: other mods' gloves in slots 33 to 40 (documented as an overlap). Page text `docs/release-notes.md` and `docs/release-notes.md` are drafted (plain wording, the owner rewrites); the packaging dry run passes (`work/releases/1.1/`, zip not shipped).
- **1.2 (waist) is built and played** on branch `feature/v1.2-slot-test` (PR #50, based on `docs/v1.2-spec`, PR #49): the frame has a Waist slot at the armor workbench (No Waist default, Hydraulic, Primal, Factory Storage, Primal Storage), 16 combined hand-and-waist models (`build/writewaist.py`), numbers and recipes carried over; the Waist piece is dropped (`kits.DROPPED`, ids stay reserved); bug #29 fixed. Owner checks all passed in game; the test switch is retired. Release text drafted (`docs/release-notes.md`, `docs/mod-description.md`). Packaging dry run passes (`work/releases/1.2/`, not shipped). Not done: final clean-save pass, tag `v1.2` (owner's go-ahead).
- **Parked:** stagger on the Hydraulic chest (the owner: "I have no idea what is going on"). What is known is in the log, 2026-12-08, "Stagger: PARKED".

## Next, in order

1. **Deploy is separate and done when we release** (likely not before 1.5 or so): before any Bethesda upload, rewrite the page text (`docs/mod-description.md`, owner), regenerate `docs/bethesda-description.txt` (`build/make-bethesda-description.py`), update `docs/release-page.md`, add the channel records under `docs/releases/`, then the Creation Kit upload (1.0's content id is in `docs/releases/1.0.md`). Do not do these per version; 1.1 and 1.2 are not deployed.
2. **Merge PRs** (#49, #50, #52 and Rhodes #99, #100) when the owner asks; clean-save pass; `python3 -B build/package.py 1.3`.
3. Soon after: equip-only-with-frame script. Everything else is Later.

## Dev install and testing

- Build `bash build/build.sh`. **Standing order (owner, 2026-12-06 and 2026-12-09): when a build is ready and the game is not running, install it in the same turn; do not ask the owner to say it is closed.** `bash build/install-mo2.sh` is the check (it refuses while Fallout 4 runs), then does a clean copy into the MO2 mod `Assault` and diffs it. If the game is running, ask them to close it. Back up `mods/Assault` first to `~/Games/assault-build/backup-installed-<mmdd-hhmm>/`.
- Profile **Assaultron Test**: `Assault` ticked, `assaultron-armor` and `assaultron-armor loose` unticked. After a rename, MO2 lists the plugin unticked: tick it. Unlock with `bat assault_unlock`.
- Release: `python3 -B build/package.py VERSION` after a build without `ASSAULT_RIDER_TEST` (writes `work/releases/VERSION/`).

## Rules that bite

- Ids are derived (`buildplugin.py` docstring). **After a release, ids and the points a model adds never change**; `kits.py` rows are append-only.
- One change per round; say what was played and what was not. Never commit to `main`: typed branch, PR, merge when the owner asks (`gh` is `~/.local/bin/gh`).
