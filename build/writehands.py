#!/usr/bin/env python3
"""The hand models (1.1): a complete pair of hands per Hand Armor option, one model each, written into the Mechanist body file (it has every bone these parts are skinned to).

  python3 -I writehands.py EXTRACTED OUTDIR

Sinister Hand is the same with the heavy metal armor's forearm and its hooked spike (the spike, clasps and tip keep the recoloured vanilla metal, `makeforearm.py`).
Primal Hand (owner, 2026-12-08): the wetsuit gloves (both hands, vanilla vertex bytes, weights and material) plus the light metal armor on the right forearm (`farmr_lite_1`, the 1.0 cuff:
the left arm has the Pip-Boy). The guard takes the frame's own plating material, so a paint swap can reach it, as the 1.0 forearm did. The first-person model is the hands alone (the guard would
fill the camera). Output is game-derived: keep it out of every repo."""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.expanduser("~/Repos/Rhodes/scripts/nif"))
import nifpreview as n  # noqa: E402
import writeframe as WF  # noqa: E402
import writebody as WB  # noqa: E402
import writehydra as WH  # noqa: E402

GLOVES = "wet/meshes/dlc03/armor/combatunderarmor/fgloves.nif"
MECHANIST = "mechanist/meshes/dlc01/armor/mechanist/mechanistbody.nif"
# the guard plate's patch of the plating texture: the large flat panel at the top right of the Construction robot kit atlas (clean paint, light wear; (u, v, width, height) in texture space; the drum island
# the arms use took in a bolt slot and worn patches, owner 2026-12-08)
WH.BARREL_SPOT = (0.755, 0.20, 0.23, 0.20)
MODELS = {"AssaultHandsPrimal": "lite", "AssaultHandsSinister": "heavy"}        # model -> the metal armor's forearm (None: the hands alone)


def hands(root, nodes):
    """The wetsuit gloves, both hands, as one item (the game's own vertex bytes)."""
    path = os.path.join(root, GLOVES)
    src = n.Nif(path)
    rs = WF.raw_shape(src, "FGloves")
    material = src.string(struct.unpack_from("<i", WF.block_of(src, rs["shader"]), 4)[0])
    return WF.plate_item(path, lambda info: {p["k"] for p in info}, (material, "AssaultHandsWetsuit"), nodes, prefix="FGloves")


def main():
    root, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    wet = n.Nif(os.path.join(root, "wet/meshes/dlc03/armor/combatunderarmor/foutfit.nif"))        # for the arm's measurements
    mech = n.Nif(os.path.join(root, MECHANIST))                                                   # the container
    nodes = {mech.av_object(i)[0]: i for i, (k, _, _) in enumerate(mech.blocks) if k == "NiNode"}
    _, arm_info = WB.arm_fit(root, wet)
    plating = n.Nif(WH.part_path("armrightarmor", "01"))                                           # the frame's own plating material, for the guard
    look = (0.0, 0.0, (plating, WF.raw_shape(plating, nth=0)["shader"]), 0.004)
    for name, kind in MODELS.items():
        items = [hands(root, nodes)]
        if kind:
            items += WH.metal_forearm(kind, mech, arm_info, look)
        out = os.path.join(outdir, name + ".nif")
        WF.write_piece(mech, items, name, out)
        WF.write_piece(mech, [hands(root, nodes)], name + "_1st", os.path.join(outdir, name + "_1st.nif"))
        print("  %s: %d items (%s)" % (name, len(items), "hands" + (" and the %s metal forearm" % kind if kind else "")))


if __name__ == "__main__":
    main()
