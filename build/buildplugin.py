#!/usr/bin/env python3
"""Build assaultron-armor.esp, the v0.9 plugin (the piece-based design, docs/archive/v0.9.md). Standard library only.

  python3 -I buildplugin.py OUT.esp

A light plugin with Fallout4.esm, DLCCoast.esm (the Marine wetsuit's gloves addon and slots) and DLCRobot.esm (paint swaps, the recipe's unlock) as masters.

**The frame** is the Assaultron's own metal body as underarmor (slots 33 to 40, via the wetsuit's slots): paint only, with some poison and radiation resistance and base defenses.
**Seven pieces** are each their own armor item over it: Chest (the front plate, slot 41), Left and Right Arm (42, 43), Left and Right Leg (44, 45), Back (56) and Waist (57). Each has a
**Model** slot (one workbench mod per robot-workbench kit that has that part; `kits.py` is the table) and, for the chest, arms and legs, its own **Lining** slot (the vanilla metal
armor linings, cloned at build time). Model files come from writebody.py and writehydra.py (Meshes\\assaultron-armor\\Armor\\<name>.nif), first-person arms from make1st.py.

**Ids are derived, never counted** (the 0.8 plugin counted them and ran out of room): see the layout below. A kit keeps its number k in every piece, so appending a kit changes no id.
The 0.8 whole-frame Armor options, their hit effects and the old frame records are gone (owner, 2026-12-06: fresh start); the builder that made them is kept for reference in
`reference/buildplugin_pre0.9.py` and is not run.

Id layout (light plugin: object ids 0x800 to 0xFFF, written here as 0x04000800 and up, the 04 being our file's own number among four masters):
  0x800..0x81F  frame: ARMO 800, its body addon 801, the base recipe 802; keywords: paint AP 808, paint MA 809, lining attach points 80A..80E (chest, left arm, right arm, left leg, right leg)
  0x810..0x812  the frame's built-in body mod: attach point 810, mod association keyword 811, the mod (OMOD) 812 (+2 Strength; no loose mod, so it cannot be removed)
  0x813..0x81F  the frame's module slot: attach point 813, modules 814..817 (Null, Tesla Coils, Radiation Coils, Infiltration Systems), their loose mods 818..81B, recipes 81C..81F
  0x830..0x84F  paint mods (18 of 32),   0x850..0x86F  their recipes
  0x880..0x8FF  built-in effects: 0x89B..0x89D the Novatron set perk, effect and enchantment (1.3); the rest reserved
  0x900..0x9DF  piece addons: 32 per piece (piece p at 0x900 + 0x20 * p, kit k at + k)
  0xA00..0xAFF  lining mods,  0xB00..0xBFF their loose mods,  0xC00..0xCFF their recipes (52 of 256 each)
  0xD00..0xF2F  pieces: 0x50 per piece (piece p at 0xD00 + 0x50 * p): +0 ARMO, +1 model attach point, +2 model mod keyword, +3 piece recipe,
                +0x08 + k model mod (OMOD), +0x20 + k its loose mod (MISC), +0x38 + k its recipe (COBJ)
  0xF30..0xF6F  naming-rule marker keywords (one per distinct model name, 64 of them),  0xF70  the naming rule (INNR)
  0xF71         the "Assaultron" recipe tab at the chemistry station (a category keyword)
  0xF72, 0xF74  the frame's Hand Armor slot (1.1): attach point F72, mod keyword F74; 0xF80..0xF97 its hand mods (omods +0..7, loose mods +8..F, recipes +0x10..0x17)
  0x9E0..0x9E3  the hand tiers' own addons (one per tier that has a model of its own)
  0xFA0..0xFBF  the Hydraulic Hand's own paint swaps (MSWP, one per paint at 0xFA0 + the paint's place in PAINTS; handpaint.py)
  0xF76 free, 0xF77..0xF7D Novatron set keywords (1.3), 0xF7E..0xF7F, 0xF98..0xF9F  free
"""
import os
import struct
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/home/deck/Repos/Rhodes/scripts/esp")
from esp import records, edid  # noqa: E402
import handpaint  # noqa: E402
import kits  # noqa: E402
import values  # noqa: E402

DATA_DIR = Path.home() / ".local/share/Steam/steamapps/common/Fallout 4/Data"
GAME = DATA_DIR / "Fallout4.esm"
COAST = DATA_DIR / "DLCCoast.esm"
ASSAULT_BUILD = Path(os.environ.get("ASSAULT_BUILD", str(Path.home() / "Games/assault-build")))

FORM_VERSION = 131
OWN = 0x04000000                          # our file's number: four masters before it (1.3 added DLCNukaWorld.esm; a light plugin's saved ids are the low 12 bits, so nothing in a save moves)
HUMAN = 0x00013746                        # RNAM: Human race
OTHER_RACES = (0x000EAFB6, 0x000E8D09, 0x0010BD65)       # as the Chinese Stealth addon lists
OBJECT_TYPE_ARMOR = 0x000F4AE9            # keyword
BOUNDS = bytes.fromhex("8bffe4ff8bff75001c007500")
PREVIEW = 0x00248D73                      # PTRN, as the Chinese Stealth armor
NO_HASHES = bytes.fromhex("0400000000000000000000000000000000000000")
DNAM_ADDON = bytes.fromhex("000000000200001700000000")
FRAME_GROUND = "assaultron-armor\\AssaultFrameGO.nif"           # the frame's ground and workbench model (make_ground.py)
WETSUIT_GLOVES = 0x0103A554                            # DLC03_AACombatUnderArmorGloves: Far Harbor's own gloves addon, worn with the frame's body
WETSUIT_ADDONS = (0x0103A553, 0x0103A554)              # its body and gloves addons: the slots the frame claims are read from these
ENERGY, RADIATION, POISON_DT = 0x00060A81, 0x00060A85, 0x00060A84      # damage types: energy, radiation exposure, poison
FRAME_STATS = (150, 6.0, 10, 500)                      # value, weight, damage and energy rating, radiation: the bare frame. Radiation 500 is the damaged Hazmat Suit's (the intact one is 1000: immune); owner, 2026-12-06
POISON_RESIST = 25                                     # on the frame itself (owner)
FRAME_DESCRIPTION = "An Assaultron's metal body as a suit of underarmor. Mods and color selectable at the armor workbench."      # the owner's wording, 2026-12-07
LOOSE_OBND, LOOSE_PTRN, LOOSE_KEYWORD = bytes.fromhex("f2fffcff00000e0005000700"), 0x00248769, 0x00135C17      # a loose mod as vanilla's: crate model, object-type-mod keyword, 20 caps, half a pound
LOOSE_MODEL = "Props\\ModsPartBox\\ModCrate.nif"
LOOSE_MODT = bytes.fromhex("0400000004000000000000000200000001000000a694eaf564647300ccd97ad77ff8ec9664647300")
C_STEEL, C_RUBBER, C_CERAMIC, C_ADHESIVE = 0x1FABD, 0x1FAB9, 0x1FA9A, 0x1FAA5
WORKBENCH_CHEMLAB, RECIPE_UTILITY = 0x102158, 0x6980C
PERK_ARMORER_1 = 0x0004B254
GLOBAL_BODY_LEGS, GLOBAL_BODY_ARMS = 0x02004455, 0x0200416D      # co_DLC01Bot_Legs_Assaultron_Global, co_DLC01Bot_Arm_Assaultron_Global: what the robot's own Assaultron body recipes ask (torso and left arm ask for none); replaces the DLC01MQ01 stage 3000 check (owner, 2026-12-06)
QUEST_ROBOT_WORKBENCH, STAGE_ROBOT_WORKBENCH = 0x02000806, 3000        # DLC01MQ01 in DLCRobot.esm: the robot workbench is craftable
C_CIRCUITRY, C_ALUMINUM = 0x1FA9B, 0x1FA91
BASE_COMPONENTS = ((C_RUBBER, 9), (C_CIRCUITRY, 1), (C_CERAMIC, 5), (C_ALUMINUM, 14), (C_ADHESIVE, 4))      # the frame's cost: the robot's own Assaultron torso, legs and two arm recipes added up (DLCRobot.esm, owner 2026-12-06)
PLACEHOLDER_COMPONENTS = ((C_STEEL, 1),)               # the waist piece, which has no factory model to take a cost from: one steel (owner, 2026-12-06)

# the paint colours: a material-swap record each in DLCRobot.esm (the robot workbench's own), the armor property MaterialSwaps (index 13), add
ROBOT_MSWP = 0x02000000
PAINTS = (("Original", "Original Finish", None, "Default; dark weathered metal."),
          ("NoPaint", "No Paint", 0x00FE64, "The workbench's unpainted look."),
          ("GrayDk", "Dark Gray Paint", 0x00AE2D, ""), ("Brown", "Brown Paint", 0x00AE2C, ""), ("Black", "Black Paint", 0x00AE2B, ""),
          ("GreenDk", "Dark Green Paint", 0x00AE27, ""), ("Pink", "Pink Paint", 0x0103CA, ""), ("Yellow", "Yellow Paint", 0x00AE37, ""),
          ("White", "White Paint", 0x00AE29, ""), ("Red", "Red Paint", 0x00AE35, ""), ("Orange", "Orange Paint", 0x00AE34, ""),
          ("Manila", "Manila Paint", 0x00AE31, ""), ("Gray", "Gray Paint", 0x00AE30, ""), ("GreenOlive", "Olive Green Paint", 0x00AE2E, ""),
          ("BlueLt", "Light Blue Paint", 0x00AE2F, ""), ("BlueDk", "Dark Blue Paint", 0x00AE32, ""), ("Blue", "Blue Paint", 0x00AE36, ""),
          ("Aqua", "Aqua Paint", 0x00AE33, ""),
          # 1.3 round 3: the Nuka-World Assaultron's own swap (`DLC04Spacebots`, DLCNukaWorld.esm, our fourth master 03): the frame body and the Factory plates take it; the Novatron pieces name the
          # materials directly and the other kits use other materials, so it does not reach them. A full form id (the robot paints are ids inside DLCRobot.esm).
          ("Novatron", "Novatron Paint", 0x030170C3, "The Nuka-World Assaultron's look: the frame and the plates."))

# ---- ids (see the layout in the docstring) ----
FRAME_ARMO, FRAME_BODY_ARMA, BASE_RECIPE = OWN + 0x800, OWN + 0x801, OWN + 0x802
AP_PAINT, MA_PAINT = OWN + 0x808, OWN + 0x809
AP_CHEST, AP_LARM, AP_RARM, AP_LLEG, AP_RLEG = (OWN + 0x80A + i for i in range(5))
AP_BODY, MA_BODY, OMOD_BODY = OWN + 0x810, OWN + 0x811, OWN + 0x812      # the frame's built-in body mod (+2 Strength): attach point, mod association keyword, the mod
AP_CHASSIS = OWN + 0x813                                  # the frame's module slot (owner, 2026-12-06): Null, Tesla Coils, Radiation Coils, Infiltration Systems (later)
OMOD_CHASSIS, MISC_CHASSIS, COBJ_CHASSIS = OWN + 0x814, OWN + 0x818, OWN + 0x81C      # four each: Null 0, Tesla Coils 1, Radiation Coils 2, Infiltration Systems 3 (not built)
ROBOT_TESLA, ROBOT_RADIATION = 0x02007082, 0x02007083
INFILTRATION_ENCH = OWN + 0x896                           # our own constant enchantment: the Chinese Stealth Suit's two effects (0.8's Infiltrator field, verified there)     # DLC01EnchBot_Cloak_EMP and _Radiation in DLCRobot.esm: the robot torso's own field enchantments, used as they are
# name, description, enchantment, materials (the robot torso mods' own recipes, DLCRobot.esm), perks as (name, rank)
CHASSIS_MODS = (("Default", "No module installed.", None, (), ()),
                ("Tesla Coils", "Deals Energy damage to nearby enemies.", ROBOT_TESLA, (("circuitry", 1), ("ceramic", 1), ("aluminum", 2), ("adhesive", 3), ("copper", 4)), (("Robotics Expert", 2), ("Science", 1))),
                ("Radiation Coils", "Deals Radiation damage to nearby enemies.", ROBOT_RADIATION, (("rubber", 3), ("circuitry", 2), ("aluminum", 1), ("adhesive", 4), ("nuclear", 4)), (("Robotics Expert", 1),)),
                ("Infiltration Systems", "Stealth field: 50% Chameleon while sneaking, with more than 1 action point. Moving while sneaking drains 2 action points.", INFILTRATION_ENCH,
                 (("rubber", 2), ("circuitry", 4), ("aluminum", 2), ("adhesive", 3), ("fiberoptics", 1)), (("Robotics Expert", 1),)))      # the robot's Stealth Field recipe (it has no stealth recipe of its own)
MODULE_PREFIX = {"Tesla Coils": "Tesla", "Radiation Coils": "Radiation", "Infiltration Systems": "Infiltration"}      # the installed module's word goes in front of the frame's name, as a model's does on a piece
STRENGTH = 0x2C2                                          # the Strength actor value (the ActorValues property, proven by the rider values)
FRAME_STRENGTH = 2.0                                      # owner, 2026-12-06
OMOD_PAINT, COBJ_PAINT = OWN + 0x830, OWN + 0x850
MSWP_GUARD = OWN + 0xFBF      # the Novatron paint's swap for the Construction kit material (1.3; the last of the hand swap block)
MSWP_HAND = OWN + 0xFA0       # the Hydraulic Hand's paint swaps: one MSWP per paint (handpaint.HAND_PAINT)
ADDON_BASE, PIECE_BASE = OWN + 0x900, OWN + 0xD00
OMOD_LINING, MISC_LINING, COBJ_LINING = OWN + 0xA00, OWN + 0xB00, OWN + 0xC00
ADDON_BLOCK, PIECE_BLOCK = 0x20, 0x50
LINING_MAX = 0x100
NAMING_MARKER_BASE, NAMING_ID = OWN + 0xF30, OWN + 0xF70
RECIPE_CATEGORY = OWN + 0xF71                              # our own tab at the chemistry station (owner, 2026-12-06: not under Utility), a recipe-category keyword laid out as vanilla's RecipeUtility (as PAX does)
# The rider prototype (owner, 2026-12-06; build with ASSAULT_RIDER_TEST=1, off by default): the frame adds the robot's own common perk (one perk, one spell with a ladder of effects each gated by
# GetValue(<value>) >= N) and the robot's energy perk, and each model adds the points the robot's part adds to the shared values. Our ids: effects from 0x880.
# Round 1 put the add-perk enchantment on the frame item (EITM): the points landed (the value read 10 with six Voltaic pieces) but the perk did not act. The frame has mod slots, so it has instance data
# and its built-in enchantment is probably ignored. Round 2: every model that adds points also carries the enchantment through its mod's Enchantments property, as 0.8 did and as the robot's parts do.
AP_HANDS, MA_HANDS, HANDS_BASE = OWN + 0xF72, OWN + 0xF74, OWN + 0xF80      # the frame's Hand Armor slot (1.1): attach point, mod keyword, and its hand mods (omods +0..7, loose +8..F, recipes +0x10..0x17)
HAND_NAMES = ("Factory Hand", "Primal Hand", "Sinister Hand", "Hydraulic Hand")      # tier h = 1..4: the 1.0 wetsuit gloves (default, adds nothing), then the robot's own hand armors
HAND_MODELS = {2: "AssaultHandsPrimal", 3: "AssaultHandsSinister", 4: "AssaultHandsHydraulic"}      # hand tier -> the model written by writehands.py (a complete pair of hands); a tier not listed draws the wetsuit gloves
HANDS_ADDON = OWN + 0x9E0                  # their addons: 0x9E0 + tier - 1
HAND_ADDONS = {h: (HANDS_ADDON + h - 1 if h in HAND_MODELS else WETSUIT_GLOVES) for h in range(1, 5)}      # tier -> the addon the frame draws for it
# The 1.2 waist on the frame (docs/v1.2.md): a Waist slot beside the hands, both feeding one AddonIndex by ADD (the two-slot test passed in
# game 2026-12-09). The hand mods ADD their tier (1 to 4); a waist mod adds 4 x its number, so a hand plus waist w lands on hand + 4w. Each such index lists a combined hand-and-waist addon (writewaist.py).
# Rounds so far (step 3): Hydraulic Waist, Primal Waist, Factory Storage Waist, Primal Storage Waist. Ids: attach point F73, keyword F75, waist mods from FC0 (omods +0..4, loose +8.., recipes +0x10..), combined addons 0x9F0 + 4 (w - 1) + (h - 1).
AP_WAIST, MA_WAIST, WAIST_BASE = OWN + 0xF73, OWN + 0xF75, OWN + 0xFC0
WAIST_NAMES = ("Standard Torso", "Hydraulic Waist", "Primal Waist", "Factory Storage Waist", "Primal Storage Waist", "Novatron Torso")                      # waist 0 (the default, adds nothing) and 1; the rest come one round each
WAIST_MODEL_WORDS = {1: "HydraWaist", 2: "PrimalWaist", 3: "FactoryStorageWaist", 4: "PrimalStorageWaist"}                              # waist -> the model name's word (writewaist.WAISTS)
COMBO_ADDONS = OWN + 0x9F0
WAIST_ADDONS = {h + 4 * w: COMBO_ADDONS + 4 * (w - 1) + h - 1 for w in WAIST_MODEL_WORDS for h in range(1, 5)}      # look index -> the combined addon
COMBO_MODELS = {COMBO_ADDONS + 4 * (w - 1) + h - 1: "AssaultHands%s%s" % (("Factory", "Primal", "Sinister", "Hydraulic")[h - 1], word) for w, word in WAIST_MODEL_WORDS.items() for h in range(1, 5)}
HAND_FUNC = 2                                  # 0 sets the AddonIndex, 2 adds into it
RIDER_TEST = os.environ.get("ASSAULT_RIDER_TEST", "1") == "1"      # on by default since 2026-12-06 (owner: bleed, radiation and poison landed in game); ASSAULT_RIDER_TEST=0 builds without
RIDER_AV = {"bleed": 0x02001254, "poison": 0x02001257, "rads": 0x02001256, "energy": 0x02001292, "stagger": 0x020012A3}      # DLC01Bot_*_AV in DLCRobot.esm (our third master)
RIDER_PERKS = (0x0200128C, 0x02001291)                    # DLC01Bot_CommonArmorPerk and DLC01Bot_EnergyDamagePerk
ADD_PERK_EFFECT, ADD_PERK_ENCH, VANILLA_PERK = 0x001F4423, 0x001F4425, 0x001F4166      # vanilla's add-a-perk effect and enchantment, and the perk the effect names (swapped for ours)
RIDER_MGEF, RIDER_ENCH = OWN + 0x882, OWN + 0x884
# Melee damage (owner, 2026-12-06): the robot's own Fortify Melee Damage effect (actor value 0x2DE, which has no record in the game and no console name) did nothing on the dummy, so each arm model
# adds one hidden perk instead, a copy of Big Leagues' melee entry at x1.05 (the arm's 5%); left and right arm each have their own perk, so two arms stack to about 10%.
# ids: perks 0x890, 0x891; their add-perk effects 0x892, 0x893; their enchantments 0x894, 0x895.
MELEE_PERKS, MELEE_MGEFS, MELEE_ENCHS = (OWN + 0x890, OWN + 0x891), (OWN + 0x892, OWN + 0x893), (OWN + 0x894, OWN + 0x895)
BIG_LEAGUES = 0x0004A0B5
# Stagger (owner, 2026-12-06): the robot's own stagger rung (15% a hit through its value ladder) showed no stagger in about 25 baton hits on a Protectron that a Power Fist power attack does stagger, so the
# Hydraulic chest takes 0.8's delivery instead: our own perk (entry point 51, apply combat hit spell, melee weapons) and hit spell holding vanilla's legendary Staggering effect (the melee entry of
# `0023AD16`, magnitude 4) at the robot's 15% chance. ids: spell 0x897, perk 0x898, add-perk effect 0x899, enchantment 0x89A.
STAGGER_SPELL, STAGGER_PERK, STAGGER_MGEF, STAGGER_ENCH = OWN + 0x897, OWN + 0x898, OWN + 0x899, OWN + 0x89A
# 1.3 Novatron set bonus: a hidden perk (x1.25 damage) given by the Novatron Torso's enchantment, live only while all seven set keywords are worn: one per Novatron piece (0xF77 + piece 0..5) and the torso (0xF7D)
NOVA_PERK, NOVA_MGEF, NOVA_ENCH = OWN + 0x89B, OWN + 0x89C, OWN + 0x89D
NOVA_SET_KW, NOVA_TORSO_KW = OWN + 0xF77, OWN + 0xF7D
NOVA_DAMAGE = 1.25
WORN_HAS_KEYWORD = 682
HIT_SPELL, LEGENDARY_STAGGER, HAS_KEYWORD = 0x0014615A, 0x0023AD16, 560
STAGGER_OWN = os.environ.get("ASSAULT_STAGGER_OWN", "0") == "1"      # off: the Hydraulic chest uses the robot's own stagger rung (one perk and spell for every rider). On: our own chain below, which worked on a clean save at 100% (2026-12-06); kept as the fallback.
STAGGER_CHANCE = float(os.environ.get("ASSAULT_STAGGER_CHANCE", "15"))      # 15 is the robot's; a test build sets 100 to see whether the effect fires at all
WEAPON_TYPE_UNARMED = 0x0005240E
INNR_ARMOR = 0x1D                                        # UNAM: the naming rules are for armor (value read from vanilla dn_Clothes, dn_CommonArmor and dn_PowerArmor)
BASE_RULE_INDEX = 0x2710                                 # YNAM of the rule for the item's own name, as in vanilla

# the lining slots: (slot name, edid part, attach point, which vanilla metal armor linings fit it, the piece that hosts it)
LINING_SLOTS = (("Chest", "Chest", AP_CHEST, ("Torso_",), ("Chest", "")),
                ("Left Arm", "LArm", AP_LARM, ("LimbArm_", "Limb_"), ("Arm", "Left")), ("Right Arm", "RArm", AP_RARM, ("LimbArm_", "Limb_"), ("Arm", "Right")),
                ("Left Leg", "LLeg", AP_LLEG, ("LimbLeg_", "Limb_"), ("Leg", "Left")), ("Right Leg", "RLeg", AP_RLEG, ("LimbLeg_", "Limb_"), ("Leg", "Right")))
LINING_EXCLUDE = {"LimbLeg_ReducedFallingDamage"}       # left out since 0.8's Hydraulic option carried falling damage; may come back as a lining or with the Hydraulic leg (docs/archive/v0.9.md)


def piece_ids(p):
    """The ids of piece p's own records: (armo, model attach point, model mod keyword, recipe)."""
    base = PIECE_BASE + PIECE_BLOCK * p
    return base, base + 1, base + 2, base + 3


def addon_id(p, k):
    return ADDON_BASE + ADDON_BLOCK * p + k


def sub(tag, data):
    return tag.encode() + struct.pack("<H", len(data)) + data


def text(tag, value):
    return sub(tag, value.encode("ascii") + b"\0")


def record(tag, formid, body, flags=0):
    return tag.encode() + struct.pack("<IIIIHH", len(body), flags, formid, 0, FORM_VERSION, 0) + body


def group(tag, recs):
    body = b"".join(recs)
    return b"GRUP" + struct.pack("<I4sIII", len(body) + 24, tag.encode(), 0, 0, 0) + body


def keyword(formid, edid_, kind, full=None):
    return record("KYWD", formid, b"".join([text("EDID", edid_), sub("CNAM", bytes.fromhex("ffff0000")), sub("TNAM", struct.pack("<I", kind))]
                                          + ([text("FULL", full)] if full else [])))


def omod_data(attach, props):
    return struct.pack("<II", 0, len(props)) + bytes(2) + b"ARMO" + bytes(2) + struct.pack("<III", attach, 0, 0) + b"".join(props)


def p_int(index, func, value):
    return struct.pack("<III", 0, func, index) + struct.pack("<II", value, 0) + bytes(4)


def p_form(index, formid):
    return struct.pack("<III", 4, 2, index) + struct.pack("<II", formid, 0x1B8) + bytes(4)


def p_float(index, func, value):
    return struct.pack("<III", 1, func, index) + struct.pack("<fI", value, 0) + bytes(4)


def p_pair(index, formid, value):
    return struct.pack("<III", 6, 2, index) + struct.pack("<If", formid, value) + bytes(4)


def loose_mod(formid, edid_, name):
    """The inventory item a removed mod becomes (a vanilla 'loose mod'); installing from it costs nothing."""
    return record("MISC", formid, b"".join([
        text("EDID", "miscmod_" + edid_), sub("OBND", LOOSE_OBND), sub("PTRN", struct.pack("<I", LOOSE_PTRN)), text("FULL", name),
        text("MODL", LOOSE_MODEL), sub("MODT", LOOSE_MODT), sub("KSIZ", struct.pack("<I", 1)), sub("KWDA", struct.pack("<I", LOOSE_KEYWORD)),
        sub("DATA", struct.pack("<if", 20, 0.5))]))


def perk_condition(perk):
    """HasPerk (the player has it), as the robot recipes."""
    c = bytes.fromhex("000000000000803fc0010000") + struct.pack("<I", perk) + bytes.fromhex("0000000002000000" + "14000000ffffffff")
    assert len(c) == 32
    return c


def global_condition(global_id):
    """GetGlobalValue(global) == 1: the robot workbench's own unlock, as its recipes ask."""
    c = bytes.fromhex("000000000000803f4a000000") + struct.pack("<I", global_id) + bytes.fromhex("000000000000000000000000ffffffff")
    assert len(c) == 32
    return c


def recipe_gates(row):
    """The recipe's conditions from a values.md row: the robot's unlock global, then each perk rank."""
    out = []
    if row["unlock"]:
        out.append(sub("CTDA", global_condition(values.UNLOCK_GLOBALS[row["unlock"]])))
    out += [sub("CTDA", perk_condition(values.PERKS[p])) for p in row["perks"]]
    return out


def recipe_parts(row):
    return sub("FVPA", b"".join(struct.pack("<II", values.COMPONENTS[name], n) for name, n in row["materials"]))


def wetsuit_slots():
    """The slots the Marine wetsuit's body and gloves addons occupy, read from Far Harbor: the frame claims these (33 to 40), no more."""
    mask, found = 0, 0
    for sig, fid, subs in records(str(COAST), {"ARMA"}):
        if fid in WETSUIT_ADDONS:
            mask |= struct.unpack_from("<I", dict(subs)["BOD2"], 0)[0]
            found += 1
    if found != len(WETSUIT_ADDONS):
        raise SystemExit("FAIL: the wetsuit addons were not found in DLCCoast.esm")
    return mask


# ---- the frame ----
def addon(formid, edid_, slot_mask, model, first_person):
    """An armor addon (ARMA) on a model of ours; `first_person` names its `_1st` model (MOD4 male, MOD5 female) or the game draws the full model at the camera."""
    path = "assaultron-armor\\Armor\\%s.nif" % model
    return record("ARMA", formid, b"".join([
        text("EDID", edid_), sub("BOD2", struct.pack("<I", slot_mask)), sub("RNAM", struct.pack("<I", HUMAN)), sub("DNAM", DNAM_ADDON),
        text("MOD2", path), sub("MO2T", NO_HASHES), text("MOD3", path), sub("MO3T", NO_HASHES)]
        + ([text("MOD4", path[:-4] + "_1st.nif"), sub("MO4T", NO_HASHES), text("MOD5", path[:-4] + "_1st.nif"), sub("MO5T", NO_HASHES)] if first_person else [])
        + [b"".join(sub("MODL", struct.pack("<I", r)) for r in OTHER_RACES)]))


def rider_records():
    """(mgefs, ench): one enchantment on the frame holding an add-perk effect for each rider perk, made as 0.8 made them (a copy of vanilla's add-perk effect with the perk swapped)."""
    want = {ADD_PERK_EFFECT, ADD_PERK_ENCH}
    vanilla = {fid: dict(subs) for sig, fid, subs in records(str(GAME), {"MGEF", "ENCH"}) if fid in want}
    if set(vanilla) != want or vanilla[ADD_PERK_EFFECT]["DATA"].count(struct.pack("<I", VANILLA_PERK)) != 1:
        raise SystemExit("FAIL: vanilla's add-perk effect is not as expected")
    mgefs, effects = [], b""
    for i, perk in enumerate(RIDER_PERKS):
        mgefs.append(record("MGEF", RIDER_MGEF + i, b"".join([
            text("EDID", "AssaultRiderAddPerk%d" % i), text("FULL", "Robot rider perk %d" % (i + 1)),
            sub("DATA", vanilla[ADD_PERK_EFFECT]["DATA"].replace(struct.pack("<I", VANILLA_PERK), struct.pack("<I", perk))), sub("SNDD", b""), sub("DNAM", bytes(4))])))
        effects += sub("EFID", struct.pack("<I", RIDER_MGEF + i)) + sub("EFIT", struct.pack("<fII", 0.0, 0, 0))
    ench = record("ENCH", RIDER_ENCH, b"".join([text("EDID", "AssaultRiderEnch"), sub("OBND", bytes(12)), text("FULL", "Rider Test"), sub("ENIT", vanilla[ADD_PERK_ENCH]["ENIT"]), effects]))
    return mgefs, ench


def melee_records():
    """(perks, mgefs, enchs): one hidden perk per arm (x1.05 outgoing melee damage, Big Leagues' own conditions on the weapon), each given by an add-perk enchantment as the riders are."""
    want = {ADD_PERK_EFFECT, ADD_PERK_ENCH}
    vanilla = {fid: dict(subs) for sig, fid, subs in records(str(GAME), {"MGEF", "ENCH"}) if fid in want}
    big = [subs for sig, fid, subs in records(str(GAME), {"PERK"}) if fid == BIG_LEAGUES][0]
    # Big Leagues' first entry: PRKE, DATA, PRKC 0 (a HasPerk check that switches it off once rank 2 is held: dropped), PRKC 1 (the weapon's two keyword checks), EPFT, EPFB, EPFD (1.2), PRKF
    i = [t for t, _ in big].index("PRKE")
    entry = big[i:]
    j = [t for t, _ in entry].index("PRKF") + 1
    entry = entry[:j]
    tabs = [k for k, (t, d) in enumerate(entry) if t == "PRKC"]
    assert len(tabs) == 2 and entry[tabs[0]][1] == b"\x00" and entry[tabs[1]][1] == b"\x01", "Big Leagues is not as expected"
    kept = entry[:tabs[0]] + entry[tabs[1]:]
    kept = [(t, struct.pack("<f", 1.05) if t == "EPFD" else d) for t, d in kept]
    # Big Leagues names only one-handed and two-handed melee; unarmed weapons (a Power Fist, a Deathclaw Gauntlet) have WeaponTypeUnarmed instead (owner's test, 2026-12-06): add it as a third "or" condition
    ctda = [d for t, d in kept if t == "CTDA"]
    assert len(ctda) == 2 and struct.pack("<I", 0x0004A0A5) == ctda[1][12:16]
    last = max(n for n, (t, _) in enumerate(kept) if t == "CTDA")
    kept.insert(last + 1, ("CTDA", ctda[1][:12] + struct.pack("<I", WEAPON_TYPE_UNARMED) + ctda[1][16:]))
    assert [t for t, _ in kept].count("CTDA") == 3
    perks, mgefs, enchs = [], [], []
    for n, side in enumerate(("Left", "Right")):
        perks.append(record("PERK", MELEE_PERKS[n], b"".join([text("EDID", "AssaultMeleePerk" + side), text("FULL", "Assaultron %s Arm: Melee Damage" % side), text("DESC", "Melee damage from an Assaultron arm piece."),
                                                           sub("DATA", bytes.fromhex("0000010001"))]      # hidden (the last byte), as the robot's own perks are: not listed in the Pip-Boy
                                                           + [sub(t, d) for t, d in kept])))
        mgefs.append(record("MGEF", MELEE_MGEFS[n], b"".join([
            text("EDID", "AssaultMeleeAddPerk" + side), text("FULL", "Arm melee damage"),
            sub("DATA", vanilla[ADD_PERK_EFFECT]["DATA"].replace(struct.pack("<I", VANILLA_PERK), struct.pack("<I", MELEE_PERKS[n]))), sub("SNDD", b""), sub("DNAM", bytes(4))])))
        enchs.append(record("ENCH", MELEE_ENCHS[n], b"".join([
            text("EDID", "AssaultMeleeEnch" + side), sub("OBND", bytes(12)), text("FULL", "Arm melee damage"), sub("ENIT", vanilla[ADD_PERK_ENCH]["ENIT"]),
            sub("EFID", struct.pack("<I", MELEE_MGEFS[n])) + sub("EFIT", struct.pack("<fII", 0.0, 0, 0))])))
    return perks, mgefs, enchs


def novatron_records():
    """(keywords, perk, mgef, ench): the Novatron set bonus. The perk is Big Leagues' own damage entry (entry point 35, multiply) with its weapon conditions replaced by WornHasKeyword on the attacker tab, one per set part."""
    want = {ADD_PERK_EFFECT, ADD_PERK_ENCH}
    vanilla = {fid: dict(subs) for sig, fid, subs in records(str(GAME), {"MGEF", "ENCH"}) if fid in want}
    kw = lambda k: sub("CTDA", struct.pack("<B3xfH2xIIIIi", 0, 1.0, WORN_HAS_KEYWORD, k, 0, 0, 0, -1))
    parts = [NOVA_SET_KW + p for p in range(6)] + [NOVA_TORSO_KW]
    perk = record("PERK", NOVA_PERK, b"".join([
        text("EDID", "AssaultNovatronSetPerk"), text("FULL", "Novatron Set: Damage"), text("DESC", "The full Novatron set: +25% damage."), sub("DATA", bytes.fromhex("0000010001")),
        sub("PRKE", bytes.fromhex("020000")), sub("DATA", bytes.fromhex("230303")), sub("PRKC", b"\x00")] + [kw(k) for k in parts]
        + [sub("EPFT", b"\x01"), sub("EPFB", bytes(2)), sub("EPFD", struct.pack("<f", NOVA_DAMAGE)), sub("PRKF", b"")]))
    mgef = record("MGEF", NOVA_MGEF, b"".join([text("EDID", "AssaultNovatronAddPerk"), text("FULL", "Novatron set damage"),
                                               sub("DATA", vanilla[ADD_PERK_EFFECT]["DATA"].replace(struct.pack("<I", VANILLA_PERK), struct.pack("<I", NOVA_PERK))), sub("SNDD", b""), sub("DNAM", bytes(4))]))
    ench = record("ENCH", NOVA_ENCH, b"".join([text("EDID", "AssaultNovatronSetEnch"), sub("OBND", bytes(12)), text("FULL", "Novatron set damage"), sub("ENIT", vanilla[ADD_PERK_ENCH]["ENIT"]),
                                               sub("EFID", struct.pack("<I", NOVA_MGEF)), sub("EFIT", struct.pack("<fII", 0.0, 0, 0))]))
    kws = [keyword(NOVA_SET_KW + p, "ma_Assault_NovatronSet%d" % p, 5) for p in range(6)] + [keyword(NOVA_TORSO_KW, "ma_Assault_NovatronTorso", 5)]
    return kws, perk, mgef, ench


def body_records():
    """The frame's built-in body mod: a keyword pair and one OMOD adding Strength, installed by the frame's default template (as 0.8's Hydraulic Systems was, played in game)."""
    kws = [keyword(AP_BODY, "ap_Assault_Body", 2, "Body"), keyword(MA_BODY, "ma_Assault_Body", 5)]
    omod = record("OMOD", OMOD_BODY, b"".join([
        text("EDID", "AssaultBodyMod"), text("FULL", "Assaultron Body"), text("DESC", "An Assaultron frame: Strength +2."),
        sub("DATA", omod_data(AP_BODY, [p_pair(10, STRENGTH, FRAME_STRENGTH)])), sub("MNAM", struct.pack("<I", MA_BODY))]))
    return kws, omod


def category_keyword():
    """The \"Assaultron\" tab at the chemistry station for the frame and the pieces: a recipe-category keyword laid out as vanilla's RecipeUtility (CNAM 00FFFFFF, TNAM type 9), as fo4-pax does."""
    return record("KYWD", RECIPE_CATEGORY, b"".join([text("EDID", "AssaultRecipeCategory"), sub("CNAM", bytes.fromhex("ffffff00")), sub("TNAM", struct.pack("<I", 9)), text("FULL", "MISC - ASSAULTRON ARMOR")]))


def stagger_records():
    """(spell, perk, mgef, ench): the Hydraulic chest's chance to stagger a melee target, as 0.8 delivered its on-hit effects."""
    want = {HIT_SPELL, LEGENDARY_STAGGER, ADD_PERK_EFFECT, ADD_PERK_ENCH}
    vanilla = {fid: subs for sig, fid, subs in records(str(GAME), {"MGEF", "ENCH", "SPEL"}) if fid in want}
    assert set(vanilla) == want, "vanilla records for the stagger chain not found"
    hit, leg = dict(vanilla[HIT_SPELL]), vanilla[LEGENDARY_STAGGER]
    # the legendary enchantment's melee entry: the effect whose conditions name the one-handed and two-handed keywords (the third)
    efid = [i for i, (t, _) in enumerate(leg) if t == "EFID"][2]
    assert leg[efid + 1][0] == "EFIT" and struct.unpack("<fII", leg[efid + 1][1])[0] == 4.0
    rolls = struct.pack("<B3xfH2xIIIIi", 0xA0, STAGGER_CHANCE, 77, 0, 0, 0, 0, -1)             # GetRandomPercent <= 15
    spell = record("SPEL", STAGGER_SPELL, b"".join([text("EDID", "AssaultHit_Stagger"), sub("OBND", bytes(12)), text("FULL", "Staggering"), sub("ETYP", hit["ETYP"]), text("DESC", ""), sub("SPIT", hit["SPIT"]),
                                                       sub("EFID", leg[efid][1]), sub("EFIT", leg[efid + 1][1]), sub("CTDA", rolls)]))
    kw = lambda k, or_: sub("CTDA", struct.pack("<B3xfH2xIIIIi", 1 if or_ else 0, 1.0, HAS_KEYWORD, k, 0, 0, 0, -1))
    perk = record("PERK", STAGGER_PERK, b"".join([
        text("EDID", "AssaultPerk_Stagger"), text("FULL", "Hydraulic Chest: Stagger"), text("DESC", "A chance to stagger a melee target."), sub("DATA", bytes((0, 0, 1, 0, 1))),
        sub("PRKE", bytes((2, 0, 0))), sub("DATA", bytes((51, 10, 3))), sub("PRKC", bytes((1,))), kw(WEAPON_TYPE_UNARMED, True), kw(0x0004A0A4, True), kw(0x0004A0A5, False),
        sub("EPFT", b"\x05"), sub("EPFB", bytes(2)), sub("EPFD", struct.pack("<I", STAGGER_SPELL)), sub("PRKF", b"")]))
    add_effect = dict(vanilla[ADD_PERK_EFFECT])
    mgef = record("MGEF", STAGGER_MGEF, b"".join([text("EDID", "AssaultHit_StaggerAddPerk"), text("FULL", "Hydraulic Chest: Stagger"),
                                                   sub("DATA", add_effect["DATA"].replace(struct.pack("<I", VANILLA_PERK), struct.pack("<I", STAGGER_PERK))), sub("SNDD", b""), sub("DNAM", bytes(4))]))
    ench = record("ENCH", STAGGER_ENCH, b"".join([text("EDID", "AssaultHit_StaggerEnch"), sub("OBND", bytes(12)), text("FULL", "Hydraulic Chest: Stagger"), sub("ENIT", dict(vanilla[ADD_PERK_ENCH])["ENIT"]),
                                                   sub("EFID", struct.pack("<I", STAGGER_MGEF)), sub("EFIT", struct.pack("<fII", 0.0, 0, 0))]))
    return spell, perk, mgef, ench


def stealth_ench():
    """The Chinese Stealth Suit's stealth as a constant enchantment (vanilla's two effects, no script): Chameleon 50 while sneaking and action points above 1, and a 2 point action point drain only while sneaking and moving.
    Conditions: function 14 (an actor value, 0x2D5 action points) greater than 1, 286 IsSneaking, 25 IsMoving (Alexandria fo4-modular-armor-mods, 'How vanilla stealth armor works')."""
    enit = [dict(subs) for sig, fid, subs in records(str(GAME), {"ENCH"}) if fid == ADD_PERK_ENCH][0]["ENIT"]

    def cond(func, param, op=0x00):
        return sub("CTDA", struct.pack("<B3xfH2xIIIIi", op, 1.0, func, param, 0, 0, 0, -1))
    return record("ENCH", INFILTRATION_ENCH, b"".join([
        text("EDID", "AssaultInfiltrationField"), sub("OBND", bytes(12)), text("FULL", "Infiltration Systems"), sub("ENIT", enit),
        sub("EFID", struct.pack("<I", 0x000976E0)), sub("EFIT", struct.pack("<fII", 50.0, 0, 0)), cond(14, 0x2D5, 0x40), cond(286, 0),
        sub("EFID", struct.pack("<I", 0x0003E060)), sub("EFIT", struct.pack("<fII", 2.0, 0, 0)), cond(25, 0), cond(286, 0)]))


def chassis_records():
    """The frame's module slot: one keyword, and per module an OMOD (the robot's own field enchantment), a loose mod and a recipe."""
    kws = [keyword(AP_CHASSIS, "ap_Assault_Chassis", 2, "Module")]
    omods, miscs, cobjs = [], [], []
    for i, (name, desc, ench_id, mats, perks) in enumerate(CHASSIS_MODS):
        edid_ = "AssaultChassis_" + name.replace(" ", "")
        omods.append(record("OMOD", OMOD_CHASSIS + i, b"".join([
            text("EDID", edid_), text("FULL", name), text("DESC", desc),
            sub("DATA", omod_data(AP_CHASSIS, ([p_form(0, ench_id)] if ench_id else []) + ([p_form(3, marker_id(MODULE_PREFIX[name]))] if name in MODULE_PREFIX else []))), sub("MNAM", struct.pack("<I", MA_BODY)), sub("LNAM", struct.pack("<I", MISC_CHASSIS + i))])))
        miscs.append(loose_mod(MISC_CHASSIS + i, edid_, "%s (Module)" % name))
        cobjs.append(record("COBJ", COBJ_CHASSIS + i, b"".join(
            [text("EDID", "co_" + edid_)]
            + ([sub("FVPA", b"".join(struct.pack("<II", values.COMPONENTS[c], n) for c, n in mats))] if mats else [])
            + [sub("DESC", bytes(4))] + [sub("CTDA", perk_condition(values.PERKS[p])) for p in perks]
            + [sub("CNAM", struct.pack("<I", OMOD_CHASSIS + i)), sub("INTV", struct.pack("<HH", 1, 0))])))
    return kws, omods, miscs, cobjs


def frame_records():
    """(keywords, armo, armas): the bare frame. Its body addon is the robot body (slot 33, first person: forearms only); the gloves are Far Harbor's own."""
    body = addon(FRAME_BODY_ARMA, "AssaultFrameBodyAddon", 1 << 3, "AssaultChassis", True)
    value, weight, rating, rad = FRAME_STATS
    kws = (OBJECT_TYPE_ARMOR, MA_PAINT, MA_BODY, MA_HANDS) + (MA_WAIST,)
    armo = record("ARMO", FRAME_ARMO, b"".join([
        text("EDID", "AssaultFrameModular"), sub("OBND", BOUNDS), sub("PTRN", struct.pack("<I", PREVIEW)), text("FULL", "Assaultron Frame"),
        text("MOD2", FRAME_GROUND), sub("BOD2", struct.pack("<I", wetsuit_slots())), sub("RNAM", struct.pack("<I", HUMAN)),
        sub("KSIZ", struct.pack("<I", len(kws))), sub("KWDA", struct.pack("<%dI" % len(kws), *kws)),
        text("DESC", FRAME_DESCRIPTION),
        sub("INRD", struct.pack("<I", NAMING_ID)),          # the same naming rule as the pieces: the module's word in front of "Assaultron Frame"
        sub("INDX", struct.pack("<H", 0)), sub("MODL", struct.pack("<I", FRAME_BODY_ARMA)),
        b"".join(sub("INDX", struct.pack("<H", h)) + sub("MODL", struct.pack("<I", a)) for h, a in {**HAND_ADDONS, **WAIST_ADDONS}.items()),      # the hands (and the combined indices): one addon under each tier's index (the frame's group 0 is the body only)
        sub("DATA", struct.pack("<ifi", value, weight, 0)), sub("FNAM", struct.pack("<HHI", rating, 0, 0)),
        sub("DAMA", struct.pack("<IIIIII", ENERGY, rating, RADIATION, rad, POISON_DT, POISON_RESIST)),
        sub("APPR", struct.pack("<5I", AP_PAINT, AP_BODY, AP_CHASSIS, AP_HANDS, AP_WAIST)),
        default_template([OMOD_BODY, HANDS_BASE, WAIST_BASE], "Assault Body")]))
    hand_armas = [addon(HANDS_ADDON + h - 1, "AssaultHands%dAddon" % h, (1 << 4) | (1 << 5), model, True) for h, model in HAND_MODELS.items()]      # on slots 34 and 35, as the wetsuit gloves' own addon
    combo_armas = [addon(a, "AssaultCombo%d" % (a - COMBO_ADDONS), (1 << 4) | (1 << 5), model, True) for a, model in COMBO_MODELS.items()]      # on slots 34 and 35 like the hands
    return [], armo, [body] + hand_armas + combo_armas


def paint_records():
    """The paint keywords, the 18 paint mods (a material swap each) and their free recipes."""
    kws = [keyword(AP_PAINT, "ap_Assault_Paint", 2, "Paint"), keyword(MA_PAINT, "ma_Assault_Paint", 5)]
    omods, cobjs = [], []
    for i, (edid_, name, mswp, desc) in enumerate(PAINTS):
        props = []
        if mswp is not None:
            props.append(struct.pack("<III", 4, 2, 13) + struct.pack("<II", mswp if mswp >> 24 else ROBOT_MSWP | mswp, 441) + bytes(4))      # MaterialSwaps, add
        if edid_ in handpaint.HAND_PAINT:
            props.append(struct.pack("<III", 4, 2, 13) + struct.pack("<II", MSWP_HAND + i, 441) + bytes(4))      # the Hydraulic Hand's metal in the same colour (our own swap; the robot's swaps do not reach its material)
        if edid_ == "Novatron":
            props.append(struct.pack("<III", 4, 2, 13) + struct.pack("<II", MSWP_GUARD, 441) + bytes(4))      # the Construction kit's metal (the Primal and Sinister guards) in the Novatron hand colour
        omods.append(record("OMOD", OMOD_PAINT + i, b"".join([
            text("EDID", "AssaultPaint_" + edid_), text("FULL", name), text("DESC", desc or "%s, as the robot workbench." % name),
            sub("DATA", omod_data(AP_PAINT, props)), sub("MNAM", struct.pack("<I", MA_PAINT))])))
        cobjs.append(record("COBJ", COBJ_PAINT + i, b"".join([
            text("EDID", "co_AssaultPaint_" + edid_), sub("DESC", bytes(4)),     # free, as the robot workbench and power armor paints are
            sub("CNAM", struct.pack("<I", OMOD_PAINT + i)), sub("INTV", struct.pack("<HH", 1, 0))])))
    if len(PAINTS) > 32:
        raise SystemExit("FAIL: more paints than the id block holds (32)")
    return kws, omods, cobjs


def hand_paint_swaps():
    """One material swap per paint: the Hydraulic Hand's metal material to its tinted copy (handpaint.py), and the Construction kit's for the Novatron paint."""
    assert len(PAINTS) < 32
    return [record("MSWP", MSWP_GUARD, b"".join([text("EDID", "AssaultGuardPaint_Novatron"), text("BNAM", handpaint.GUARD_SWAP_FROM), text("SNAM", handpaint.GUARD_SWAP_TO), sub("CNAM", struct.pack("<f", 0.0))]))] + [record("MSWP", MSWP_HAND + i, b"".join([text("EDID", "AssaultHandPaint_" + edid_), text("BNAM", handpaint.SWAP_FROM), text("SNAM", handpaint.swap_to(edid_)), sub("CNAM", struct.pack("<f", 0.0))]))
            for i, (edid_, name, mswp, desc) in enumerate(PAINTS) if edid_ in handpaint.HAND_PAINT]


def base_recipe():
    """The chemistry station builds the bare frame: shown once the robot workbench is craftable (vanilla's own condition) and Armorer 1 and Science 1 (as the robot's own body recipes)."""
    cond_stage = bytes.fromhex("000000000000803f3b000000") + struct.pack("<II", QUEST_ROBOT_WORKBENCH, STAGE_ROBOT_WORKBENCH) + bytes.fromhex("0000000000000000ffffffff")      # GetStageDone == 1
    assert len(cond_stage) == 32
    return record("COBJ", BASE_RECIPE, b"".join([
        text("EDID", "co_AssaultFrameBase"),
        sub("FVPA", b"".join(struct.pack("<II", c, n) for c, n in BASE_COMPONENTS)),
        text("DESC", "Build the Assaultron frame: its own metal body, worn as underarmor. Colour is added as a mod at the armor workbench; armor pieces are worn over it."),
        sub("CTDA", global_condition(GLOBAL_BODY_LEGS)), sub("CTDA", global_condition(GLOBAL_BODY_ARMS)), sub("CTDA", perk_condition(PERK_ARMORER_1)), sub("CTDA", perk_condition(values.PERKS[("Science", 1)])),      # as the robot's own body ("Limb") recipes: Science 1 and Armorer 1
        sub("CNAM", struct.pack("<I", FRAME_ARMO)), sub("BNAM", struct.pack("<I", WORKBENCH_CHEMLAB)),
        sub("FNAM", struct.pack("<I", RECIPE_CATEGORY)), sub("INTV", struct.pack("<HH", 1, 0))]))


# ---- naming (owner, 2026-12-06): the installed model's name goes in front of the piece's own name ("Voltaic Left Arm") ----
def all_prefixes():
    """Every word the naming rule can put in front of a name: the piece models' names, then the frame modules' (owner, 2026-12-07)."""
    return kits.prefixes() + [w for w in MODULE_PREFIX.values() if w not in kits.prefixes()]


def marker_id(name):
    i = all_prefixes().index(name)
    if i >= 64:
        raise SystemExit("FAIL: more distinct model names than marker keywords (64)")
    return NAMING_MARKER_BASE + i


def naming_records():
    """(keywords, innr): one marker keyword per distinct model name (a model mod adds its own), and one naming rule for every piece: the marker's name as a prefix, as vanilla's dn_Clothes is laid out
    (ten rulesets, the first holding the keyword rules and the third the plain name rule '*'). Prefix only: the game cannot put a word after the name. The plugin is not localized, so the words are text."""
    names = all_prefixes()
    keywords = [keyword(marker_id(n), "Assault_Model_" + n.replace(" ", ""), 0) for n in names]
    rules = [sub("WNAM", n.encode("cp1252") + b"\0") + sub("KSIZ", struct.pack("<I", 1)) + sub("KWDA", struct.pack("<I", marker_id(n))) + sub("YNAM", struct.pack("<H", BASE_RULE_INDEX)) for n in names]
    vnam = lambda n: sub("VNAM", struct.pack("<I", n))
    innr = record("INNR", NAMING_ID, b"".join([text("EDID", "AssaultPieceNaming"), sub("UNAM", struct.pack("<I", INNR_ARMOR)), vnam(len(names))] + rules
                                              + [vnam(0), vnam(1), sub("WNAM", b"*\0"), sub("YNAM", struct.pack("<H", BASE_RULE_INDEX))] + [vnam(0)] * 7))
    return keywords, innr


def default_template(omods, name):
    """The default object template (as the 0.8 Hydraulic frame had it, played in game): a crafted piece comes with these mods already installed (one id or a list)."""
    omods = [omods] if isinstance(omods, int) else list(omods)
    return (sub("OBTE", struct.pack("<I", 1)) + sub("OBTF", b"") + text("FULL", name)
            + sub("OBTS", struct.pack("<II", len(omods), 0) + bytes(4) + bytes.fromhex("ffff01000000") + b"".join(struct.pack("<IBBB", o, 0, 0, 1) for o in omods)) + sub("STOP", b""))


# ---- the pieces ----
def model_description(effect, carry, melee, speed, name, label):
    """The robot part's own wording, with our numbers inside the sentence that says what it does ("Increases carrying capacity (+20)."), without what we do not carry (no capacity penalty; the Hydraulic chest's capacity line)."""
    t = (effect or "The %s armor model of the %s." % (name, label.lower())).replace(" Reduces carrying capacity.", "")
    if not carry:
        t = t.replace(" Increases carrying capacity.", "").replace(" Increases Energy damage and carrying capacity.", " Increases Energy damage.").replace(" Increases carrying capacity and movement speed.", " Increases movement speed.")
    else:
        t = t.replace("Increases carrying capacity and movement speed.", "Increases carrying capacity (+%d) and movement speed (+%d%%)." % (carry, speed))
        t = t.replace("Increases Energy damage and carrying capacity.", "Increases Energy damage and carrying capacity (+%d)." % carry)
        t = t.replace("Increases carrying capacity.", "Increases carrying capacity (+%d)." % carry)
    if melee:
        t = t.replace("Increases Energy and melee damage.", "Increases Energy and melee damage (melee +%d%%)." % round(melee * 100))
        t = t.replace("Increases melee damage.", "Increases melee damage (+%d%%)." % round(melee * 100))
    # a number the robot's wording had no sentence for is added at the end, so no effect goes unstated
    if carry and "(+%d)" % carry not in t:
        t += " Carry weight +%d." % carry
    if melee and "+%d%%)" % round(melee * 100) not in t:
        t += " Melee damage +%d%%." % round(melee * 100)
    if speed and "(+%d%%)" % speed not in t:
        t += " Speed +%d%%." % speed
    return t


def piece_records():
    """Every piece: (keywords, armos, armas, omods, miscs, cobjs). One ARMO per piece; one addon, model mod, loose mod and recipe per model."""
    kw, armos, armas, omods, miscs, cobjs = [], [], [], [], [], []
    table = values.rows()
    by_piece = {}
    for p, k, limb, side, slot, label, name, model in kits.models():
        by_piece.setdefault(p, []).append((k, name, model))
    lining_ap = {host: ap for _, _, ap, _, host in LINING_SLOTS}
    for p, (key, slot, suffix, label, piece_name, part) in enumerate(kits.PIECES):
        if p in kits.DROPPED:
            continue
        limb, side = key
        armo_id, ap, ma, recipe = piece_ids(p)
        short = side[:1] + limb
        kw += [keyword(ap, "ap_Assault_Piece" + short, 2, "Armor Model"), keyword(ma, "ma_Assault_Piece" + short, 5)]
        models = by_piece[p]
        entries, items = b"", []
        for k, name, model in models:
            a = addon_id(p, k)
            armas.append(addon(a, "Assault%sAddon" % model, 1 << (slot - 30), model, limb == "Arm"))
            entries += sub("INDX", struct.pack("<H", k + 1)) + sub("MODL", struct.pack("<I", a))
        ikw = (OBJECT_TYPE_ARMOR, ma, MA_PAINT)          # the paint mods target MA_PAINT, so a piece with it and the Paint attach point lists the same 18 colors the frame does (owner, 2026-12-07: paint on every piece)
        aps = [ap, AP_PAINT] + ([lining_ap[key]] if key in lining_ap else [])
        armos.append(record("ARMO", armo_id, b"".join([
            text("EDID", "AssaultPiece" + (side + limb if side else limb)), sub("OBND", BOUNDS), sub("PTRN", struct.pack("<I", PREVIEW)), text("FULL", piece_name),
            text("MOD2", FRAME_GROUND), sub("BOD2", struct.pack("<I", 1 << (slot - 30))), sub("RNAM", struct.pack("<I", HUMAN)),
            sub("KSIZ", struct.pack("<I", len(ikw))), sub("KWDA", struct.pack("<%dI" % len(ikw), *ikw)),
            text("DESC", "An Assaultron %s worn over the Assaultron Frame. Armor model and color selectable at the armor workbench." % label.lower()),
            sub("INRD", struct.pack("<I", NAMING_ID)),          # as vanilla orders it: right after the description
            entries,                 # no group 0: it is always drawn, so with no model installed the piece shows nothing
            sub("DATA", struct.pack("<ifi", 0, 0.0, 0)), sub("FNAM", struct.pack("<HHI", 0, 0, 0)),      # the piece itself adds nothing: each model mod adds its resistance, weight and value (docs/values.md)
            sub("DAMA", struct.pack("<II", ENERGY, 0)),
            sub("APPR", struct.pack("<%dI" % len(aps), *aps)),
            # a crafted piece starts with the Factory model installed; the waist has none (no factory waist exists), so it starts empty
            (default_template(armo_id + 0x08 + kits.default_kit(), next(n for k2, n, m2 in models if k2 == kits.default_kit())) if any(k2 == kits.default_kit() for k2, _, _ in models) else b"")])))
        # the piece is crafted with the Factory model installed, so it costs that model's recipe (the waist has no Factory model: one steel)
        base_row = table.get((label, "Factory"))
        piece_cost = recipe_parts(base_row) if base_row else sub("FVPA", b"".join(struct.pack("<II", c, n) for c, n in PLACEHOLDER_COMPONENTS))
        cobjs.append(record("COBJ", recipe, b"".join([
            text("EDID", "co_AssaultPiece" + short), piece_cost,
            text("DESC", "Build an Assaultron %s piece." % label.lower()),
            sub("CNAM", struct.pack("<I", armo_id)), sub("BNAM", struct.pack("<I", WORKBENCH_CHEMLAB)),
            sub("FNAM", struct.pack("<I", RECIPE_CATEGORY)), sub("INTV", struct.pack("<HH", 1, 0))])))
        base = armo_id
        for k, name, model in models:
            row = table[(label, name)]
            carry, melee, speed = kits.EXTRAS.get((p, k), (0, 0.0, 0.0))
            extras = ([p_pair(10, kits.CARRY_WEIGHT_AV, float(carry))] if carry else []) + ([p_form(0, MELEE_ENCHS[p - 1])] if melee else []) + ([p_form(0, STAGGER_ENCH)] if STAGGER_OWN and (p, k) in kits.STAGGER else []) + ([p_pair(10, kits.SPEED_MULT_AV, speed)] if speed else [])
            desc = model_description(row["effect"], carry, melee, speed, name, label)
            numbers = extras + ([p_int(6, 2, row["dr"])] if row["dr"] else []) + ([p_pair(9, ENERGY, float(row["er"]))] if row["er"] else []) + ([p_pair(9, RADIATION, float(row["rr"]))] if row["rr"] else []) \
                + ([p_float(4, 2, row["weight"])] if row["weight"] else []) + ([p_int(5, 2, row["value"])] if row["value"] else [])
            omods.append(record("OMOD", base + 0x08 + k, b"".join([
                text("EDID", "AssaultPiece%s_%s" % (short, model)), text("FULL", name), text("DESC", desc),
                sub("DATA", omod_data(ap, [p_int(7, 0, k + 1), p_form(3, marker_id(name))] + ([p_form(3, NOVA_SET_KW + p)] if name == "Novatron" else []) + ([p_form(0, RIDER_ENCH)] + [p_pair(10, RIDER_AV[av], float(points)) for av, points in kits.RIDERS[(p, k)] if not (STAGGER_OWN and av == "stagger")] if RIDER_TEST and (p, k) in kits.RIDERS else []) + numbers)), sub("MNAM", struct.pack("<I", ma)), sub("LNAM", struct.pack("<I", base + 0x20 + k))])))
            miscs.append(loose_mod(base + 0x20 + k, "AssaultPiece%s_%s" % (short, model), "%s (%s Armor Model)" % (name, label)))
            if (p, k) not in kits.HIDDEN:
              cobjs.append(record("COBJ", base + 0x38 + k, b"".join([      # the workbench lists a piece only if its model mods have a recipe: the robot workbench's own materials, perks and unlock (docs/values.md)
                text("EDID", "co_AssaultPiece%s_%s" % (short, model)), recipe_parts(row)] + recipe_gates(row)
                + [sub("CNAM", struct.pack("<I", base + 0x08 + k)), sub("INTV", struct.pack("<HH", 1, 0))])))
    return kw, armos, armas, omods, miscs, cobjs


def hand_records():
    """The frame's Hand Armor slot (1.1, owner 2026-12-08): one mod per hand option, each setting the frame's AddonIndex to its tier, so the frame draws that tier's pair of hands. The default,
    the wetsuit gloves, is the 1.0 look and adds nothing; the others carry the robot's numbers and recipe for both hands (docs/values.md, 'Every hand'). (keywords, omods, miscs, cobjs)"""
    table = values.rows()
    omods, miscs, cobjs = [], [], []
    for h, name in enumerate(HAND_NAMES, 1):
        row = table[("Hand", name)]
        numbers = ([p_int(6, 2, row["dr"])] if row["dr"] else []) + ([p_pair(9, ENERGY, float(row["er"]))] if row["er"] else [])
        omods.append(record("OMOD", HANDS_BASE + h - 1, b"".join([
            text("EDID", "AssaultHands_%d" % h), text("FULL", name), text("DESC", row["effect"] or "The frame's own hands: the wetsuit gloves."),
            sub("DATA", omod_data(AP_HANDS, [p_int(7, HAND_FUNC, h)] + numbers)), sub("MNAM", struct.pack("<I", MA_HANDS)), sub("LNAM", struct.pack("<I", HANDS_BASE + 8 + h - 1))])))
        miscs.append(loose_mod(HANDS_BASE + 8 + h - 1, "AssaultHands_%d" % h, "%s (Frame Hands)" % name))
        cobjs.append(record("COBJ", HANDS_BASE + 0x10 + h - 1, b"".join([text("EDID", "co_AssaultHands_%d" % h)] + ([recipe_parts(row)] if row["materials"] else []) + recipe_gates(row)
                                                                    + [sub("CNAM", struct.pack("<I", HANDS_BASE + h - 1)), sub("INTV", struct.pack("<HH", 1, 0))])))
    return [keyword(AP_HANDS, "ap_Assault_Hands", 2, "Hand Armor"), keyword(MA_HANDS, "ma_Assault_Hands", 5)], omods, miscs, cobjs


WAIST_KITS = {1: ("Hydraulic", 3), 2: ("Primal", 4), 3: ("Factory Storage", 15), 4: ("Primal Storage", 16), 5: ("Novatron", 17)}
WAIST_LOOK = {5: 0}                      # 1.3: the Novatron Torso draws the frame's own waist (the base-armour shape), so it adds nothing to the AddonIndex; the other options add 4 x their number      # waist option -> (its row in docs/values.md, "Waist", and the kit number kits.EXTRAS uses for piece 6)


def waist_records():
    """The Waist slot on the frame: No Waist (adds nothing, the default) and the four waists, each adding 4 x its number to the AddonIndex plus what the Waist piece's model mod added: the
    table's resistances and weight, the carry weight bonus, and the robot's own recipe (docs/values.md, the Waist rows; the numbers are unchanged from the piece). (keywords, omods, miscs, cobjs)"""
    table = values.rows()
    omods, miscs, cobjs = [], [], []
    for i, name in enumerate(WAIST_NAMES):
        edid_ = "AssaultWaist_%d" % i
        if i == 0:
            props, desc, parts = [], "The frame's own waist. Fits all the waist options; the Novatron Torso is the one that locks it.", []
        else:
            key, kit = WAIST_KITS[i]
            row = table[("Waist", key)]
            carry = kits.EXTRAS.get((6, kit), (0, 0.0, 0.0))[0]
            props = [p_int(7, 2, 4 * WAIST_LOOK.get(i, i))] + ([p_pair(10, kits.CARRY_WEIGHT_AV, float(carry))] if carry else []) \
                + ([p_int(6, 2, row["dr"])] if row["dr"] else []) + ([p_pair(9, ENERGY, float(row["er"]))] if row["er"] else []) + ([p_pair(9, RADIATION, float(row["rr"]))] if row["rr"] else []) \
                + ([p_float(4, 2, row["weight"])] if row["weight"] else []) + ([p_int(5, 2, row["value"])] if row["value"] else [])
            if key == "Novatron":
                props += [p_form(3, NOVA_TORSO_KW), p_form(0, NOVA_ENCH)]
            desc = model_description(row["effect"], carry, 0, 0, key, "Waist")
            parts = ([recipe_parts(row)] if row["materials"] else []) + recipe_gates(row)
        omods.append(record("OMOD", WAIST_BASE + i, b"".join([
            text("EDID", edid_), text("FULL", name), text("DESC", desc),
            sub("DATA", omod_data(AP_WAIST, props)), sub("MNAM", struct.pack("<I", MA_WAIST)), sub("LNAM", struct.pack("<I", WAIST_BASE + 8 + i))])))
        miscs.append(loose_mod(WAIST_BASE + 8 + i, edid_, "%s (Frame Waist)" % name))
        cobjs.append(record("COBJ", WAIST_BASE + 0x10 + i, b"".join([text("EDID", "co_" + edid_)] + parts + [sub("CNAM", struct.pack("<I", WAIST_BASE + i)), sub("INTV", struct.pack("<HH", 1, 0))])))
    return [keyword(AP_WAIST, "ap_Assault_Waist", 2, "Torso"), keyword(MA_WAIST, "ma_Assault_Waist", 5)], omods, miscs, cobjs


# ---- the linings: vanilla's metal armor lining mods, cloned in our own slots (the effects players already know) ----
def load_strings():
    """Vanilla's text: id -> string, from the extracted Fallout4_en .strings (names) and .dlstrings (descriptions)."""
    base = ASSAULT_BUILD / "extracted/strings"

    def read(path, lengthed):
        d = path.read_bytes()
        n = struct.unpack_from("<I", d, 0)[0]
        start, out = 8 + 8 * n, {}
        for i in range(n):
            sid, off = struct.unpack_from("<II", d, 8 + 8 * i)
            if lengthed:
                ln = struct.unpack_from("<I", d, start + off)[0]
                out[sid] = d[start + off + 4:start + off + 4 + ln].rstrip(b"\0").decode("utf8", "replace")
            else:
                out[sid] = d[start + off:d.index(b"\0", start + off)].decode("utf8", "replace")
        return out
    try:
        return read(base / "fallout4_en.strings", False), read(base / "fallout4_en.dlstrings", True)
    except OSError as e:
        raise SystemExit("FAIL: vanilla strings not extracted (%s): extract strings/fallout4_en from Fallout4 - Interface.ba2 into %s" % (e, base))


def vanilla_metal_linings():
    """Vanilla's metal armor lining mods, read from the game: key (e.g. 'Torso_Explosion2') -> property count and bytes, name, description and recipe parts."""
    full, desc = load_strings()
    prefix = "mod_armor_Metal_Lining_"
    omods, cobjs = {}, {}
    for sig, fid, subs in records(str(GAME), {"OMOD", "COBJ"}):
        d = dict(subs)
        if sig == "OMOD":
            e = edid(subs) or ""
            if e.startswith(prefix) and not e[len(prefix):].startswith("modcol") and "LNAM" in d:
                omods[fid] = (e[len(prefix):], subs)
        elif len(d.get("CNAM", b"")) == 4:
            cobjs[struct.unpack("<I", d["CNAM"])[0]] = subs
    out = {}
    for fid, (key, subs) in omods.items():
        d = dict(subs)
        data = d["DATA"]
        count = struct.unpack_from("<I", data, 4)[0]
        recipe = [(k, v) for k, v in cobjs[fid] if k in ("FVPA", "CTDA", "INTV")] if fid in cobjs else []
        out[key] = {"count": count, "props": data[len(data) - 24 * count:], "name": full[struct.unpack("<I", d["FULL"])[0]], "desc": desc.get(struct.unpack("<I", d["DESC"])[0], ""), "recipe": recipe}
    return out


def lining_records():
    """(keywords, omods, miscs, cobjs): the lining attach points, and each slot's options on its host piece (the piece's model-mod keyword is the mod's association)."""
    host_ma = {key: piece_ids(p)[2] for p, (key, *_rest) in enumerate(kits.PIECES)}
    keywords = [keyword(ap, "ap_Assault_" + e, 2, n + " Lining") for n, e, ap, _, _ in LINING_SLOTS]
    omods, miscs, cobjs = [], [], []
    vanilla = vanilla_metal_linings()
    j = 0
    for slot_name, slot_edid, ap, prefixes, host in LINING_SLOTS:
        for key in sorted(vanilla):
            if not key.startswith(prefixes) or key in LINING_EXCLUDE:
                continue
            v = vanilla[key]
            ename = "AssaultLining_%s_%s" % (slot_edid, key)
            data = struct.pack("<II", 0, v["count"]) + bytes(2) + b"ARMO" + bytes(2) + struct.pack("<III", ap, 0, 0) + v["props"]
            omods.append(record("OMOD", OMOD_LINING + j, b"".join([
                text("EDID", ename), text("FULL", v["name"]), text("DESC", v["desc"]), sub("DATA", data),
                sub("MNAM", struct.pack("<I", host_ma[host])), sub("LNAM", struct.pack("<I", MISC_LINING + j))])))
            miscs.append(loose_mod(MISC_LINING + j, ename, "%s (%s)" % (v["name"], slot_name)))
            cobjs.append(record("COBJ", COBJ_LINING + j, b"".join(
                [text("EDID", "co_AssaultMod_Lining_%s_%s" % (slot_edid, key))] + [sub(k, val) for k, val in v["recipe"] if k == "FVPA"]
                + [sub("DESC", bytes(4))] + [sub(k, val) for k, val in v["recipe"] if k == "CTDA"]
                + [sub("CNAM", struct.pack("<I", OMOD_LINING + j))] + [sub(k, val) for k, val in v["recipe"] if k == "INTV"])))
            j += 1
    if j > LINING_MAX:
        raise SystemExit("FAIL: more lining options (%d) than the id blocks hold (%d)" % (j, LINING_MAX))
    return keywords, omods, miscs, cobjs


def addon_plan():
    """Every piece addon's (id, slot, model file stem, first-person): what the build checks against the written models (check_build.py)."""
    return [(addon_id(p, k), slot, model, limb == "Arm") for p, k, limb, side, slot, label, name, model in kits.models()] + \
           [(HANDS_ADDON + h - 1, 34, model, True) for h, model in HAND_MODELS.items()] + \
           [(a, 34, model, True) for a, model in COMBO_MODELS.items()]


def build():
    f_kws, f_armo, f_armas = frame_records()
    p_kws, p_armos, p_armas, p_omods, p_miscs, p_cobjs = piece_records()
    l_kws, l_omods, l_miscs, l_cobjs = lining_records()
    pa_kws, pa_omods, pa_cobjs = paint_records()
    n_kws, n_innr = naming_records()
    b_kws, b_omod = body_records()
    m_perks, m_mgefs, m_enchs = melee_records()
    c_kws, c_omods, c_miscs, c_cobjs = chassis_records()
    h_kws, h_omods, h_miscs, h_cobjs = hand_records()
    w_kws, w_omods, w_miscs, w_cobjs = waist_records()
    h_kws, h_omods, h_miscs, h_cobjs = h_kws + w_kws, h_omods + w_omods, h_miscs + w_miscs, h_cobjs + w_cobjs
    s_spell, s_perk, s_mgef, s_ench = stagger_records() if STAGGER_OWN else (None, None, None, None)
    nv_kws, nv_perk, nv_mgef, nv_ench = novatron_records()
    r_mgefs, r_ench = rider_records() if RIDER_TEST else ([], None)
    groups = [("MSWP", hand_paint_swaps()), ("KYWD", [category_keyword()] + pa_kws + nv_kws + b_kws + c_kws + l_kws + p_kws + n_kws + h_kws), ("INNR", [n_innr]), ("SPEL", [s_spell] if s_spell else []), ("PERK", [nv_perk] + m_perks + ([s_perk] if s_perk else [])), ("MGEF", [nv_mgef] + r_mgefs + m_mgefs + ([s_mgef] if s_mgef else [])), ("ENCH", [nv_ench] + ([r_ench] if r_ench else []) + m_enchs + [stealth_ench()] + ([s_ench] if s_ench else [])), ("ARMO", [f_armo] + p_armos), ("ARMA", f_armas + p_armas),
              ("OMOD", [b_omod] + c_omods + pa_omods + l_omods + p_omods + h_omods), ("MISC", c_miscs + l_miscs + p_miscs + h_miscs), ("COBJ", [base_recipe()] + c_cobjs + pa_cobjs + l_cobjs + p_cobjs + h_cobjs)]
    # one id, one record: a collision would silently overwrite a record in game
    seen = {}
    for tag, recs in groups:
        for r in recs:
            fid = struct.unpack_from("<I", r, 12)[0]
            if fid in seen:
                raise SystemExit("FAIL: id %08X is used twice (%s and %s)" % (fid, seen[fid], tag))
            seen[fid] = tag
    print("assaultron-armor.esp: %d records (%s); %d piece models on %d pieces, %d lining options, %d paints" % (
        len(seen), ", ".join("%s %d" % (t, len(r)) for t, r in groups), len(kits.models()), len(kits.PIECES), len(l_omods), len(PAINTS)))
    groups = [(t, r) for t, r in groups if r]
    count = sum(len(r) for _, r in groups) + len(groups)
    header = record("TES4", 0, b"".join([
        sub("HEDR", struct.pack("<fiI", 1.0, count, 0x900)), text("CNAM", "voodoogroves"),
        text("MAST", "Fallout4.esm"), sub("DATA", bytes(8)),
        text("MAST", "DLCCoast.esm"), sub("DATA", bytes(8)),
        text("MAST", "DLCRobot.esm"), sub("DATA", bytes(8)),
        text("MAST", "DLCNukaWorld.esm"), sub("DATA", bytes(8))]), flags=0x200)      # 1.3: the fourth master, last so the 02 references do not move
    return header + b"".join(group(tag, r) for tag, r in groups)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], "wb") as f:
        f.write(build())
    print(sys.argv[1])
