#!/usr/bin/env python3
"""Build Assault.esp, the v0.9 plugin (the piece-based design, docs/v0.9.md). Standard library only.

  python3 -I buildplugin.py OUT.esp

A light plugin with Fallout4.esm, DLCCoast.esm (the Marine wetsuit's gloves addon and slots) and DLCRobot.esm (paint swaps, the recipe's unlock) as masters.

**The frame** is the Assaultron's own metal body as underarmor (slots 33 to 40, via the wetsuit's slots): paint only, with some poison and radiation resistance and base defenses.
**Seven pieces** are each their own armor item over it: Chest (the front plate, slot 41), Left and Right Arm (42, 43), Left and Right Leg (44, 45), Back (56) and Waist (57). Each has a
**Model** slot (one workbench mod per robot-workbench kit that has that part; `kits.py` is the table) and, for the chest, arms and legs, its own **Lining** slot (the vanilla metal
armor linings, cloned at build time). Model files come from writebody.py and writehydra.py (Meshes\\Assault\\Armor\\<name>.nif), first-person arms from make1st.py.

**Ids are derived, never counted** (the 0.8 plugin counted them and ran out of room): see the layout below. A kit keeps its number k in every piece, so appending a kit changes no id.
The 0.8 whole-frame Armor options, their hit effects and the old frame records are gone (owner, 2026-12-06: fresh start); the builder that made them is kept for reference in
`reference/buildplugin_pre0.9.py` and is not run.

Id layout (light plugin: object ids 0x800 to 0xFFF, written here as 0x03000800 and up, the 03 being our file's own number among three masters):
  0x800..0x81F  frame: ARMO 800, its body addon 801, the base recipe 802; keywords: paint AP 808, paint MA 809, lining attach points 80A..80E (chest, left arm, right arm, left leg, right leg)
  0x830..0x84F  paint mods (18 of 32),   0x850..0x86F  their recipes
  0x880..0x8FF  reserved: built-in effects (the 0.8 hit effects came from here; not built)
  0x900..0x9DF  piece addons: 32 per piece (piece p at 0x900 + 0x20 * p, kit k at + k)
  0xA00..0xAFF  lining mods,  0xB00..0xBFF their loose mods,  0xC00..0xCFF their recipes (52 of 256 each)
  0xD00..0xF2F  pieces: 0x50 per piece (piece p at 0xD00 + 0x50 * p): +0 ARMO, +1 model attach point, +2 model mod keyword, +3 piece recipe,
                +0x08 + k model mod (OMOD), +0x20 + k its loose mod (MISC), +0x38 + k its recipe (COBJ)
  0xF30..0xF6F  naming-rule marker keywords (one per distinct model name, 64 of them),  0xF70  the naming rule (INNR)
  0xF71..0xFFF  free
"""
import os
import struct
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/home/deck/Repos/Rhodes/scripts/esp")
from esp import records, edid  # noqa: E402
import kits  # noqa: E402
import values  # noqa: E402

DATA_DIR = Path.home() / ".local/share/Steam/steamapps/common/Fallout 4/Data"
GAME = DATA_DIR / "Fallout4.esm"
COAST = DATA_DIR / "DLCCoast.esm"
ASSAULT_BUILD = Path(os.environ.get("ASSAULT_BUILD", str(Path.home() / "Games/assault-build")))

FORM_VERSION = 131
OWN = 0x03000000                          # our file's number: three masters before it
HUMAN = 0x00013746                        # RNAM: Human race
OTHER_RACES = (0x000EAFB6, 0x000E8D09, 0x0010BD65)       # as the Chinese Stealth addon lists
OBJECT_TYPE_ARMOR = 0x000F4AE9            # keyword
BOUNDS = bytes.fromhex("8bffe4ff8bff75001c007500")
PREVIEW = 0x00248D73                      # PTRN, as the Chinese Stealth armor
NO_HASHES = bytes.fromhex("0400000000000000000000000000000000000000")
DNAM_ADDON = bytes.fromhex("000000000200001700000000")
FRAME_GROUND = "Assault\\AssaultFrameGO.nif"           # the frame's ground and workbench model (make_ground.py)
WETSUIT_GLOVES = 0x0103A554                            # DLC03_AACombatUnderArmorGloves: Far Harbor's own gloves addon, worn with the frame's body
WETSUIT_ADDONS = (0x0103A553, 0x0103A554)              # its body and gloves addons: the slots the frame claims are read from these
ENERGY, RADIATION, POISON_DT = 0x00060A81, 0x00060A85, 0x00060A84      # damage types: energy, radiation exposure, poison
FRAME_STATS = (150, 6.0, 10, 500)                      # value, weight, damage and energy rating, radiation: the bare frame. Radiation 500 is the damaged Hazmat Suit's (the intact one is 1000: immune); owner, 2026-12-06
POISON_RESIST = 25                                     # on the frame itself (owner)
FRAME_DESCRIPTION = "An Assaultron's own metal body that takes colour at the armor workbench. Armor pieces are worn over it."
LOOSE_OBND, LOOSE_PTRN, LOOSE_KEYWORD = bytes.fromhex("f2fffcff00000e0005000700"), 0x00248769, 0x00135C17      # a loose mod as vanilla's: crate model, object-type-mod keyword, 20 caps, half a pound
LOOSE_MODEL = "Props\\ModsPartBox\\ModCrate.nif"
LOOSE_MODT = bytes.fromhex("0400000004000000000000000200000001000000a694eaf564647300ccd97ad77ff8ec9664647300")
C_STEEL, C_RUBBER, C_CERAMIC, C_ADHESIVE = 0x1FABD, 0x1FAB9, 0x1FA9A, 0x1FAA5
WORKBENCH_CHEMLAB, RECIPE_UTILITY = 0x102158, 0x6980C
PERK_ARMORER_1 = 0x0004B254
QUEST_ROBOT_WORKBENCH, STAGE_ROBOT_WORKBENCH = 0x02000806, 3000        # DLC01MQ01 in DLCRobot.esm: the robot workbench is craftable
BASE_COMPONENTS = ((C_STEEL, 12), (C_RUBBER, 9), (C_CERAMIC, 6), (C_ADHESIVE, 6))      # the frame's cost (a pick, easy to change)
PLACEHOLDER_COMPONENTS = ((C_STEEL, 1),)               # owner, 2026-12-05: one steel per recipe until the real costs are set

# the paint colours: a material-swap record each in DLCRobot.esm (the robot workbench's own), the armor property MaterialSwaps (index 13), add
ROBOT_MSWP = 0x02000000
PAINTS = (("Original", "Original Finish", None, "The plating as it comes: the game's own dark weathered metal."),
          ("NoPaint", "No Paint", 0x00FE64, "The workbench's unpainted look."),
          ("GrayDk", "Dark Gray Paint", 0x00AE2D, ""), ("Brown", "Brown Paint", 0x00AE2C, ""), ("Black", "Black Paint", 0x00AE2B, ""),
          ("GreenDk", "Dark Green Paint", 0x00AE27, ""), ("Pink", "Pink Paint", 0x0103CA, ""), ("Yellow", "Yellow Paint", 0x00AE37, ""),
          ("White", "White Paint", 0x00AE29, ""), ("Red", "Red Paint", 0x00AE35, ""), ("Orange", "Orange Paint", 0x00AE34, ""),
          ("Manila", "Manila Paint", 0x00AE31, ""), ("Gray", "Gray Paint", 0x00AE30, ""), ("GreenOlive", "Olive Green Paint", 0x00AE2E, ""),
          ("BlueLt", "Light Blue Paint", 0x00AE2F, ""), ("BlueDk", "Dark Blue Paint", 0x00AE32, ""), ("Blue", "Blue Paint", 0x00AE36, ""),
          ("Aqua", "Aqua Paint", 0x00AE33, ""))

# ---- ids (see the layout in the docstring) ----
FRAME_ARMO, FRAME_BODY_ARMA, BASE_RECIPE = OWN + 0x800, OWN + 0x801, OWN + 0x802
AP_PAINT, MA_PAINT = OWN + 0x808, OWN + 0x809
AP_CHEST, AP_LARM, AP_RARM, AP_LLEG, AP_RLEG = (OWN + 0x80A + i for i in range(5))
OMOD_PAINT, COBJ_PAINT = OWN + 0x830, OWN + 0x850
ADDON_BASE, PIECE_BASE = OWN + 0x900, OWN + 0xD00
OMOD_LINING, MISC_LINING, COBJ_LINING = OWN + 0xA00, OWN + 0xB00, OWN + 0xC00
ADDON_BLOCK, PIECE_BLOCK = 0x20, 0x50
LINING_MAX = 0x100
NAMING_MARKER_BASE, NAMING_ID = OWN + 0xF30, OWN + 0xF70
# The rider prototype (owner, 2026-12-06; build with ASSAULT_RIDER_TEST=1, off by default): the frame adds the robot's own common perk (one perk, one spell with a ladder of effects each gated by
# GetValue(<value>) >= N) and the robot's energy perk, and each model adds the points the robot's part adds to the shared values. Our ids: effects from 0x880.
# Round 1 put the add-perk enchantment on the frame item (EITM): the points landed (the value read 10 with six Voltaic pieces) but the perk did not act. The frame has mod slots, so it has instance data
# and its built-in enchantment is probably ignored. Round 2: every model that adds points also carries the enchantment through its mod's Enchantments property, as 0.8 did and as the robot's parts do.
RIDER_TEST = os.environ.get("ASSAULT_RIDER_TEST", "0") == "1"
RIDER_AV = {"bleed": 0x02001254, "poison": 0x02001257, "rads": 0x02001256, "energy": 0x02001292, "stagger": 0x020012A3}      # DLC01Bot_*_AV in DLCRobot.esm (our third master)
RIDER_PERKS = (0x0200128C, 0x02001291)                    # DLC01Bot_CommonArmorPerk and DLC01Bot_EnergyDamagePerk
ADD_PERK_EFFECT, ADD_PERK_ENCH, VANILLA_PERK = 0x001F4423, 0x001F4425, 0x001F4166      # vanilla's add-a-perk effect and enchantment, and the perk the effect names (swapped for ours)
RIDER_MGEF, RIDER_ENCH = OWN + 0x882, OWN + 0x884
INNR_ARMOR = 0x1D                                        # UNAM: the naming rules are for armor (value read from vanilla dn_Clothes, dn_CommonArmor and dn_PowerArmor)
BASE_RULE_INDEX = 0x2710                                 # YNAM of the rule for the item's own name, as in vanilla

# the lining slots: (slot name, edid part, attach point, which vanilla metal armor linings fit it, the piece that hosts it)
LINING_SLOTS = (("Chest", "Chest", AP_CHEST, ("Torso_",), ("Chest", "")),
                ("Left Arm", "LArm", AP_LARM, ("LimbArm_", "Limb_"), ("Arm", "Left")), ("Right Arm", "RArm", AP_RARM, ("LimbArm_", "Limb_"), ("Arm", "Right")),
                ("Left Leg", "LLeg", AP_LLEG, ("LimbLeg_", "Limb_"), ("Leg", "Left")), ("Right Leg", "RLeg", AP_RLEG, ("LimbLeg_", "Limb_"), ("Leg", "Right")))
LINING_EXCLUDE = {"LimbLeg_ReducedFallingDamage"}       # left out since 0.8's Hydraulic option carried falling damage; may come back as a lining or with the Hydraulic leg (docs/v0.9.md)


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
    path = "Assault\\Armor\\%s.nif" % model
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


def frame_records():
    """(keywords, armo, armas): the bare frame. Its body addon is the robot body (slot 33, first person: forearms only); the gloves are Far Harbor's own."""
    body = addon(FRAME_BODY_ARMA, "AssaultFrameBodyAddon", 1 << 3, "AssaultChassis", True)
    value, weight, rating, rad = FRAME_STATS
    kws = (OBJECT_TYPE_ARMOR, MA_PAINT)
    armo = record("ARMO", FRAME_ARMO, b"".join([
        text("EDID", "AssaultFrameModular"), sub("OBND", BOUNDS), sub("PTRN", struct.pack("<I", PREVIEW)), text("FULL", "Assaultron Frame"),
        text("MOD2", FRAME_GROUND), sub("BOD2", struct.pack("<I", wetsuit_slots())), sub("RNAM", struct.pack("<I", HUMAN)),
        sub("KSIZ", struct.pack("<I", len(kws))), sub("KWDA", struct.pack("<%dI" % len(kws), *kws)),
        text("DESC", FRAME_DESCRIPTION),
        sub("INDX", struct.pack("<H", 0)), sub("MODL", struct.pack("<I", FRAME_BODY_ARMA)),
        sub("INDX", struct.pack("<H", 0)), sub("MODL", struct.pack("<I", WETSUIT_GLOVES)),
        sub("DATA", struct.pack("<ifi", value, weight, 0)), sub("FNAM", struct.pack("<HHI", rating, 0, 0)),
        sub("DAMA", struct.pack("<IIIIII", ENERGY, rating, RADIATION, rad, POISON_DT, POISON_RESIST)),
        sub("APPR", struct.pack("<I", AP_PAINT))]))
    return [], armo, [body]


def paint_records():
    """The paint keywords, the 18 paint mods (a material swap each) and their free recipes."""
    kws = [keyword(AP_PAINT, "ap_Assault_Paint", 2, "Paint"), keyword(MA_PAINT, "ma_Assault_Paint", 5)]
    omods, cobjs = [], []
    for i, (edid_, name, mswp, desc) in enumerate(PAINTS):
        props = []
        if mswp is not None:
            props.append(struct.pack("<III", 4, 2, 13) + struct.pack("<II", ROBOT_MSWP | mswp, 441) + bytes(4))      # MaterialSwaps, add
        omods.append(record("OMOD", OMOD_PAINT + i, b"".join([
            text("EDID", "AssaultPaint_" + edid_), text("FULL", name), text("DESC", desc or "Paints the Assaultron plating, as the robot workbench does."),
            sub("DATA", omod_data(AP_PAINT, props)), sub("MNAM", struct.pack("<I", MA_PAINT))])))
        cobjs.append(record("COBJ", COBJ_PAINT + i, b"".join([
            text("EDID", "co_AssaultPaint_" + edid_), sub("DESC", bytes(4)),     # free, as the robot workbench and power armor paints are
            sub("CNAM", struct.pack("<I", OMOD_PAINT + i)), sub("INTV", struct.pack("<HH", 1, 0))])))
    if len(PAINTS) > 32:
        raise SystemExit("FAIL: more paints than the id block holds (32)")
    return kws, omods, cobjs


def base_recipe():
    """The chemistry station builds the bare frame: shown once the robot workbench is craftable (vanilla's own condition) and Armorer 1."""
    cond_stage = bytes.fromhex("000000000000803f3b000000") + struct.pack("<II", QUEST_ROBOT_WORKBENCH, STAGE_ROBOT_WORKBENCH) + bytes.fromhex("0000000000000000ffffffff")      # GetStageDone == 1
    assert len(cond_stage) == 32
    return record("COBJ", BASE_RECIPE, b"".join([
        text("EDID", "co_AssaultFrameBase"),
        sub("FVPA", b"".join(struct.pack("<II", c, n) for c, n in BASE_COMPONENTS)),
        text("DESC", "Build the Assaultron frame: its own metal body, worn as underarmor. Colour is added as a mod at the armor workbench; armor pieces are worn over it."),
        sub("CTDA", cond_stage), sub("CTDA", perk_condition(PERK_ARMORER_1)),
        sub("CNAM", struct.pack("<I", FRAME_ARMO)), sub("BNAM", struct.pack("<I", WORKBENCH_CHEMLAB)),
        sub("FNAM", struct.pack("<I", RECIPE_UTILITY)), sub("INTV", struct.pack("<HH", 1, 0))]))


# ---- naming (owner, 2026-12-06): the installed model's name goes in front of the piece's own name ("Voltaic Left Arm") ----
def marker_id(name):
    i = kits.prefixes().index(name)
    if i >= 64:
        raise SystemExit("FAIL: more distinct model names than marker keywords (64)")
    return NAMING_MARKER_BASE + i


def naming_records():
    """(keywords, innr): one marker keyword per distinct model name (a model mod adds its own), and one naming rule for every piece: the marker's name as a prefix, as vanilla's dn_Clothes is laid out
    (ten rulesets, the first holding the keyword rules and the third the plain name rule '*'). Prefix only: the game cannot put a word after the name. The plugin is not localized, so the words are text."""
    names = kits.prefixes()
    keywords = [keyword(marker_id(n), "Assault_Model_" + n.replace(" ", ""), 0) for n in names]
    rules = [sub("WNAM", n.encode("cp1252") + b"\0") + sub("KSIZ", struct.pack("<I", 1)) + sub("KWDA", struct.pack("<I", marker_id(n))) + sub("YNAM", struct.pack("<H", BASE_RULE_INDEX)) for n in names]
    vnam = lambda n: sub("VNAM", struct.pack("<I", n))
    innr = record("INNR", NAMING_ID, b"".join([text("EDID", "AssaultPieceNaming"), sub("UNAM", struct.pack("<I", INNR_ARMOR)), vnam(len(names))] + rules
                                              + [vnam(0), vnam(1), sub("WNAM", b"*\0"), sub("YNAM", struct.pack("<H", BASE_RULE_INDEX))] + [vnam(0)] * 7))
    return keywords, innr


def default_template(omod, name):
    """The default object template (as the 0.8 Hydraulic frame had it, played in game): a crafted piece comes with this model mod already installed."""
    return (sub("OBTE", struct.pack("<I", 1)) + sub("OBTF", b"") + text("FULL", name)
            + sub("OBTS", struct.pack("<II", 1, 0) + bytes(4) + bytes.fromhex("ffff01000000") + struct.pack("<IBBB", omod, 0, 0, 1)) + sub("STOP", b""))


# ---- the pieces ----
def piece_records():
    """Every piece: (keywords, armos, armas, omods, miscs, cobjs). One ARMO per piece; one addon, model mod, loose mod and recipe per model."""
    kw, armos, armas, omods, miscs, cobjs = [], [], [], [], [], []
    table = values.rows()
    by_piece = {}
    for p, k, limb, side, slot, label, name, model in kits.models():
        by_piece.setdefault(p, []).append((k, name, model))
    lining_ap = {host: ap for _, _, ap, _, host in LINING_SLOTS}
    for p, (key, slot, suffix, label, piece_name, part) in enumerate(kits.PIECES):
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
        ikw = (OBJECT_TYPE_ARMOR, ma)
        aps = [ap] + ([lining_ap[key]] if key in lining_ap else [])
        armos.append(record("ARMO", armo_id, b"".join([
            text("EDID", "AssaultPiece" + (side + limb if side else limb)), sub("OBND", BOUNDS), sub("PTRN", struct.pack("<I", PREVIEW)), text("FULL", piece_name),
            text("MOD2", FRAME_GROUND), sub("BOD2", struct.pack("<I", 1 << (slot - 30))), sub("RNAM", struct.pack("<I", HUMAN)),
            sub("KSIZ", struct.pack("<I", len(ikw))), sub("KWDA", struct.pack("<%dI" % len(ikw), *ikw)),
            text("DESC", "An Assaultron %s worn over the Assaultron Frame. Pick its armor model at the armor workbench." % label.lower()),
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
            sub("FNAM", struct.pack("<I", RECIPE_UTILITY)), sub("INTV", struct.pack("<HH", 1, 0))])))
        base = armo_id
        for k, name, model in models:
            row = table[(label, name)]
            numbers = ([p_int(6, 2, row["dr"])] if row["dr"] else []) + ([p_pair(9, ENERGY, float(row["er"]))] if row["er"] else []) + ([p_pair(9, RADIATION, float(row["rr"]))] if row["rr"] else []) \
                + ([p_float(4, 2, row["weight"])] if row["weight"] else []) + ([p_int(5, 2, row["value"])] if row["value"] else [])
            omods.append(record("OMOD", base + 0x08 + k, b"".join([
                text("EDID", "AssaultPiece%s_%s" % (short, model)), text("FULL", name), text("DESC", "The %s armor model of the %s." % (name, label.lower())),
                sub("DATA", omod_data(ap, [p_int(7, 0, k + 1), p_form(3, marker_id(name))] + ([p_form(0, RIDER_ENCH)] + [p_pair(10, RIDER_AV[av], float(points)) for av, points in kits.RIDERS[(p, k)]] if RIDER_TEST and (p, k) in kits.RIDERS else []) + numbers)), sub("MNAM", struct.pack("<I", ma)), sub("LNAM", struct.pack("<I", base + 0x20 + k))])))
            miscs.append(loose_mod(base + 0x20 + k, "AssaultPiece%s_%s" % (short, model), "%s (%s Armor Model)" % (name, label)))
            cobjs.append(record("COBJ", base + 0x38 + k, b"".join([      # the workbench lists a piece only if its model mods have a recipe: the robot workbench's own materials, perks and unlock (docs/values.md)
                text("EDID", "co_AssaultPiece%s_%s" % (short, model)), recipe_parts(row)] + recipe_gates(row)
                + [sub("CNAM", struct.pack("<I", base + 0x08 + k)), sub("INTV", struct.pack("<HH", 1, 0))])))
    return kw, armos, armas, omods, miscs, cobjs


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
    return [(addon_id(p, k), slot, model, limb == "Arm") for p, k, limb, side, slot, label, name, model in kits.models()]


def build():
    f_kws, f_armo, f_armas = frame_records()
    p_kws, p_armos, p_armas, p_omods, p_miscs, p_cobjs = piece_records()
    l_kws, l_omods, l_miscs, l_cobjs = lining_records()
    pa_kws, pa_omods, pa_cobjs = paint_records()
    n_kws, n_innr = naming_records()
    r_mgefs, r_ench = rider_records() if RIDER_TEST else ([], None)
    groups = [("KYWD", pa_kws + l_kws + p_kws + n_kws), ("INNR", [n_innr]), ("MGEF", r_mgefs), ("ENCH", [r_ench] if r_ench else []), ("ARMO", [f_armo] + p_armos), ("ARMA", f_armas + p_armas),
              ("OMOD", pa_omods + l_omods + p_omods), ("MISC", l_miscs + p_miscs), ("COBJ", [base_recipe()] + pa_cobjs + l_cobjs + p_cobjs)]
    # one id, one record: a collision would silently overwrite a record in game
    seen = {}
    for tag, recs in groups:
        for r in recs:
            fid = struct.unpack_from("<I", r, 12)[0]
            if fid in seen:
                raise SystemExit("FAIL: id %08X is used twice (%s and %s)" % (fid, seen[fid], tag))
            seen[fid] = tag
    print("Assault.esp: %d records (%s); %d piece models on %d pieces, %d lining options, %d paints" % (
        len(seen), ", ".join("%s %d" % (t, len(r)) for t, r in groups), len(kits.models()), len(kits.PIECES), len(l_omods), len(PAINTS)))
    groups = [(t, r) for t, r in groups if r]
    count = sum(len(r) for _, r in groups) + len(groups)
    header = record("TES4", 0, b"".join([
        sub("HEDR", struct.pack("<fiI", 1.0, count, 0x900)), text("CNAM", "voodoogroves"),
        text("MAST", "Fallout4.esm"), sub("DATA", bytes(8)),
        text("MAST", "DLCCoast.esm"), sub("DATA", bytes(8)),
        text("MAST", "DLCRobot.esm"), sub("DATA", bytes(8))]), flags=0x200)
    return header + b"".join(group(tag, r) for tag, r in groups)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], "wb") as f:
        f.write(build())
    print(sys.argv[1])
