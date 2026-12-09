#!/usr/bin/env python3
"""The hand models (1.1): a complete pair of hands per Hand Armor option, one model each, written into the Mechanist body file (it has every bone these parts are skinned to).

  python3 -I writehands.py EXTRACTED OUTDIR

Hydraulic Hand is the Mechanist gauntlet and glove on both hands (it fits over the Pip-Boy: the left sleeve and Pip-Boy pieces stay out).
Sinister Hand is the same with the heavy metal armor's forearm and its hooked spike (the spike, clasps and tip keep the recoloured vanilla metal, `makeforearm.py`).
Primal Hand (owner, 2026-12-08): the wetsuit gloves (both hands, vanilla vertex bytes, weights and material) plus the light metal armor on the right forearm (`farmr_lite_1`, the 1.0 cuff:
the left arm has the Pip-Boy). The guard takes the frame's own plating material, so a paint swap can reach it, as the 1.0 forearm did. The first-person model is the hands alone (the guard would
fill the camera). Output is game-derived: keep it out of every repo."""
import math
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


# The metal bits of the gauntlet (right 10, 16, 18, 28, 34, 47; left 17, 19, 29, 35, 49) take the frame's plating and paint, projected from a worn grey stretch of its atlas (a flat spot came out as a solid neon block); the glove and cuff (right 2, 16; left 3, 17) stay the Mechanist's cloth.
# The left tube (11) is left out: it clipped through the Pip-Boy (owner, 2026-12-08).
# the wide worn grey stretch of the plating atlas (u, v, width, height): mostly solid, light speckled corrosion
METAL_SPOT = (0.49, 0.905, 0.24, 0.075)
# Parked 2026-12-08 (owner): the painted metal looked right from the front but melted from the side and behind (a flat wrap of an atlas patch cannot follow the Mechanist's shapes), so the Hydraulic Hand
# ships in the Mechanist's own silver, unpainted, for now. Set True to get the painted attempt back (best patch so far: METAL_SPOT below). Later: unwrap the pieces properly onto the plating atlas.
PAINT_METAL = False
METAL = {10, 18, 28, 34, 47, 16, 17, 19, 29, 35, 49}
LEFT_TUBE = 11


def mechanist(root, nodes, look):
    """The Mechanist gauntlet and glove, both hands (the suit's own vertex bytes and weights): the cloth in its own material, the metal bits in the frame's plating."""
    path = os.path.join(root, MECHANIST)
    src = n.Nif(path)
    rs = WF.raw_shape(src, "MechanistBody")
    material = src.string(struct.unpack_from("<i", WF.block_of(src, rs["shader"]), 4)[0])
    keep = MECHANIST_PARTS - {LEFT_TUBE}
    if not PAINT_METAL:
        return [WF.plate_item(path, lambda info: {p["k"] for p in info if p["k"] in keep}, (material, "AssaultHandsMechanist"), nodes, prefix="MechanistBody")]
    cloth = WF.plate_item(path, lambda info: {p["k"] for p in info if p["k"] in keep - METAL}, (material, "AssaultHandsMechanist"), nodes, prefix="MechanistBody")
    metal = WF.plate_item(path, lambda info: {p["k"] for p in info if p["k"] in keep & METAL}, (material, "AssaultHandsMechanistMetal"), nodes, prefix="MechanistBody")
    fnif, fshader = look[2]
    metal["nif"], metal["shader"], metal["no_colour"] = fnif, fshader, True
    metal["material"] = fnif.string(struct.unpack_from("<i", WF.block_of(fnif, fshader), 4)[0])
    stride = len(metal["body"]) // metal["count"]
    body = bytearray(metal["body"])
    u0, v0, w, h = METAL_SPOT
    pts = metal["points"]
    parent = list(range(len(pts)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for t in metal["tris"]:
        parent[find(t[0])] = find(t[1])
        parent[find(t[1])] = find(t[2])
    comp = {}
    for i in range(len(pts)):
        comp.setdefault(find(i), []).append(i)
    for ids in comp.values():       # each loose part (tube, cuff, back of hand, bolts): round its own axis (the arm lies along x in the file), like the guard
        cy = (min(pts[i][1] for i in ids) + max(pts[i][1] for i in ids)) / 2
        cz = (min(pts[i][2] for i in ids) + max(pts[i][2] for i in ids)) / 2
        ang = {i: abs(math.atan2(pts[i][2] - cz, pts[i][1] - cy)) for i in ids}       # |angle|: mirrored, so it has no seam to smear across
        rad = {i: math.hypot(pts[i][2] - cz, pts[i][1] - cy) for i in ids}
        xs = [abs(pts[i][0]) for i in ids]
        ru = max(math.pi * max(rad.values()), 1e-3)
        rv = max(max(xs) - min(xs), 1e-3)
        dens = 0.95 * min(w / ru, h / rv)
        for i in ids:
            struct.pack_into("<2e", body, i * stride + 8, u0 + dens * ang[i] * max(rad.values()), v0 + dens * (abs(pts[i][0]) - min(xs)))
    metal["body"] = bytes(body)
    return [cloth, metal]


def main():
    root, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    wet = n.Nif(os.path.join(root, "wet/meshes/dlc03/armor/combatunderarmor/foutfit.nif"))        # for the arm's measurements
    mech = n.Nif(os.path.join(root, MECHANIST))                                                   # the container
    nodes = {mech.av_object(i)[0]: i for i, (k, _, _) in enumerate(mech.blocks) if k == "NiNode"}
    _, arm_info = WB.arm_fit(root, wet)
    plating = n.Nif(WH.part_path("armrightarmor", "01"))                                           # the frame's own plating material, for the guard
    look = (0.0, 0.0, (plating, WF.raw_shape(plating, nth=0)["shader"]), 0.004)
    for name, (base, kind) in MODELS.items():
        build = hands if base == "wetsuit" else mechanist
        items = build(root, nodes, look)
        items = items if isinstance(items, list) else [items]
        if kind:
            items += WH.metal_forearm(kind, mech, arm_info, look)
        out = os.path.join(outdir, name + ".nif")
        WF.write_piece(mech, items, name, out)
        WF.write_piece(mech, (lambda b: b if isinstance(b, list) else [b])(build(root, nodes, look)), name + "_1st", os.path.join(outdir, name + "_1st.nif"))      # first person: the hands, or the gauntlet and glove (vanilla shows the suit's gauntlets there too)
        print("  %s: %d items (%s)" % (name, len(items), base + (" and the %s metal forearm" % kind if kind else "")))


if __name__ == "__main__":
    main()
