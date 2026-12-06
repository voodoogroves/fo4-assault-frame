"""The model table of the v0.9 pieces: one source for the plugin (buildplugin.py), the first-person trimmer (make1st.py) and the build checks.

Every piece (chest front, left and right arm, left and right leg, back, waist) offers a list of models, one per robot-workbench kit that has that part, named as the robot workbench
names it, minus the side and piece (owner, 2026-12-05: "use the robot kit names, like you'd see on the robot workbench"). One row per kit; **the row's position is its number k
and ids are derived from it, so append new kits at the end and never reorder** (a kit keeps its ids in every piece, and a piece's id block has room for 24 kits).

This module has no dependencies, so any script can import it."""

# the pieces, in id order: (limb, side), body slot, model-file suffix, label, part (the index into a kit's names)
PIECES = (
    (("Chest", ""), 41, "Front", "Chest", 0),
    (("Arm", "Left"), 42, "ArmLeft", "Left Arm", 1),
    (("Arm", "Right"), 43, "ArmRight", "Right Arm", 1),
    (("Leg", "Left"), 44, "LegLeft", "Left Leg", 2),
    (("Leg", "Right"), 45, "LegRight", "Right Leg", 2),
    (("Back", ""), 56, "Back", "Back", 3),
    (("Waist", ""), 57, "Waist", "Waist", 4),
)

# key (the writehydra tier, or "plates" for the factory plates made by writebody.py), model-file prefix, and the workbench name for (front, arm, leg, back, waist): None = the kit has no such part in our set.
# Light up to Sinister (05), heavy from Savage (06) up: the right-arm metal forearm (writehydra.CUFF_BY_KIT). "fury" is the owner's one kept mix: the Merciless arm with the Grim shoulder cap, and the Barbaric back pulled in.
KITS = (
    ("plates", "AssaultPlate", ("Factory Armor", "Factory Armor", "Factory Armor", "Factory Armor", None)),
    ("c01", "AssaultActuated", ("Actuated Frame", "Actuated Frame", "Actuated Frame", "Actuated Frame", None)),
    ("c09", "AssaultVoltaic", ("Voltaic Frame", "Voltaic Frame", "Voltaic Frame", "Voltaic Frame", None)),
    ("c10", "AssaultHydra", ("Hydraulic Frame", "Hydraulic Frame", "Hydraulic Frame", "Hydraulic Frame", "Hydraulic Frame")),
    ("w01", "AssaultRough01", ("Primal Plate", "Primal Plate", "Primal Plate", "Primal Plate", "Primal Plate")),
    ("w02", "AssaultRough02", (None, "Grim Plate", "Grim Plate", None, None)),
    ("w03", "AssaultRough03", ("Cruel Spiked Plate", "Cruel Spiked Plate", None, "Cruel Spiked Plate", None)),
    ("w04", "AssaultRough04", ("Wicked Spiked Plate", "Wicked Noxious Plate", None, "Wicked Noxious Plate", None)),
    ("w05", "AssaultRough05", ("Sinister Plate", "Sinister Plate", "Sinister Plate", "Sinister Plate", None)),
    ("w06", "AssaultRough06", (None, "Savage Plate", "Savage Plate", "Savage Plate", None)),
    ("w07", "AssaultRough07", (None, "Brutal Plate", None, "Brutal Spiked Plate", None)),
    ("w08", "AssaultRough08", ("Barbaric Toxic Plate", "Barbaric Spiked Plate", None, "Barbaric Serrated Plate", None)),
    ("w09", "AssaultRough09", ("Merciless Serrated Plate", "Merciless Toxic Plate", "Merciless Serrated Plate", "Merciless Toxic Plate", None)),
    ("fury", "AssaultFury", (None, "Fury Plate", None, "Fury Plate", None)),
    ("w10", "AssaultRough10", ("Warmonger Serrated Plate", "Warmonger Serrated Plate", "Warmonger Serrated Plate", "Warmonger Toxic Plate", None)),
    # the storage parts: "Front/Rear/Mid Factory Storage Armor", then the Warmonger ones; the Warmonger waist is the workbench's second "Mid Factory Storage Armor" (the Wasteland model; the suffix tells them apart)
    ("sf", "AssaultStoreFactory", ("Factory Storage Armor", None, None, "Factory Storage Armor", "Factory Storage Armor")),
    ("sw", "AssaultStoreWarmonger", ("Warmonger Serrated Storage Plate", None, None, "Warmonger Storage Plate", "Factory Storage Armor (Wasteland)")),
)
MAX_KITS = 24


def models():
    """Every (piece index, kit index, limb, side, slot, label, workbench name, model file stem)."""
    out = []
    for p, ((limb, side), slot, suffix, label, part) in enumerate(PIECES):
        for k, (key, prefix, names) in enumerate(KITS):
            if names[part] is not None:
                out.append((p, k, limb, side, slot, label, names[part], prefix + suffix))
    return out


def arm_models():
    """The model-file stems of every arm model: each needs a trimmed first-person file `<stem>_1st.nif` (owner, 2026-12-05)."""
    return [m[7] for m in models() if m[2] == "Arm"]


if len(KITS) > MAX_KITS:
    raise SystemExit("FAIL: more kits than a piece's id block holds (%d)" % MAX_KITS)
