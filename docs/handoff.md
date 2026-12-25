# Handoff: fo4-assault

Current state only. History is in [`handoff-log.md`](handoff-log.md): when you rewrite this file, move anything no longer current there (dated, at the top) rather than deleting it. Keep this file under about 60 lines.

Updated: 2026-12-11 (1.3 uploaded to Bethesda.net PlayStation; page publish pending; 1.4 drafted and on hold). Mod name **assaultron-armor** (working name FO4-Assault).

## Start here

1. Context prep: `python3 ~/Repos/Rhodes/scripts/memory/memindex.py ~/Repos/fo4-assault-frame`, read the "Read now" docs.
2. This file, then [`roadmap.md`](roadmap.md). The 1.3 spec [`v1.3.md`](v1.3.md) is the model for a version spec (rounds, what was played).
3. **Before reading code, read [`build/MAP.md`](../build/MAP.md)**: which script makes what, where the records and tables are.
4. Numbers live in [`values.md`](values.md) (the build reads it); the model table is `build/kits.py`.

## State

- **Released versions: 1.0, 1.1, 1.2, 1.3, all tagged** (`v1.0` to `v1.3`), all merged to `main`. **Uploaded to Bethesda.net (PlayStation): 1.0 (2026-12-07, new creation) and 1.3 (2026-12-11, an update of that creation; 1.1 and 1.2 went out inside it).** Nexus is not uploaded. The upload record is [`releases/1.3.md`](releases/1.3.md).
- **1.3 = Novatron** (`docs/v1.3.md`): six paintable Novatron pieces (14 DR / 8 ER, Armorer 4 + Robotics Expert 3, level 44, Nuka-World unlock); the frame's Torso slot with a Novatron Torso; +25% damage while the full set is worn; a cosmetic Novatron Paint. **All DLCs are required from 1.3** (four masters).
- **Owner's to do (2026-12-11):** on the creation's web page add the 1.3 release notes and the new header image, publish, and check the page URL still carries the 1.0 content id (`CSV2_8b0fe03a-...`, believed unchanged); then check the update appears and works on the PlayStation. Tell the session the publish date and the result: they go in `docs/releases/1.3.md` ("Still to record").
- **Header image:** `build/title/make-header.sh` builds it (blurred backdrop, plate inside the page's centre 16:9 crop). A first one is in `work/renders/header/`; the owner is retaking screenshots, but `tm` (HUD off) breaks their screenshotting on the Deck, so find another way (crop or an in-game option) before the next shot.
- **Parked:** stagger on the Hydraulic chest (log, 2026-12-08, "Stagger: PARKED"). No legendary slot (decisions, 2026-12-09). **1.4 is on hold** (below). Scope is one concept per release (owner, 2026-12-09).

## Next: 2.0 at concept stage; 1.4 on hold

**2.0 (a quest and a lab off Vault 111) is being brainstormed, not built** (2026-12-24): [`assaultron-2.0-story.md`](assaultron-2.0-story.md) and [`assaultron-2.0-cast.md`](assaultron-2.0-cast.md). Do not build from them yet. Ready to do now: the Vault 111 play test (owner) and the companion voice line hunt (Deck session).

Owner, 2026-12-10: hold 1.4 (equip only with the frame, and lock out other armor). Why: it is the first version with a script, and PlayStation (the owner's real test bed) cannot be tested before an upload; 1.0 to 1.3 were all records and models. With 1.3 up, a script can now be tried on the console. The draft is [`v1.4.md`](v1.4.md): no engine-only answer exists (slots cannot do it); one `FrameGuard` script on the frame and every piece; round 0 is a probe. The other choices are in [`roadmap.md`](roadmap.md) (Soon is empty; Later holds the rest, clean paints as "maybe").

## Dev install and testing

- Build `bash build/build.sh` (about 2 min). **Standing order (owner, 2026-12-06 and 2026-12-09): when a build is ready and the game is not running, install it in the same turn; do not ask the owner to say it is closed.** `bash build/install-mo2.sh` is the check (it refuses while Fallout 4 runs, and a plain process search can miss the Proton one), then does a clean copy into the MO2 mod `Assault` and diffs it. If the game is running, ask them to close it. Back up `mods/Assault` first (to `~/Games/assault-build/backup-installed-<mmdd-hhmm>/`).
- Profile **Assaultron Test**: `Assault` ticked, `assaultron-armor` and `assaultron-armor loose` unticked. After a rename, MO2 lists the plugin unticked: tick it. Unlock with `bat assault_unlock`.
- Release: `ASSAULT_RIDER_TEST=0 bash build/build.sh`, then `python3 -B build/package.py VERSION` (writes `work/releases/VERSION/`; it refuses an existing folder: move it away). Rebuild normally afterwards.
- Deploy is separate: rewrite the page text (owner), `python3 build/make-bethesda-description.py`, `docs/release-page.md`, channel records under `docs/releases/`, then the Creation Kit upload (the steps and gotchas are in Alexandria `fo4-publishing-bethesda`; the CK offered an Edit button on the existing creation, whose content id is in `docs/releases/1.0.md`).

## Rules that bite

- Ids are derived (`buildplugin.py` docstring). **After a release, ids and the points a model adds never change**; `kits.py` rows are append-only. The master order is Fallout4, DLCCoast, DLCRobot, DLCNukaWorld, then our file (`OWN = 0x04000000`).
- One change per round; say what was played and what was not. Never commit to `main`: typed branch, PR, merge when the owner asks (`gh` is `~/.local/bin/gh`).
- Page text is the owner's voice: make factual edits, they rewrite and paste back.
