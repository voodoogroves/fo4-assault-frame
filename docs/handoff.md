# Handoff: fo4-assault

Updated 2026-12-08. Repo `~/Repos/fo4-assault-frame` (all work here; `work/` is git-ignored). Mod `assaultron-armor.esp`; 1.0 is released (2026-12-07). History: `docs/handoff-log.md`; script map: `build/MAP.md`. Specs: `docs/tiers.md`, `docs/values.md` (the numbers the build reads), `docs/v1.1.md` (1.1 design, findings), `docs/roadmap.md`.

Rules: only the owner asks for commit, push and merge; never commit to `main` (typed branch, PR; `gh` is `~/.local/bin/gh`); game assets and built plugins never committed; `docs/decisions.md` lines only on "log this".

## Where 1.1 is

1.1 gives the frame hands: a **Hand Armor slot on the frame** (4 options, both hands, default free): Factory Hand (the 1.0 wetsuit gloves), Primal Hand (DR 10, light metal guard on the right forearm), Sinister Hand (28, heavy guard with a spike), Hydraulic Hand (50 / 50, Mechanist gauntlet and glove on both hands). Numbers in `docs/values.md`, "Every hand".

| Piece | Branch / PR | State |
|---|---|---|
| Right-arm plate removed, frame hand slot | merged | played |
| Primal Hand | `feature/hand-primal`, PR #34 (base main) | played, open |
| Sinister Hand | `feature/hand-sinister`, PR #35 (base the Primal branch) | played, open; retarget to main after #34 merges |
| Hydraulic Hand | `feature/hand-hydraulic` (this one) | silver, unpainted; installed, the silver form not yet seen in game; committed, no PR yet |

**Hydraulic decisions (owner):** the left tube is out (it clipped through the Pip-Boy; the slot-60 claim does not hide the Pip-Boy on the frame, and a cut window was not clean). Paint is parked: the frame's paint swaps only reach the robot-kit materials, so painting the Mechanist means mapping its pieces onto the plating atlas, and every flat wrap (`writehands.PAINT_METAL`, `METAL_SPOT`) looked right from the front and melted from the side. Later: unwrap the pieces properly, or borrow a kit limb's UV islands. The Mechanist's own texture is `DLC01/Armor/Mechanist/Mechanist_d.dds` (a PNG copy is in `~/Downloads/mechanist-texture/`).

**Engine facts** (Alexandria `fo4-modular-armor-mods`, `docs/v1.1.md`): one addon drawn per index and per body slot; slot 34 hides both skin hands; a glove on 35 never drew; mod slots need keyword, loose mod (`LNAM`) and recipe; paint reaches the hands through the frame's MSWP, so a hand part takes paint only in the robot-kit plating material.

## Next

1. Merge order when the owner asks: #34, retarget #35, merge, then the Hydraulic PR.
2. Release notes: 1.0 frames lose gloves until a hand mod is installed; guards are right-only; Hydraulic is unpainted. Run the `package.py` dry run with the new hand files (not yet done).
3. Check not yet done: a frame crafted in 1.0 (slot, numbers); first person for Hydraulic on both hands; clipping with big arm pieces.
4. Later: clean-paint option, painted Hydraulic, synth hand, riders on unarmed melee only, hand weapons, Novatron look, a backdoor to turn the mod on (skips the robot unlock globals, not the perks).
5. Open bug [#29](https://github.com/voodoogroves/fo4-assault-frame/issues/29): the Waist cannot go back to default (it has no factory model and no None option); probably 1.0.1.

## Dev setup

Build `bash build/build.sh`; checks `python3 -I build/check_build.py ~/Games/assault-build/Assault` and `python3 -I build/check_values.py ~/Games/assault-build/Assault`. Install only when the game is closed (the owner says so): back up MO2's `mods/Assault` to `~/Games/assault-build/backup-installed-<time>/`, `bash build/install-mo2.sh`, `diff -rq -x meta.ini ~/Games/assault-build/Assault ~/Games/mo2-lint/mo2-fallout4-steam/mods/Assault` empty. Profile `Assaultron Test` (clean, own saves) with `Assault` ticked. Renders and throwaway scripts: `work/`. The owner tests in game and sends screenshots; terse, opinion first, replies about one screen.
