#!/usr/bin/env python3
"""The hand models (1.1): a complete pair of hands per Hand Armor option, one model each, written into the Mechanist body file (it has every bone these parts are skinned to).

  python3 -I writehands.py EXTRACTED OUTDIR

Hydraulic Hand is the Mechanist gauntlet and glove on both hands (it fits over the Pip-Boy: the left sleeve and Pip-Boy pieces stay out).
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
import hydraplace as HP  # noqa: E402

GLOVES = "wet/meshes/dlc03/armor/combatunderarmor/fgloves.nif"
MECHANIST = "mechanist/meshes/dlc01/armor/mechanist/mechanistbody.nif"
# the guard plate's patch of the plating texture: the large flat panel at the top right of the Construction robot kit atlas (clean paint, light wear; (u, v, width, height) in texture space; the drum island
# the arms use took in a bolt slot and worn patches, owner 2026-12-08)
WH.BARREL_SPOT = (0.755, 0.20, 0.23, 0.20)
# model -> (what it is built from, the metal armor's forearm or None). "wetsuit": the wetsuit hands (plus the guard); "mechanist": the Mechanist gauntlet and glove on both hands
MODELS = {"AssaultHandsPrimal": ("wetsuit", "lite"), "AssaultHandsSinister": ("wetsuit", "heavy"), "AssaultHandsHydraulic": ("mechanist", None)}
# the Mechanist body file's parts for each hand (nifpreview numbering, read 2026-12-08): the glove and hand, the gauntlet tube, the wrist rings and the small parts. The file mirrors them: right 2, 10, 16, 18, 28, 34, 47;
# left 3, 11, 17, 19, 29, 35, 49. Left out: the sleeves (right 9, left 8) and the left forearm's Pip-Boy pieces (7, 32, 36 to 38, 40, 42).
MECHANIST_PARTS = {2, 10, 16, 18, 28, 34, 47, 3, 11, 17, 19, 29, 35, 49}


def hands(root, nodes, look=None):
    """The wetsuit gloves, both hands, as one item (the game's own vertex bytes)."""
    path = os.path.join(root, GLOVES)
    src = n.Nif(path)
    rs = WF.raw_shape(src, "FGloves")
    material = src.string(struct.unpack_from("<i", WF.block_of(src, rs["shader"]), 4)[0])
    return WF.plate_item(path, lambda info: {p["k"] for p in info}, (material, "AssaultHandsWetsuit"), nodes, prefix="FGloves")


# The Hydraulic Hand is two shapes: the cloth (the glove, the cuff and the hand straps: right 2, 16, 28, 34, 47; left 3, 17, 29, 35, 49) in the Mechanist's own material, and the metal bits of the gauntlet (right 10, 18; left 19)
# in the Mechanist's own material under our own name (HandMetal.BGSM), which the paint mods swap for a tinted copy (handpaint.py). The shapes keep the Mechanist's own UVs: nothing is re-wrapped.
# (The 2026-12-08 attempt to wrap an atlas patch of the frame's plating onto them melted from the side; it is gone, git has it.)
# The straps (28, 34, 47 and their left twins) took the paint in first person until 2026-12-09: their UVs sit in the glove's own strip of the texture (u 0.97 to 1.0, warm brown, like the glove), not in the cool grey of the tube and ring.
# The left tube (11) is left out: it clipped through the Pip-Boy (owner, 2026-12-08).
CLOTH = {2, 3, 16, 17, 28, 29, 34, 35, 47, 49}
LEFT_TUBE = 11
HAND_METAL_MATERIAL = "Materials\\assaultron-armor\\HandMetal.BGSM"


def mechanist(root, nodes, look):
    """The Mechanist gauntlet and glove, both hands (the suit's own vertex bytes and weights): the cloth, and the metal as its own shape so the paint can tint it."""
    path = os.path.join(root, MECHANIST)
    src = n.Nif(path)
    rs = WF.raw_shape(src, "MechanistBody")
    material = src.string(struct.unpack_from("<i", WF.block_of(src, rs["shader"]), 4)[0])
    keep = MECHANIST_PARTS - {LEFT_TUBE}
    cloth = WF.plate_item(path, lambda info: {p["k"] for p in info if p["k"] in keep & CLOTH}, (material, "AssaultHandsMechanist"), nodes, prefix="MechanistBody")
    metal = WF.plate_item(path, lambda info: {p["k"] for p in info if p["k"] in keep - CLOTH}, (material, "AssaultHandsMechanistMetal"), nodes, prefix="MechanistBody")
    metal["material"] = HAND_METAL_MATERIAL
    return [cloth, metal]


def setup(root):
    """What every hand model needs: the container (the Mechanist body file), its bone nodes, the arm's measurements and the frame's plating look. (mech, nodes, arm_info, look)"""
    wet = n.Nif(os.path.join(root, "wet/meshes/dlc03/armor/combatunderarmor/foutfit.nif"))        # for the arm's measurements
    mech = n.Nif(os.path.join(root, MECHANIST))                                                   # the container
    nodes = {mech.av_object(i)[0]: i for i, (k, _, _) in enumerate(mech.blocks) if k == "NiNode"}
    _, arm_info = WB.arm_fit(root, wet)
    plating = n.Nif(WH.part_path("armrightarmor", "01"))                                           # the frame's own plating material, for the guard
    look = (0.0, 0.0, (plating, WF.raw_shape(plating, nth=0)["shader"]), 0.004)
    return mech, nodes, arm_info, look


def hand_items(name, root, mech, nodes, arm_info, look):
    """The shapes of one hand model, `name` from MODELS (or "AssaultHandsFactory": the wetsuit gloves alone, which the frame draws from the game's own addon)."""
    base, kind = MODELS.get(name, ("wetsuit", None))
    items = (hands if base == "wetsuit" else mechanist)(root, nodes, look)
    items = items if isinstance(items, list) else [items]
    if kind:
        items += WH.metal_forearm(kind, mech, arm_info, look)
    return items


def first_person_items(name, root, nodes, look):
    """The first-person model's shapes: the hands, or the gauntlet and glove (the guard would fill the camera)."""
    build = mechanist if MODELS.get(name, ("wetsuit", None))[0] == "mechanist" else hands
    b = build(root, nodes, look)
    return b if isinstance(b, list) else [b]


def main():
    root, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    mech, nodes, arm_info, look = setup(root)
    for name, (base, kind) in MODELS.items():
        items = hand_items(name, root, mech, nodes, arm_info, look)
        out = os.path.join(outdir, name + ".nif")
        WF.write_piece(mech, items, name, out)
        WF.write_piece(mech, first_person_items(name, root, nodes, look), name + "_1st", os.path.join(outdir, name + "_1st.nif"))      # first person: the hands, or the gauntlet and glove (vanilla shows the suit's gauntlets there too)
        print("  %s: %d items (%s)" % (name, len(items), base + (" and the %s metal forearm" % kind if kind else "")))


if __name__ == "__main__":
    main()
