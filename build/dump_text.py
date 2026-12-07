#!/usr/bin/env python3
"""Dump every name and description the built plugin carries into one markdown file, for the owner to read and edit.

  python3 -I dump_text.py assaultron-armor.esp OUT.md

Edits to the markdown are applied by hand to buildplugin.py / docs/values.md ("Robot effect" column) / kits.py; this script only reads."""
import os
import struct
import sys

sys.path.insert(0, "/home/deck/Repos/Rhodes/scripts/esp")
from esp import records, edid  # noqa: E402


def zs(d):
    return d.rstrip(b"\0").decode("cp1252", "replace")


def main(esp, out):
    recs = {}
    for sig, fid, subs in records(esp, {"ARMO", "OMOD", "COBJ", "KYWD", "PERK", "ENCH", "MISC", "INNR"}):
        d = {}
        for t, x in subs:
            d.setdefault(t, x)
        recs[fid] = (sig, d)
    name = lambda d: zs(d["FULL"]) if "FULL" in d and len(d["FULL"]) != 4 else ""
    desc = lambda d: zs(d["DESC"]) if "DESC" in d and len(d["DESC"]) > 4 else ""
    sections = {"Tab and slots": [], "Frame and pieces": [], "Models": [], "Frame modules": [], "Paints": [], "Linings": [], "Hidden perks and effects": [], "Loose mods (the item in your inventory)": []}
    for fid, (sig, d) in sorted(recs.items()):
        e = zs(d["EDID"]) if "EDID" in d else ""
        n, ds = name(d), desc(d)
        row = (e, n, ds)
        if sig == "KYWD" and n:
            sections["Tab and slots"].append(row)
        elif sig == "ARMO":
            sections["Frame and pieces"].append(row)
        elif sig == "OMOD" and e.startswith("AssaultPiece"):
            sections["Models"].append(row)
        elif sig == "OMOD" and e.startswith("AssaultChassis_"):
            sections["Frame modules"].append(row)
        elif sig == "OMOD" and (e.startswith("AssaultPaint") or e.startswith("AssaultBody")):
            sections["Paints"].append(row)
        elif sig == "OMOD":
            sections["Linings"].append(row)
        elif sig in ("PERK", "ENCH") and n:
            sections["Hidden perks and effects"].append(row)
        elif sig == "MISC" and n:
            sections["Loose mods (the item in your inventory)"].append(row)
    lines = ["# Every name and description in the mod", "",
             "Generated from the built plugin (`build/dump_text.py`), %s. Edit the **Name** and **Description** columns and tell the assistant; it applies them to the build. "
             "Model descriptions are the robot part's own wording from `docs/values.md` plus our numbers; linings are vanilla's text." % __import__("datetime").date.today(), ""]
    for title, rows in sections.items():
        if not rows:
            continue
        lines += ["## %s (%d)" % (title, len(rows)), "", "| Id (EDID) | Name | Description |", "|---|---|---|"]
        for e, n, ds in rows:
            lines.append("| %s | %s | %s |" % (e, n.replace("|", "/"), ds.replace("|", "/")))
        lines.append("")
    open(out, "w", encoding="utf-8").write("\n".join(lines))
    print(out, sum(len(r) for r in sections.values()), "rows")


main(sys.argv[1], sys.argv[2])
