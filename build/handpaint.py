#!/usr/bin/env python3
"""The Hydraulic Hand's paint (1.1): the Mechanist's metal in the frame's paint colours. Standard library.

  python3 -I handpaint.py EXTRACTED MODDIR

EXTRACTED/mechtex holds textures/dlc01/armor/mechanist/mechanist_d.dds (BC1, 2048) and EXTRACTED/mechanist holds materials/dlc01/armor/mechanist/mechanist.bgsm.
Writes, in MODDIR: Materials/assaultron-armor/HandMetal.BGSM (the Mechanist's own material, unchanged: the metal shape's own name, which the paint swaps match), and for every colour in
`HAND_PAINT` one tinted copy of the diffuse (Textures/assaultron-armor/HandPaint/<Name>_d.dds, 1024, the top mip dropped) and a material that points at it
(Materials/assaultron-armor/HandPaint/<Name>.BGSM; normal and specular stay the Mechanist's). The plugin's own material swaps (buildplugin.hand_paint_swaps) map HandMetal to these on each paint mod.
The cloth is a separate shape with the Mechanist's own material, which no swap names, so it is never tinted. The vanilla robot paints are palette remaps and cannot be applied to this texture: the
colours below are our own table, picked to read as the workbench's names (owner: tune them in game). Output is game-derived: keep it out of every repo."""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import makeforearm as M  # noqa: E402

M.SATURATION = 0.9         # makeforearm's 0.5 mutes the tint; a paint should read as a colour

# paint edid (buildplugin.PAINTS) -> the colour the texture's average is moved to (the Mechanist's metal is dark gunmetal, mean about 51 52 57, so these are mid tones)
DIM = 0.72                 # the game lights the tint brighter than the target reads; owner saw it too bright (2026-12-08)
HAND_PAINT = {
    "GrayDk": (70, 70, 72), "Brown": (110, 76, 48), "Black": (28, 28, 30), "GreenDk": (52, 84, 52), "Pink": (190, 110, 140), "Yellow": (200, 150, 40),
    "White": (205, 205, 200), "Red": (150, 38, 34), "Orange": (200, 100, 30), "Manila": (190, 170, 125), "Gray": (125, 126, 128), "GreenOlive": (105, 112, 60),
    "BlueLt": (110, 155, 190), "BlueDk": (36, 58, 110), "Blue": (52, 100, 175), "Aqua": (50, 160, 160),
}
SWAP_FROM = "assaultron-armor\\HandMetal.BGSM"            # what the metal shape names (the nif says Materials\ in front; the swap record does not, as the vanilla ones)


def swap_to(name):
    return "assaultron-armor\\HandPaint\\%s.BGSM" % name


def drop_top_mip(data):
    """A 2048 BC1 DDS (DX10 header) as a 1024 one: the first mip cut off."""
    w = struct.unpack_from("<I", data, 16)[0]
    if w != 2048 or struct.unpack_from("<I", data, 128)[0] not in (71, 72):
        raise SystemExit("FAIL: the Mechanist diffuse is not the 2048 BC1 expected")
    head = bytearray(data[:M.HEADER])
    struct.pack_into("<IIII", head, 12, 1024, 1024, 1024 * 1024 // 2, 0)       # height, width, linear size, depth
    struct.pack_into("<I", head, 28, struct.unpack_from("<I", head, 28)[0] - 1)
    return bytes(head) + data[M.HEADER + 2048 * 2048 // 2:]


def with_diffuse(bgsm, new):
    old = b"DLC01/Armor/Mechanist/Mechanist_d.dds"
    a = struct.pack("<I", len(old) + 1) + old + b"\0"
    if bgsm.count(a) != 1:
        raise SystemExit("FAIL: the diffuse path is not in the Mechanist material exactly once")
    new = new.encode()
    return bgsm.replace(a, struct.pack("<I", len(new) + 1) + new + b"\0")


def main():
    extracted, mod = sys.argv[1], sys.argv[2]
    src = os.path.join(extracted, "mechtex/textures/dlc01/armor/mechanist/mechanist_d.dds")
    bgsm = open(os.path.join(extracted, "mechanist/materials/dlc01/armor/mechanist/mechanist.bgsm"), "rb").read()
    have = M.mean_colour(src, 8)
    data = open(src, "rb").read()
    tex, mat = (os.path.join(mod, d, "assaultron-armor") for d in ("Textures", "Materials"))
    os.makedirs(os.path.join(tex, "HandPaint"), exist_ok=True)
    os.makedirs(os.path.join(mat, "HandPaint"), exist_ok=True)
    open(os.path.join(mat, "HandMetal.BGSM"), "wb").write(bgsm)
    for name, want in HAND_PAINT.items():
        out, swapped = M.recolour_bc1(data, [w * DIM / h for w, h in zip(want, have)])
        open(os.path.join(tex, "HandPaint", name + "_d.dds"), "wb").write(drop_top_mip(out))
        open(os.path.join(mat, "HandPaint", name + ".BGSM"), "wb").write(with_diffuse(bgsm, "assaultron-armor/HandPaint/%s_d.dds" % name))
    print("  hand paint: %d colours (texture mean %.0f %.0f %.0f) in Textures and Materials/assaultron-armor/HandPaint" % (len(HAND_PAINT), *have))


if __name__ == "__main__":
    main()
