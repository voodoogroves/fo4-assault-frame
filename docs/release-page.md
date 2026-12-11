# Release page: assaultron-armor

The text and settings for the Nexus upload (draft 2026-12-07, version 1.0; updated for 1.3 on 2026-12-10: requirement and file name still to be set at upload). The long description is `docs/mod-description.md`; the zip carries it as its readme.

## Upload settings

| Field | Value |
|---|---|
| Name | assaultron-armor |
| Author | voodoogroves |
| Version | 1.0 |
| File | `assaultron-armor-1.0.zip` (about 5.5 MB; build and checksums in `docs/releases/1.0.md`) |
| Requirement | All the DLCs (Automatron, Far Harbor, Nuka-World) |
| AI tags | **AI-Generated Content** Scripts were written with Claude; No AI-generated media used - only in-game content |
| AI training permission | Ask Me |
| Forks / parallel versions | Ask Me |
| Other asset permissions | The most restrictive choices that match "Permissions" in the notes; no use in sold or paid content |
| Donation Points | Not opted in; no donation links or requests |
| Adult content | Not tagged |

## Summary (short field, limit 350 characters; 299 used)

Cosplay as an assaultron! Wear assaultron armor, from default Factory to Warmonger! Paint every piece, add a module (Tesla Coils, Radiation Coils, Infiltration Systems), and craft it all with the robot's own resistances, effects and recipes. No scripts.

## Description

Paste `docs/mod-description.md` from "What it is" down (headings as bold text). Lead with the first two paragraphs of "What it is".

## Tagline (Bethesda.net, limit 180; 178 used; the owner's wording, 2026-12-07)

Cosplay as an Assaultron - Assaultron body underarmor, seven armor locations, 81 models, 18 paints, and Tesla, Radiation or Infiltration modules. Needs all the DLCs.

## Bethesda.net: the release notes field (draft 2026-12-07)

```
1.0 - First release. Initial PlayStation release; not yet tested on PlayStation by the author.

- Assaultron Frame (underarmor) plus seven armor pieces: chest, back, waist, left and right arm, left and right leg.
- 81 models from every robot workbench kit, Factory to Warmonger, each with the robot's own resistances, effects and recipes.
- Paint on every piece (18 colors) and the game's armor linings on the chest, arms and legs.
- Frame modules: Default, Tesla Coils, Radiation Coils and Infiltration Systems.
- Hand armor folded into the arms; +5% melee damage on Actuated, Voltaic and Hydraulic arms.
- Craft everything at the Chemistry Station in the MISC - ASSAULTRON ARMOR tab. No scripts.

Known issues: Hydraulic chest stagger is unconfirmed; pieces can be worn without the frame; backpacks can clip through the Back piece.
```

The Full Description for that page is `docs/bethesda-description.txt` (generated from `docs/mod-description.md`; the title image is 1280 x 723, made with `build/title/make-title.sh SHOT OUT 70`).

## Title image (chosen 2026-12-07)

The lead image is the yellow Hydraulic set screenshot (`work/renders/screenshots/2026-12-07-hydraulic-yellow-42.png`) with the **"Assaultron Armor / voodoogroves" plate** laid in the top-left corner: `work/renders/title-image-FINAL.png` (git-ignored). The plate is **drawn from code** (`build/title/title-plate.html`: vector shapes, a grain filter and text, rendered by Chrome and overlaid with FFmpeg; `build/title/make-title.sh` rebuilds it). Bethesda.net wants **1280 x 723**: `work/renders/title-image-1280x723.png` (the screenshot cropped 70 px from the top so the whole figure shows, plate at the top-left). Label for the page: *Title overlay drawn with code written by Claude (vector shapes and text, no image-generation model); screenshots are in-game.* AI tag: no generative image content, so nothing to tick for media.

## Screenshots

Clean "Assaultron Test" profile, HUD off (`tm`), Steam + R1. **Never committed** (`work/renders/screenshots/`, git-ignored).

1. Lead: the title image above (the Hydraulic set with the plate).
2. The chemistry station tab "MISC - ASSAULTRON ARMOR" with the frame recipe (cost and perks visible).
3. The armor workbench on a piece: the model list and the paint list.
4. A frame module (name on the frame, e.g. "Tesla Assaultron Frame").
5. Two or three side-by-side builds.
6. Pieces worn without the frame (the known issue, with its gaps).

## After upload

Fill in the Nexus section of `docs/releases/1.0.md` (upload URL and date). The version tag is separate and does not wait on this upload (`v1.0` is already tagged). PlayStation: see `docs/handoff.md` ("PlayStation").
