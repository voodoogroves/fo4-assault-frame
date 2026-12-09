# Build map

Run `bash build/build.sh` (everything below, in order); install with `build/install-mo2.sh`; package with `build/package.py VERSION`. Outputs go to `~/Games/assault-build/Assault` (the mod folder). Docs for numbers: `docs/values.md`.

**Plugin.** `buildplugin.py` writes `assaultron-armor.esp` (all records: frame, pieces, models' mods, hand slot, riders, perks). `kits.py` is the model table (append, never reorder). `values.py` reads `docs/values.md`. `check_values.py` and `check_build.py` fail the build on a mismatch or a missing model. `dump_text.py` dumps names and descriptions.

**Models.** `writeframe.py` (the shared writer: `plate_item`, `write_piece`) and `writebody.py` (the chassis) feed `writehydra.py` (the arm and leg pieces, and the metal forearm used by the hands). `writehands.py` writes the three hand models (Primal, Sinister, Hydraulic) into the Mechanist container. `hydraplace.py`, `fitlib.py` and `armturn.py` place parts on the body. `make1st.py` makes first-person arms; `make_ground.py` the frame's ground model.

**Materials.** `makeforearm.py` recolours the vanilla metal armor's material and texture to the plating (used by the guards' trim).

**Packaging.** `package.py` (archives and zip), `make-bethesda-description.py`.

**Pictures and probes (not part of the build).** `render*.py`, `posesim.py`, `measurecatalog.py`, `poke.py`, `mockup_*.py`, `wrapmock.py`; stealth-set studies `fitlegs.py`, `fitshin.py`, `writelegs.py`, `makeblack.py`, `makeshadow.py`; `makecuff.py`. Papyrus: `papyrus/`, `compile.sh`.
