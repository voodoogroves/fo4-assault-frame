# Build code map

Where things are, so a session reads the right twenty lines instead of the whole file. Update this when a script is added, retired or takes on a new job. Every script's docstring has its usage line.

## The pipeline (`build.sh`, in order)

1. Unpack the vanilla parts with `baunpack` into `~/Games/assault-build/extracted/`.
2. `writebody.py`: the frame (the robot's own torso, legs and arms as the body-slot suit).
3. `writehydra.py`, once per kit (`01`, `09`, `sf`, `sw`, `w10` to `w01`, `kfury`, and the default `10`): each kit's piece models.
3b. `writehands.py` (the hand models), then `writewaist.py` (the 16 combined waist-and-hand models, `AssaultHands<Hand><Waist>`; the waist shape must be the first shape in the file).
4. `buildplugin.py`: the plugin `assaultron-armor.esp`.
5. `make_ground.py`: the frame's ground and workbench model. `make1st.py`: trimmed first-person arms.
6. Checks: `check_build.py` (every model the plugin names exists) and `check_values.py` (the plugin carries what `docs/values.md` says). Either one fails the build.

Then `install-mo2.sh` (game closed) or `package.py VERSION` (release zip and archives).

`kits.DROPPED = (6,)` is the retired Waist piece: no models, records or recipes, but its id block stays reserved. Waist options on the frame are in `buildplugin.py` (`WAIST_*`, `waist_records()`).

## Tables and data (edit these, not the code)

| File | Holds |
|---|---|
| `kits.py` | The model table: `PIECES`, `KITS` (one row per robot-workbench kit; the row number is its id key: **append only**), `RIDERS`, `EXTRAS`, `HIDDEN`, `STAGGER`. |
| `../docs/values.md` | DR, ER, RR, weight, value, materials, perks and unlocks for every model; read by `values.py`. |
| `values.py` | The reader for `values.md` (`rows()`). |
| `console/assault_unlock.txt` | The console batch file (`bat assault_unlock`). |

## `buildplugin.py` (about 680 lines)

The docstring at the top is the **id layout**: read it before adding any record. Then:

| Lines (approx.) | What |
|---|---|
| 40 to 145 | Constants: masters, frame stats, `CHASSIS_MODS` and `MODULE_PREFIX`, `HAND_NAMES` and `HAND_ADDONS`, rider and stagger switches (environment variables), `LINING_SLOTS`. |
| 147 to 255 | Record helpers: `piece_ids`, `addon_id`, `record`, `group`, `keyword`, `omod_data` with `p_int`, `p_form`, `p_float` and `p_pair`, `loose_mod`, conditions, recipe parts, `addon`. |
| 257 to 360 | Effects: `rider_records`, `melee_records` (the Big Leagues copy), `body_records` (+2 Strength), `stagger_records`, `stealth_ench`. |
| 359 to 430 | The frame: `chassis_records` (modules), `frame_records`, `paint_records`, `base_recipe`. |
| 430 to 460 | Naming: `all_prefixes`, `marker_id`, `naming_records`, `default_template`. |
| 462 to 560 | **The pieces**: `model_description`, `piece_records` (every piece, every kit), `hand_records` (1.1). |
| 562 to 635 | Linings: `load_strings`, `vanilla_metal_linings`, `lining_records`. |
| 635 to the end | `addon_plan` (used by `check_build.py`) and `build()`, which puts it all together. |

Record readers come from Rhodes `scripts/esp/esp.py`.

## Model scripts

| Script | Makes |
|---|---|
| `writebody.py` | The frame suit (the chassis). |
| `writehydra.py` | Piece models per kit (Hydraulic, Voltaic, Actuated, the Wasteland tiers, Fury). Holds `RIGHT_FOREARM`, `PLATE_PARTS` and the forearm and spike looks. |
| `writehands.py` | 1.1 hand models (Primal, Sinister, Hydraulic; the Hydraulic metal is its own shape, `HandMetal.BGSM`). |
| `writewaist.py` | 1.2 waist-on-frame models: a waist shape (same geometry as the old Waist piece) plus a hand's shapes, per hand and waist. Reuses `writehands.hand_items`. `check_skins()` fails on a bone-count mismatch. |
| `handpaint.py` | The Hydraulic Hand's paint: tinted Mechanist textures and materials per colour (`HAND_PAINT`), and the swap names `buildplugin.hand_paint_swaps` uses. |
| `fitlib.py` | Placing robot parts on the female body (a shared library). |
| `makeforearm.py` | The recoloured metal forearm material and texture. |
| `make_ground.py`, `make1st.py` | Ground model; first-person arms. |
| `cpoints.py` | Reads a NIF's connect points (a library). |

## Pictures and studies (not in the build)

`render*.py` (frames, parts, catalogs, tiers, storage), `mockup_warmonger.py`, `posesim.py`, `wrapmock.py`, `fitlegs.py`, `fitshin.py`, `measurecatalog.py`, `poke.py`, `hydraplace.py`, `armturn.py`, `makecuff.py`. Output goes in `work/renders/`.

**Retired (0.8 and the stealth set, not run):** `writeframe.py`, `writelegs.py`, `makeblack.py`, `makeshadow.py`, `reference/buildplugin_pre0.9.py`.

## Release and text

`package.py` (archives and zip), `dump_text.py` (every name and description into one markdown file), `make-bethesda-description.py`, `title/` (the title plate), `compile.sh` (Papyrus).
