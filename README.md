# fo4-assault-frame

Assaultron frames for Fallout 4, worn as underarmor on the Assaultron's own metal body: the game's own robot torso, legs and arms replace the player's body (the head and a neck collar stay), with armor pieces, hands, a waist, paint and linings as workbench options. Vanilla female body only for now. Not power armor.

**Status: 1.3 (2026-12-10), playable.** The Assaultron Frame with six armor pieces over it, a Hand Armor slot and a Torso slot at the armor workbench, paint, linings, four modules and the Novatron set (needs Nuka-World). Released: 1.0 on PlayStation (Bethesda.net). 1.1 to 1.3 are tagged (`v1.1` to `v1.3`); **1.3 (with 1.1 and 1.2) was uploaded to Bethesda.net PlayStation on 2026-12-11**, page publish pending; Nexus not yet. 1.4 (equip only with the frame) is drafted and on hold. Working name in the notes is "FO4-Assault".

## Start here

- The handoff (current state, next steps): [`docs/handoff.md`](docs/handoff.md). Where it is going: [`docs/roadmap.md`](docs/roadmap.md). The latest spec: [`docs/v1.3.md`](docs/v1.3.md) (the held 1.4 draft is [`docs/v1.4.md`](docs/v1.4.md)). The numbers: [`docs/values.md`](docs/values.md). The build map: [`build/MAP.md`](build/MAP.md).
- What the mod says on its pages: [`docs/mod-description.md`](docs/mod-description.md); what changed per version: [`docs/release-notes.md`](docs/release-notes.md). Old specs and notes are in [`docs/archive/`](docs/archive/).
- Build and install: `build/build.sh`, then `build/install-mo2.sh` with the game closed. Papyrus: `build/compile.sh`, sources in `papyrus/`. Output goes to `~/Games/assault-build/`, outside git.
- `work/` is git-ignored: renders in `work/renders/<topic>/`, proofs in `work/proofs/`, throwaway scripts in `work/scripts/`. Pictures go there, not to `~/Downloads`.

Game assets and built plugins are never committed (see `.gitignore`).

*This material is not made, guaranteed or supported by ZeniMax or its affiliates.*
