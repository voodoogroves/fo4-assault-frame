"""The model table of the v0.9 pieces: one source for the plugin (buildplugin.py), the first-person trimmer (make1st.py) and the build checks.

Every piece (chest front, left and right arm, left and right leg, back, waist) offers a list of models, one per robot-workbench kit that has that part, named as the robot workbench
names it, minus the side and piece (owner, 2026-12-05: "use the robot kit names, like you'd see on the robot workbench"). One row per kit; **the row's position is its number k
and ids are derived from it, so append new kits at the end and never reorder** (a kit keeps its ids in every piece, and a piece's id block has room for 24 kits).

This module has no dependencies, so any script can import it."""

# the pieces, in id order: (limb, side), body slot, model-file suffix, label (for slot and mod names), the item's own name, part (the index into a kit's names).
# The item names are plain, as other armor's, with "Assaultron" in front ("Assaultron Left Arm": the crafting menu shows only the base name and scatters bare "Left Arm" entries through the list, owner
# 2026-12-06), and the installed model's name goes in front of that ("Voltaic Assaultron Left Arm", one naming rule; prefix only). The owner tried bracketed names ("Arm (left)", commit 464ba2d) to fix
# the Pip-Boy sort and gave that up: "let the game do its thing". The frame is "Assaultron Frame" (buildplugin.py).
PIECES = (
    (("Chest", ""), 41, "Front", "Chest", "Assaultron Chest", 0),
    (("Arm", "Left"), 42, "ArmLeft", "Left Arm", "Assaultron Left Arm", 1),
    (("Arm", "Right"), 43, "ArmRight", "Right Arm", "Assaultron Right Arm", 1),
    (("Leg", "Left"), 44, "LegLeft", "Left Leg", "Assaultron Left Leg", 2),
    (("Leg", "Right"), 45, "LegRight", "Right Leg", "Assaultron Right Leg", 2),
    (("Back", ""), 56, "Back", "Back", "Assaultron Back", 3),
    (("Waist", ""), 57, "Waist", "Waist", "Assaultron Waist", 4),
)

# 1.2 (owner, 2026-12-09): the waist is on the frame, so the released Waist piece (index 6) is DROPPED: nothing is written for it (no item, mods or recipes), so a
# 1.0 save's waist disappears. Its row and its id block (0xD00 + 0x50 * 6, addons 0x900 + 0x20 * 6) stay: the ids are never reused, and the model names still count for the naming markers (prefixes() reads KITS).
DROPPED = (6,)

# key (the writehydra tier, or "plates" for the factory plates made by writebody.py), model-file prefix, and the model's name for (front, arm, leg, back, waist): None = the kit has no such part in our set.
# **The name is the robot workbench's, minus the side, the piece and the filler words (Armor, Plate, Frame)** (owner, 2026-12-06), and the variant word the workbench gives a part stays
# (Spiked, Noxious, Serrated, Toxic). The Warmonger storage waist is the workbench's second "Mid Factory Storage Armor", whose plate is Primal's waist: named for its geometry.
# Light up to Sinister (05), heavy from Savage (06) up: the right-arm metal forearm (writehydra.CUFF_BY_KIT). "fury" is the owner's one kept mix: the Merciless arm with the Grim shoulder cap, and the Barbaric back pulled in.
KITS = (
    ("plates", "AssaultPlate", ("Factory", "Factory", "Factory", "Factory", None)),
    ("c01", "AssaultActuated", ("Actuated", "Actuated", "Actuated", "Actuated", None)),
    ("c09", "AssaultVoltaic", ("Voltaic", "Voltaic", "Voltaic", "Voltaic", None)),
    ("c10", "AssaultHydra", ("Hydraulic", "Hydraulic", "Hydraulic", "Hydraulic", "Hydraulic")),
    ("w01", "AssaultRough01", ("Primal", "Primal", "Primal", "Primal", "Primal")),
    ("w02", "AssaultRough02", (None, "Grim", "Grim", None, None)),
    ("w03", "AssaultRough03", ("Cruel Spiked", "Cruel Spiked", None, "Cruel Spiked", None)),
    ("w04", "AssaultRough04", ("Wicked Spiked", "Wicked Noxious", None, "Wicked Noxious", None)),
    ("w05", "AssaultRough05", ("Sinister", "Sinister", "Sinister", "Sinister", None)),
    ("w06", "AssaultRough06", (None, "Savage", "Savage", "Savage", None)),
    ("w07", "AssaultRough07", (None, "Brutal", None, "Brutal Spiked", None)),
    ("w08", "AssaultRough08", ("Barbaric Toxic", "Barbaric Spiked", None, "Barbaric Serrated", None)),
    ("w09", "AssaultRough09", ("Merciless Serrated", "Merciless Toxic", "Merciless Serrated", "Merciless Toxic", None)),
    ("fury", "AssaultFury", (None, None, None, "Fury", None)),      # the back only (owner, 2026-12-06: the arms and the rest are not wanted); hidden from the workbench, see HIDDEN
    ("w10", "AssaultRough10", ("Warmonger Serrated", "Warmonger Serrated", "Warmonger Serrated", "Warmonger Toxic", None)),
    ("sf", "AssaultStoreFactory", ("Factory Storage", None, None, "Factory Storage", "Factory Storage")),
    ("sw", "AssaultStoreWarmonger", ("Warmonger Serrated Storage", None, None, "Warmonger Storage", "Primal Storage")),
    # 1.3 (owner, 2026-12-09): the Novatron Factory tier. The Factory plates with the Nuka-World Assaultron's own materials (writebody.py makes the models). Round 1: the chest only; the
    # other pieces join one at a time (docs/v1.3.md), then the names here change from None.
    ("novatron", "AssaultNovatron", ("Novatron", None, None, None, None)),
)
# a crafted piece starts with the Factory model installed (owner, 2026-12-06). The waist has none: the game has no plain factory waist (the Assaultron's waist choices are the two storage waists, Hydraulic,
# Primal and "No Mid Armor"; the storage waist is pouches and straps only), and a mesh-less addon as a bare default misbehaved in game, so a crafted waist starts with no model and shows nothing until one is installed.
DEFAULT_KEY = "plates"
# The riders each model adds, from the robot parts' own descriptions (the game's wording: "Melee targets bleed", "...are poisoned", "...are irradiated", "Increases Energy damage", "chance for increased
# stagger"): (piece index, kit index) -> ((effect, points), ...). On the robot each part adds its points to one shared value and a common perk reads them (docs/values.md). Used only by the rider
# prototype build (ASSAULT_RIDER_TEST=1) until the owner settles the numbers.
RIDERS = {
    (0, 2): (('energy', 2),),
    (0, 3): (('stagger', 1),),      # the robot's own rung; skipped when buildplugin.STAGGER_OWN builds our own chain instead
    (0, 6): (('bleed', 1),),
    (0, 7): (('bleed', 1),),
    (0, 11): (('rads', 1),),
    (0, 12): (('bleed', 1),),
    (0, 14): (('bleed', 1),),
    (1, 2): (('energy', 2),),
    (1, 6): (('bleed', 1),),
    (1, 7): (('poison', 1),),
    (1, 11): (('bleed', 1),),
    (1, 12): (('rads', 1),),
    (1, 14): (('bleed', 1),),
    (2, 2): (('energy', 2),),
    (2, 6): (('bleed', 1),),
    (2, 7): (('poison', 1),),
    (2, 11): (('bleed', 1),),
    (2, 12): (('rads', 1),),
    (2, 14): (('bleed', 1),),
    (3, 2): (('energy', 2),),
    (3, 12): (('bleed', 1),),
    (3, 14): (('bleed', 1),),
    (4, 2): (('energy', 2),),
    (4, 12): (('bleed', 1),),
    (4, 14): (('bleed', 1),),
    (5, 2): (('energy', 2),),
    (5, 6): (('bleed', 1),),
    (5, 7): (('poison', 1),),
    (5, 10): (('bleed', 1),),
    (5, 11): (('bleed', 1),),
    (5, 12): (('rads', 1),),
    (5, 13): (('bleed', 1),),
    (5, 14): (('rads', 1),),
}


# What each model adds beyond resistances and riders, read from the robot parts' own enchantments in DLCRobot.esm (2026-12-06): (piece index, kit index) -> (carry weight, melee damage, speed).
# Carry weight is a flat number (the robot's Fortify Carry Weight 20 / 10 / Satchel 20), melee damage is the robot's +0.05 (5%) on each arm of Actuated, Voltaic and Hydraulic, speed is the
# robot's Fortify Speed Mult 5 on the Actuated legs. **The robot's Wasteland plates reduce carrying capacity by 20 a piece; we do not** (owner, 2026-12-06: on survival the base capacity is
# about 135, so a plate outfit would leave nothing to carry). The Hydraulic chest's description says it increases capacity but its part carries none, so it gets none.
# pieces: 0 chest, 1 left arm, 2 right arm, 3 left leg, 4 right leg, 5 back, 6 waist; kits: 1 Actuated, 2 Voltaic, 3 Hydraulic, 15 Factory Storage, 16 Warmonger Storage.
CARRY_WEIGHT_AV, SPEED_MULT_AV = 0x2DC, 0x2DA      # melee damage is a perk per arm (buildplugin.melee_records); the robot's own melee actor value did nothing on the player
EXTRAS = {}
for _k, _carry in ((1, 20), (2, 20), (3, 10)):
    for _p in (3, 4, 5, 6):
        EXTRAS[(_p, _k)] = [_carry, 0.0, 0.0]
    for _p in (1, 2):
        EXTRAS[(_p, _k)] = [0, 0.05, 0.0]
    EXTRAS[(0, _k)] = [_carry, 0.0, 0.0]
EXTRAS[(0, 3)] = [0, 0.0, 0.0]                                   # the Hydraulic chest carries no capacity of its own
EXTRAS[(6, 1)] = [0, 0.0, 0.0]                                   # no Actuated or Voltaic waist exists
EXTRAS[(6, 2)] = [0, 0.0, 0.0]
for _p in (3, 4):
    EXTRAS[(_p, 1)][2] = 5.0                                     # the Actuated legs: +5 speed
for _k in (15, 16):
    for _p in (0, 5, 6):
        EXTRAS[(_p, _k)] = [20, 0.0, 0.0]

# Models that exist but have no workbench recipe, so the armor workbench does not list them; their loose mod can still be given by the console (owner, 2026-12-06: Fury's back).
HIDDEN = {(5, 13)}

# Models with a chance to stagger a melee target (buildplugin.stagger_records): the Hydraulic chest. The robot's own stagger rung did not fire for the player in testing (2026-12-06).
STAGGER = {(0, 3)}

MAX_KITS = 24


def models():
    """Every (piece index, kit index, limb, side, slot, label, workbench name, model file stem)."""
    out = []
    for p, ((limb, side), slot, suffix, label, name, part) in enumerate(PIECES):
        if p in DROPPED:
            continue
        for k, (key, prefix, names) in enumerate(KITS):
            if names[part] is not None:
                out.append((p, k, limb, side, slot, label, names[part], prefix + suffix))
    return out


def arm_models():
    """The model-file stems of every arm model: each needs a trimmed first-person file `<stem>_1st.nif` (owner, 2026-12-05)."""
    return [m[7] for m in models() if m[2] == "Arm"]


def prefixes():
    """The distinct model names in a stable order (first appearance across the kits, then the parts): each is a naming-rule prefix with a marker keyword."""
    out = []
    for key, prefix, names in KITS:
        for n in names:
            if n is not None and n not in out:
                out.append(n)
    return out


def default_kit():
    """The kit index a crafted piece starts with."""
    return next(k for k, row in enumerate(KITS) if row[0] == DEFAULT_KEY)


if len(KITS) > MAX_KITS:
    raise SystemExit("FAIL: more kits than a piece's id block holds (%d)" % MAX_KITS)
