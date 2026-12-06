#!/usr/bin/env python3
"""Fail the build if the plugin names a model it does not have. Run after build.sh's steps:  python3 -I check_build.py MODDIR

Every piece addon (buildplugin.addon_plan) must have its model file, every arm addon its `_1st` first-person file (owner, 2026-12-05: "make the build fail if an arm model has no
first-person file, so none is missed"), and the plugin must exist. Reports models written but never used (orphans) without failing: the writers may produce more than the plugin offers."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buildplugin as B  # noqa: E402


def main():
    mod = sys.argv[1]
    folder = os.path.join(mod, "Meshes/Assault/Armor")
    bad, used = [], set()
    for addon, slot, model, first_person in B.addon_plan():
        for stem in ([model] + ([model + "_1st"] if first_person else [])):
            used.add(stem + ".nif")
            if not os.path.exists(os.path.join(folder, stem + ".nif")):
                bad.append("%08X %s.nif" % (addon, stem))
    used |= {"AssaultChassis.nif", "AssaultChassis_1st.nif", "AssaultPlateChest.nif"}      # the frame's body, and the combined factory chest plate the ground model is made from
    if not os.path.exists(os.path.join(mod, "Assault.esp")):
        bad.append("Assault.esp")
    if not os.path.exists(os.path.join(mod, "Meshes/Assault/AssaultFrameGO.nif")):
        bad.append("Meshes/Assault/AssaultFrameGO.nif (the frame's ground model)")
    orphans = sorted(f for f in os.listdir(folder) if f.endswith(".nif") and f not in used)
    if orphans:
        print("check_build: %d model files are written but not used by any piece: %s" % (len(orphans), ", ".join(orphans)))
    if bad:
        sys.exit("FAIL: the plugin names files the build did not make:\n  " + "\n  ".join(bad))
    print("check_build: %d piece addons, every model and first-person file is there" % len(B.addon_plan()))


if __name__ == "__main__":
    main()
