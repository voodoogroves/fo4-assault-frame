# fo4-assault-frame

Assaultron frames for Fallout 4, worn as underarmor on the Assaultron's own metal body: the game's own robot torso, legs and arms replace the player's body (the head, hands and a neck collar stay), and each frame (Assault Frame - Stealth with the factory armor plating, Assault Frame - Hydraulic with the Automatron Hydraulic frame; more to come) is one armor item with paint options from the robot workbench's colours. Vanilla female body only for now. Not power armor.

**Status: v0.8 (2026-12-04), playable.** One Assault Frame item, built at the chemistry station once the robot workbench is craftable (Armorer 1), with 12 Armor options, 18 paints and 52 linings as workbench mods; on-hit riders, Voltaic's energy and EMP field, Infiltrator's stealth and Hydraulic's jump are verified in game. No quest of its own yet. Not yet released: a shipping build turns the test logger off. Working name in the notes is "FO4-Assault".

## Start here

- **Next version (0.9, a piece-based design): [`docs/v0.9.md`](docs/v0.9.md).** Version 0.8 stays frozen at its tag.
- The handoff (in-flight state, next steps): [`docs/handoff.md`](docs/handoff.md). The spec, edited by the owner: [`docs/tiers.md`](docs/tiers.md). Ideas for after v0.8 (not scheduled): [`docs/post-v0.8.md`](docs/post-v0.8.md).
- Build and install: `build/build.sh`, then `build/install-mo2.sh` with the game closed. Papyrus: `build/compile.sh`, sources in `papyrus/`. Output goes to `~/Games/assault-build/`, outside git.
- `work/` is git-ignored: renders in `work/renders/<topic>/`, proofs in `work/proofs/`, throwaway scripts in `work/scripts/`. Pictures go there, not to `~/Downloads`.

Game assets and built plugins are never committed (see `.gitignore`).

*This material is not made, guaranteed or supported by ZeniMax or its affiliates.*
