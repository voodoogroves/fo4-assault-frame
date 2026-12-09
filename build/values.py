"""Read docs/values.md, the owner's table of what every piece model adds and costs (the spec: edited by the owner, read by the build).

  rows() -> {(piece label, model name): dict(dr, er, rr, weight, value, materials, perks, unlock)}

A blank DR / ER / RR / weight / value cell means 0 (nothing added). `materials` is [(component, count)], `perks` [(perk, rank)], `unlock` 'Construction', 'Wasteland' or ''."""
import os
import re

TABLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "values.md")
PIECE_LABELS = ("Chest", "Left Arm", "Right Arm", "Left Leg", "Right Leg", "Back", "Waist", "Hand")

# the components the robot recipes use (Fallout4.esm), by the name the table uses
COMPONENTS = {"steel": 0x1FABD, "rubber": 0x1FAB9, "ceramic": 0x1FA9A, "adhesive": 0x1FAA5, "screws": 0x3D294, "copper": 0x1FA9C, "aluminum": 0x1FA91, "cloth": 0x1223C7, "circuitry": 0x1FA9B, "nuclear": 0x1FAB3, "fiberoptics": 0x1FAA0}
# the perk ranks the robot recipes ask for (HasPerk): Armorer 1 to 4, Science 1 to 4, Blacksmith 1 to 3, Robotics Expert 1 to 3
PERKS = {("Armorer", 1): 0x0004B254, ("Armorer", 2): 0x0004B255, ("Armorer", 3): 0x0004B256, ("Armorer", 4): 0x001797EA,
         ("Science", 1): 0x000264D9, ("Science", 2): 0x000264DA, ("Science", 3): 0x000264DB, ("Science", 4): 0x0016578F,
         ("Blacksmith", 1): 0x0004B253, ("Blacksmith", 2): 0x0004B26A, ("Blacksmith", 3): 0x000264D8,
         ("Robotics Expert", 1): 0x0004D889, ("Robotics Expert", 2): 0x00065E64, ("Robotics Expert", 3): 0x001ACF96}
# the robot workbench's own unlock globals (DLCRobot.esm; its ids, with the 02 of our third master): Construction (the Actuated, Voltaic and Hydraulic frames), Wasteland (the plate kits)
# "Nuka-World" (1.3): `co_DLC04Bot_Torso_Nukatron_Global` `010496F6` in DLCNukaWorld.esm, our fourth master (03): set to 1 when the player first picks up a Nuka-World robot part
UNLOCK_GLOBALS = {"Construction": 0x0200DE32, "Wasteland": 0x02002A74, "Nuka-World": 0x030496F6}


def _number(cell, default=0.0):
    cell = cell.strip()
    return float(cell) if cell else default


def rows(path=TABLE):
    out = {}
    for line in open(path, encoding="utf-8").read().split("\n"):
        c = [x.strip() for x in line.split("|")]
        if len(c) < 15 or c[1] not in PIECE_LABELS:
            continue
        # | Piece | Model | DR | ER | RR | Weight | Value | Robot effect | Ours | Materials | Perks | Robot unlock | Earliest level | Note |
        piece, model = c[1], c[2]
        mats = []
        for part in [p for p in c[10].split(",") if p.strip()]:
            n, name = re.match(r"(\d+)\s+(\w+)", part.strip()).groups()
            if name not in COMPONENTS:
                raise SystemExit("FAIL: values.md: %s / %s asks for an unknown material '%s'" % (piece, model, name))
            mats.append((name, int(n)))
        perks = []
        for part in [p for p in c[11].split("+") if p.strip() and p.strip().lower() != "none"]:
            m = re.match(r"([A-Za-z ]+?)\s+(\d)$", part.strip())
            if not m or (m[1], int(m[2])) not in PERKS:
                raise SystemExit("FAIL: values.md: %s / %s asks for an unknown perk '%s'" % (piece, model, part.strip()))
            perks.append((m[1], int(m[2])))
        unlock = c[12] if c[12] in UNLOCK_GLOBALS else ""
        out[(piece, model)] = dict(dr=int(_number(c[3])), er=int(_number(c[4])), rr=int(_number(c[5])), weight=_number(c[6]), value=int(_number(c[7])),
                                   materials=mats, perks=perks, unlock=unlock, effect=c[8])
    return out
