#!/usr/bin/env python3
"""The Hydraulic Hand's paint (1.1): the Mechanist's metal in the frame's paint colours. Standard library.

  python3 -I handpaint.py EXTRACTED MODDIR

EXTRACTED/mechtex holds textures/dlc01/armor/mechanist/mechanist_d.dds (BC1, 2048) and EXTRACTED/mechanist holds materials/dlc01/armor/mechanist/mechanist.bgsm.
Writes, in MODDIR: Materials/assaultron-armor/HandMetal.BGSM (the Mechanist's own material, unchanged: the metal shape's own name, which the paint swaps match), and for every colour in
`HAND_PAINT` one tinted copy of the diffuse (Textures/assaultron-armor/HandPaint/<Name>_d.dds, 1024, the top mip dropped) and a material that points at it
(Materials/assaultron-armor/HandPaint/<Name>.BGSM; normal and specular stay the Mechanist's). The plugin's own material swaps (buildplugin.hand_paint_swaps) map HandMetal to these on each paint mod.
The cloth is a separate shape with the Mechanist's own material, which no swap names, so it is never tinted. The vanilla robot paints are palette remaps and cannot be applied to this texture: the
colours below are our own table, picked to read as the workbench's names (owner: tune them in game). Output is game-derived: keep it out of every repo."""
import math
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import makeforearm as M  # noqa: E402

M.SATURATION = 0.9         # makeforearm's 0.5 mutes the tint; a paint should read as a colour

# paint edid (buildplugin.PAINTS) -> the colour the texture's average is moved to (the Mechanist's metal is dark gunmetal, mean about 51 52 57, so these are mid tones)
DIM = 1.0                  # kept as a global knob; the table below is already what reads right in game (2026-12-08)
HAND_PAINT = {
    "GrayDk": (50, 50, 52), "Brown": (79, 55, 35), "Black": (20, 20, 22), "GreenDk": (37, 60, 37), "Pink": (137, 79, 101), "Yellow": (144, 108, 29),
    "White": (194, 194, 192), "Red": (108, 27, 24), "Orange": (144, 72, 22), "Manila": (218, 204, 158), "Gray": (90, 91, 92), "GreenOlive": (112, 118, 64),
    "BlueLt": (150, 190, 206), "BlueDk": (26, 42, 79), "Blue": (86, 132, 176), "Aqua": (88, 178, 188),
    "Novatron": (140, 135, 118),        # 1.3: matched to the Novatron arm in the owner's side-by-side (2026-12-10): a warm cream grey; the render lifts it by about 1.2
}
SWAP_FROM = "assaultron-armor\\HandMetal.BGSM"            # what the metal shape names (the nif says Materials\ in front; the swap record does not, as the vanilla ones)


GUARD_SWAP_FROM = "Actors\\Robot\\ConstructionRobotKit.BGSM"         # the Construction kit's material (the guards': the nif says Materials\\Actors\\Robot\\ConstructionRobotKit.BGSM)
GUARD_SWAP_TO = "assaultron-armor\\HandPaint\\NovatronGuard.BGSM"


def swap_to(name):
    return "assaultron-armor\\HandPaint\\%s.BGSM" % name


def drop_top_mip(data, bc3=False):
    """A 2048 BC1 (or BC3) DDS (DX10 header) as a 1024 one: the first mip cut off."""
    w = struct.unpack_from("<I", data, 16)[0]
    if w != 2048 or struct.unpack_from("<I", data, 128)[0] not in ((77, 78) if bc3 else (71, 72)):
        raise SystemExit("FAIL: the diffuse is not the 2048 %s expected" % ("BC3" if bc3 else "BC1"))
    per = 16 if bc3 else 8
    head = bytearray(data[:M.HEADER])
    struct.pack_into("<IIII", head, 12, 1024, 1024, 1024 * 1024 // 16 * per, 0)       # height, width, linear size, depth
    struct.pack_into("<I", head, 28, struct.unpack_from("<I", head, 28)[0] - 1)
    return bytes(head) + data[M.HEADER + 2048 * 2048 // 16 * per:]


def recolour_bc3(data, gains):
    """recolour_bc1 for a BC3 texture: the colour half of each 16 byte block is recoloured, the alpha half kept."""
    body = data[M.HEADER:]
    alpha = [body[o:o + 8] for o in range(0, len(body), 16)]
    colour = b"".join(body[o + 8:o + 16] for o in range(0, len(body), 16))
    out, _ = M.recolour_bc1(data[:M.HEADER] + colour, gains)
    out = out[M.HEADER:]
    return data[:M.HEADER] + b"".join(alpha[i] + out[8 * i:8 * i + 8] for i in range(len(alpha)))


def with_diffuse(bgsm, new, old=b"DLC01/Armor/Mechanist/Mechanist_d.dds"):
    a = struct.pack("<I", len(old) + 1) + old + b"\0"
    if bgsm.count(a) != 1:
        raise SystemExit("FAIL: the diffuse path is not in the Mechanist material exactly once")
    new = new.encode()
    return bgsm.replace(a, struct.pack("<I", len(new) + 1) + new + b"\0")


def tone(rgb, gains):
    """The colour the paint gives a texel: the paint's own hue, with the texel's brightness against the texture's mean.
    (Scaling each channel instead pushed light paints into clipping and turned their hue; this keeps the hue.)"""
    target, mean_lum = gains
    f = min(LIFT, 255.0 / max(target))              # the easing below pulls the average down; lift the paint to make up, as far as 255 allows
    target = tuple(t * f for t in target)
    r = (0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]) / mean_lum
    head = min(2.0, 255.0 / max(target))           # the most the brightest texel may lift the paint
    k = head * (1 - math.exp(-r / head))           # r for dark texels, easing to head for bright ones
    return tuple(t * k for t in target)


M.tone = tone
LIFT = 1.4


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
        out, swapped = M.recolour_bc1(data, (tuple(w * DIM for w in want), 0.299 * have[0] + 0.587 * have[1] + 0.114 * have[2]))
        open(os.path.join(tex, "HandPaint", name + "_d.dds"), "wb").write(drop_top_mip(out))
        open(os.path.join(mat, "HandPaint", name + ".BGSM"), "wb").write(with_diffuse(bgsm, "assaultron-armor/HandPaint/%s_d.dds" % name))
    # 1.3: the Primal and Sinister guards (and any Construction-kit plating) use the Construction robot kit's material (yellow), which the Novatron paint's own swap does not name: it stayed bright yellow.
    # A tinted copy in the Novatron hand colour, swapped in by buildplugin (GUARD_SWAP_FROM)
    wsrc = os.path.join(extracted, "texcmp/textures/actors/sentrybot/constructionrobotkit_d.dds")
    wbgsm = open(os.path.join(extracted, "matcmp/materials/actors/robot/constructionrobotkit.bgsm"), "rb").read()
    whave = M.mean_colour(wsrc, 16)
    wdata = open(wsrc, "rb").read()
    wout = recolour_bc3(wdata, (HAND_PAINT["Novatron"], 0.299 * whave[0] + 0.587 * whave[1] + 0.114 * whave[2]))
    open(os.path.join(tex, "HandPaint", "NovatronGuard_d.dds"), "wb").write(drop_top_mip(wout, True))
    open(os.path.join(mat, "HandPaint", "NovatronGuard.BGSM"), "wb").write(with_diffuse(wbgsm, "assaultron-armor/HandPaint/NovatronGuard_d.dds", b"Actors/SentryBot/ConstructionRobotKit_d.dds"))
    print("  hand paint: %d colours (texture mean %.0f %.0f %.0f) in Textures and Materials/assaultron-armor/HandPaint" % (len(HAND_PAINT), *have))


if __name__ == "__main__":
    main()
