#!/usr/bin/env python3
"""The combined hand and waist models (1.2, docs/v1.2.md): the frame draws one addon per look index, so each hand option x waist option is one model: the hand's shapes plus the waist's, written into the
Mechanist body file (the hands' container, which has every bone the hands need and the same bind transforms as the wetsuit body for the waist's bones: checked 2026-12-09).

  python3 -I writewaist.py EXTRACTED OUTDIR

Models are named AssaultHands<Hand><Waist> (Hand: Factory, Primal, Sinister, Hydraulic; Waist: HydraWaist so far). The waist shapes are built exactly as writehydra.py builds the Waist piece's model, then
skinned by bone name to the container. The first-person model is the hand's own (the waist is not seen at the camera). Game-derived output: keep it out of every repo."""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.expanduser("~/Repos/Rhodes/scripts/nif"))
import nifpreview as n  # noqa: E402
import writeframe as WF  # noqa: E402
import writelegs as WL  # noqa: E402
import writebody as WB  # noqa: E402
import writehydra as WH  # noqa: E402
import writehands as WHN  # noqa: E402
import hydraplace as HP  # noqa: E402

HANDS = ("Factory", "Primal", "Sinister", "Hydraulic")      # hand tier 1 to 4 (buildplugin.HAND_NAMES)
WAISTS = {1: ("HydraWaist", "10", "waistarmor"), 2: ("PrimalWaist", "w01", "waistarmor"), 3: ("FactoryStorageWaist", "sf", "waistarmor"), 4: ("PrimalStorageWaist", "sw", "waistarmor")}              # waist option -> (name word, the writehydra kit, the part file); Hydraulic Waist first (docs/v1.2.md, step 3)


def model_name(h, w):
    return "AssaultHands%s%s" % (HANDS[h - 1], WAISTS[w][0])


def waist_items(word, tier, part, bi, bases):
    """The waist part's frame shapes, built as writehydra.main builds a model of one part (the same fit and placement), but weighted to the container's bones `bi`."""
    path = WH.part_path(part, tier)
    pn = n.Nif(path)
    items = []
    for sn in range(len(list(pn.shapes()))):
        rs0 = WF.raw_shape(pn, nth=sn)
        cell = {}
        cell["f"], shared, _ = HP.to_assembled(pn, bases, nth=sn)
        if pn.blocks[rs0["shader"]][0] != "BSLightingShaderProperty":
            print("  %s #%d: left out (%s)" % (word, sn, pn.blocks[rs0["shader"]][0]))
            continue
        plan = lambda kk, mid, tris, pts=None: ((lambda v: ([cell["f"](v)[0], cell["f"](v)[1], cell["f"](v)[2] * WB.ZS + WB.ZT], 0)), None)
        v, t, sh = WF.build_geometry([(path, plan)], bi, sn, True)
        t, turned = WF.fix_winding(v, t)
        print("  %s #%d: %d vertices, %d triangles (turned %d round)" % (word, sn, len(v), len(t), turned))
        items.append({"kind": "frame", "name": "%sWaist%d" % (word, sn), "vertices": v, "tris": t, "shader_from": sh})
    if not items:
        raise SystemExit("FAIL: the waist part %s made no shapes" % path)
    return items


def check_skins(path):
    """Fail if any skin instance lists a different number of bones than the bone data it points at (a frame item that is not first points at another item's data: 2026-12-09, the waist floated)."""
    f = n.Nif(path)
    for i, (k, o, _) in enumerate(f.blocks):
        if k == "BSSkin::Instance":
            _, data_ref, cnt = struct.unpack_from("<iiI", f.d, o)
            have = struct.unpack_from("<I", f.d, f.blocks[data_ref][1])[0]
            if cnt != have:
                raise SystemExit("FAIL: %s: skin %d lists %d bones but its bone data %d has %d" % (path, i, cnt, data_ref, have))


def main():
    root, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    mech, nodes, arm_info, look = WHN.setup(root)
    bi = WL.skin_index(mech)             # the Mechanist file's one skin instance: the bone list the container's tail skin block carries
    bases = HP.bases()
    for w, (word, tier, part) in WAISTS.items():
        waist = waist_items(word, tier, part, bi, bases)
        for h in range(1, 5):
            hand = HANDS[h - 1]
            items = waist + WHN.hand_items("AssaultHands" + hand, root, mech, nodes, arm_info, look)      # the waist FIRST: a frame item's skin points at the block after the first item, so only the first item may be one
            name = model_name(h, w)
            WF.write_piece(mech, items, name, os.path.join(outdir, name + ".nif"))
            check_skins(os.path.join(outdir, name + ".nif"))
            WF.write_piece(mech, WHN.first_person_items("AssaultHands" + hand, root, nodes, look), name + "_1st", os.path.join(outdir, name + "_1st.nif"))
            print("  %s: %d shapes" % (name, len(items)))


if __name__ == "__main__":
    main()
