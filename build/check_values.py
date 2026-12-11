#!/usr/bin/env python3
"""Fail the build if the plugin does not carry what docs/values.md says. Run after the plugin is built:  python3 -I check_values.py MODDIR

For every piece model: its mod adds the table's damage resistance, energy resistance, radiation resistance, weight and value, and its recipe has the table's materials, perks and robot unlock.
For every piece: it adds nothing itself, and its recipe is the Factory model's materials (the waist, which has no Factory model, costs one steel)."""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buildplugin as B  # noqa: E402
import kits  # noqa: E402
import values  # noqa: E402


def read(path):
    d = open(path, "rb").read()
    recs = {}

    def walk(pos, end):
        while pos < end:
            if d[pos:pos + 4] == b"GRUP":
                size = struct.unpack_from("<I", d, pos + 4)[0]
                walk(pos + 24, pos + size)
                pos += size
            else:
                size, flags, fid = struct.unpack_from("<III", d, pos + 4)
                body, subs, q = d[pos + 24:pos + 24 + size], [], 0
                while q < len(body):
                    t = body[q:q + 4].decode()
                    n = struct.unpack_from("<H", body, q + 4)[0]
                    subs.append((t, body[q + 6:q + 6 + n]))
                    q += 6 + n
                recs[fid] = (d[pos:pos + 4].decode(), subs)
                pos += 24 + size
    walk(24 + struct.unpack_from("<I", d, 4)[0], len(d))
    return recs


def props(subs):
    data = dict(subs)["DATA"]
    n = struct.unpack_from("<I", data, 4)[0]
    out = []
    for i in range(n):
        pr = data[len(data) - 24 * n + 24 * i:len(data) - 24 * n + 24 * i + 24]
        vt, fn, idx = struct.unpack_from("<III", pr)
        a = struct.unpack_from("<I", pr, 12)[0]
        out.append((idx, vt, fn, a, struct.unpack_from("<f", pr, 16)[0], struct.unpack_from("<f", pr, 12)[0]))      # (index, type, function, the u32 at 12, the float at 16, the float at 12)
    return out


def recipe(subs):
    d = dict((k, v) for k, v in subs if k != "CTDA")
    fv = d.get("FVPA", b"")
    mats = sorted((struct.unpack_from("<I", fv, i)[0], struct.unpack_from("<I", fv, i + 4)[0]) for i in range(0, len(fv), 8))
    perks, glob = [], None
    for k, v in subs:
        if k == "CTDA":
            func, p1 = struct.unpack_from("<H", v, 8)[0], struct.unpack_from("<I", v, 12)[0]
            if func == 448:
                perks.append(p1)
            elif func == 74:
                glob = p1
    return mats, sorted(perks), glob


def main():
    recs = read(os.path.join(sys.argv[1], "assaultron-armor.esp"))
    table = values.rows()
    bad = []
    for p, k, limb, side, slot, label, name, model in kits.models():
        row = table[(label, name)]
        armo, ap, ma, rec = B.piece_ids(p)
        omod = recs[armo + 0x08 + k][1]
        got = props(omod)
        dr = sum(a for idx, vt, fn, a, f, g in got if idx == 6)                      # an integer property: the value is the u32 at 12
        er = sum(f for idx, vt, fn, a, f, g in got if idx == 9 and a == B.ENERGY)    # a damage-type pair: the type at 12, the amount (float) at 16
        rr = sum(f for idx, vt, fn, a, f, g in got if idx == 9 and a == B.RADIATION)
        wt = sum(g for idx, vt, fn, a, f, g in got if idx == 4)                      # a float property: the float at 12
        val = sum(a for idx, vt, fn, a, f, g in got if idx == 5)
        if (dr, round(er), round(rr), round(wt, 2), val) != (row["dr"], row["er"], row["rr"], round(row["weight"], 2), row["value"]):
            bad.append("%s / %s: the mod adds DR %s ER %s RR %s weight %s value %s, the table says %s" % (label, name, dr, er, rr, wt, val, (row["dr"], row["er"], row["rr"], row["weight"], row["value"])))
        if (p, k) in kits.HIDDEN:
            if armo + 0x38 + k in recs:
                bad.append("%s / %s: a hidden model has a recipe" % (label, name))
            continue
        mats, perks, glob = recipe(recs[armo + 0x38 + k][1])
        want_mats = sorted((values.COMPONENTS[n], c) for n, c in row["materials"])
        want_perks = sorted(values.PERKS[x] for x in row["perks"])
        want_glob = values.UNLOCK_GLOBALS[row["unlock"]] if row["unlock"] else None
        if (mats, perks, glob) != (want_mats, want_perks, want_glob):
            bad.append("%s / %s: the recipe has %s %s %s, the table says %s %s %s" % (label, name, mats, perks, glob, want_mats, want_perks, want_glob))
    for p, (key, slot, suffix, label, piece_name, part) in enumerate(kits.PIECES):
        if p in kits.DROPPED:
            if B.piece_ids(p)[0] in recs:
                bad.append("%s: a dropped piece is still in the plugin" % label)
            continue
        armo = B.piece_ids(p)[0]
        a = dict(recs[armo][1])
        if struct.unpack_from("<f", a["DATA"], 4)[0] != 0 or struct.unpack_from("<H", a["FNAM"], 0)[0] != 0:
            bad.append("%s: the piece itself should add nothing (weight, rating)" % label)
        base = table.get((label, "Factory"))
        want = sorted((values.COMPONENTS[n], c) for n, c in base["materials"]) if base else [(B.C_STEEL, 1)]
        mats = recipe(recs[B.piece_ids(p)[3]][1])[0]
        if mats != want:
            bad.append("%s: the piece's recipe is %s, expected %s" % (label, mats, want))
    for h, name in enumerate(B.HAND_NAMES, 1):          # the frame's Hand Armor slot (1.1): the table's numbers, the index it sets and the recipe, then the default templates
        row = table[("Hand", name)]
        om = recs.get(B.HANDS_BASE + h - 1)
        if om is None:
            bad.append("hands / %s: no mod" % name)
            continue
        got = props(om[1])
        dr = sum(a for idx, vt, fn, a, f, g in got if idx == 6)
        er = sum(f for idx, vt, fn, a, f, g in got if idx == 9 and a == B.ENERGY)
        step = [(fn, a) for idx, vt, fn, a, f, g in got if idx == 7]
        if (dr, round(er), step) != (row["dr"], row["er"], [(B.HAND_FUNC, h)]):
            bad.append("hands / %s: the mod adds DR %s ER %s index %s, the table says %s %s and an index set to %d" % (name, dr, er, step, row["dr"], row["er"], h))
        mats, perks, glob = recipe(recs[B.HANDS_BASE + 0x10 + h - 1][1])
        want = (sorted((values.COMPONENTS[n], c) for n, c in row["materials"]), sorted(values.PERKS[x] for x in row["perks"]), values.UNLOCK_GLOBALS[row["unlock"]] if row["unlock"] else None)
        if (mats, perks, glob) != want:
            bad.append("hands / %s: the recipe has %s %s %s, the table says %s" % (name, mats, perks, glob, want))
    if True:                                             # 1.2: the frame's Waist slot carries what the Waist piece's model mods carried
        for i, (key, kit) in B.WAIST_KITS.items():
            row = table[("Waist", key)]
            om = recs.get(B.WAIST_BASE + i)
            if om is None:
                bad.append("waist / %s: no mod" % key)
                continue
            got = props(om[1])
            dr = sum(a for idx, vt, fn, a, f, g in got if idx == 6)
            er = sum(f for idx, vt, fn, a, f, g in got if idx == 9 and a == B.ENERGY)
            rr = sum(f for idx, vt, fn, a, f, g in got if idx == 9 and a == B.RADIATION)
            wt = sum(g for idx, vt, fn, a, f, g in got if idx == 4)
            carry = sum(f for idx, vt, fn, a, f, g in got if idx == 10 and a == kits.CARRY_WEIGHT_AV)
            step = [(fn, a) for idx, vt, fn, a, f, g in got if idx == 7]
            want = (row["dr"], row["er"], row["rr"], round(row["weight"], 2), kits.EXTRAS.get((6, kit), (0, 0.0, 0.0))[0], [(2, 4 * B.WAIST_LOOK.get(i, i))])
            if (dr, round(er), round(rr), round(wt, 2), round(carry), step) != want:
                bad.append("waist / %s: the mod has DR %s ER %s RR %s weight %s carry %s index %s, expected %s" % (key, dr, er, rr, wt, carry, step, want))
            mats, perks, glob = recipe(recs[B.WAIST_BASE + 0x10 + i][1])
            wanted = (sorted((values.COMPONENTS[n], c) for n, c in row["materials"]), sorted(values.PERKS[x] for x in row["perks"]), values.UNLOCK_GLOBALS[row["unlock"]] if row["unlock"] else None)
            if (mats, perks, glob) != wanted:
                bad.append("waist / %s: the recipe has %s %s %s, the table says %s" % (key, mats, perks, glob, wanted))
    frame = dict(recs[B.FRAME_ARMO][1])
    inc = [struct.unpack_from("<I", frame["OBTS"], 18 + 7 * i)[0] for i in range(struct.unpack_from("<I", frame["OBTS"], 0)[0])]
    if inc != [B.OMOD_BODY, B.HANDS_BASE, B.WAIST_BASE]:
        bad.append("the frame's default template installs %s, expected the body mod and the wetsuit gloves" % [hex(x) for x in inc])
    idx_models = [(struct.unpack("<H", v)[0]) for t, v in recs[B.FRAME_ARMO][1] if t == "INDX"]
    if idx_models != [0] + sorted(list(B.HAND_ADDONS) + list(B.WAIST_ADDONS)):
        bad.append("the frame lists indices %s, expected the body (0) and the hand tiers %s" % (idx_models, sorted(B.HAND_ADDONS)))
    if bad:
        sys.exit("FAIL: the plugin differs from docs/values.md:\n  " + "\n  ".join(bad[:20]))
    print("check_values: all %d models, %d pieces and the frame's hands match docs/values.md (resistances, weight, materials, perks, unlocks, the default glove)" % (len(kits.models()), len([p for p in range(len(kits.PIECES)) if p not in kits.DROPPED])))


if __name__ == "__main__":
    main()
