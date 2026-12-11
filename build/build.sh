#!/usr/bin/env bash
# Build FO4-Assault from the installed game: models and plugin, laid out as an MO2 mod.
# Everything built is game-derived and goes outside git (default ~/Games/assault-build).
# Needs: Fallout 4 with all the DLCs (Automatron, Far Harbor, Nuka-World; 1.3), and baunpack (Rhodes scripts/fo76utils/build-baunpack.sh).
# Environment overrides: FO4, BAUNPACK, ASSAULT_BUILD
#
# v0.9 (cleaned up 2026-12-06): the Assault Frame (the robot body as underarmor) and seven pieces over it, each with a Model slot of robot-workbench kits (kits.py is the
# table). Models are written per kit by writebody.py (factory plates) and writehydra.py (one run per kit); the plugin by buildplugin.py; check_build.py fails the build if any
# model or first-person file the plugin names is missing. The 0.8 whole-frame models (Devil, Raider, Gorgon) and the test logger are no longer built.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
FO4="${FO4:-$HOME/.local/share/Steam/steamapps/common/Fallout 4}"
BAUNPACK="${BAUNPACK:-$HOME/.local/bin/baunpack}"
OUT="${ASSAULT_BUILD:-$HOME/Games/assault-build}"
EXTRACT="$OUT/extracted"
MOD="$OUT/Assault"
# Clean only what this script recreates: the extracted folder also holds the Warmonger and stealth-dominator study meshes.
rm -rf "$EXTRACT/robot" "$EXTRACT/wet" "${MOD:?}"
mkdir -p "$EXTRACT/robot" "$EXTRACT/wet" "$EXTRACT/stealth-dominator" "$MOD/Meshes/assaultron-armor/Armor"
# The Hydraulic frame parts, and the Marine wetsuit (the container model and the body's skin, neck and forearms).
(cd "$EXTRACT/robot" && "$BAUNPACK" "$FO4/Data/DLCRobot - Main.ba2" -- assaultronconstruction >/dev/null)
(cd "$EXTRACT/wet" && "$BAUNPACK" "$FO4/Data/DLCCoast - Main.ba2" -- dlc03/armor/combatunderarmor/foutfit.nif >/dev/null)
# The robot's own body parts and the factory armor plates.
(cd "$EXTRACT/stealth-dominator" && "$BAUNPACK" "$FO4/Data/DLCRobot - Main.ba2" -- dlc01_legsassaultron dlc01_torsoassaultron dlc01_armleftassaultron dlc01_armrightassaultron legleftarmorassaultronupper legrightarmorassaultronupper >/dev/null)
(cd "$EXTRACT/stealth-dominator" && "$BAUNPACK" "$FO4/Data/Fallout4 - Meshes.ba2" -- actors/robot/parts/legleftarmorassaultronlow actors/robot/parts/legrightarmorassaultronlow actors/robot/parts/frontarmorassaultron actors/robot/parts/reararmorassaultron actors/robot/parts/armleftassaultronarmor actors/robot/parts/armrightassaultronarmor >/dev/null)
# the Wasteland plate tiers (the rough frames), in their own folder
rm -rf "${EXTRACT:?}/wasteland-all"; mkdir -p "$EXTRACT/wasteland-all"
mkdir -p "$EXTRACT/satchel" && (cd "$EXTRACT/satchel" && "$BAUNPACK" "$FO4/Data/DLCRobot - Main.ba2" -- assaultronsatchel frontsatchelarmorassaultron rearsatchelarmorassaultron >/dev/null)
(cd "$EXTRACT/wasteland-all" && "$BAUNPACK" "$FO4/Data/DLCRobot - Main.ba2" -- assaultronwasteland >/dev/null)
python3 -I "$HERE/writebody.py" "$EXTRACT" "$MOD/Meshes/assaultron-armor/Armor"
python3 -I "$HERE/writehydra.py" "$EXTRACT" "$MOD/Meshes/assaultron-armor/Armor"
python3 -I "$HERE/writehydra.py" "$EXTRACT" "$MOD/Meshes/assaultron-armor/Armor" 01
python3 -I "$HERE/writehydra.py" "$EXTRACT" "$MOD/Meshes/assaultron-armor/Armor" 09
for T in sf sw w10 w09 w08 w07 w06 w05 w04 w03 w02 w01 kfury; do python3 -I "$HERE/writehydra.py" "$EXTRACT" "$MOD/Meshes/assaultron-armor/Armor" $T; done
# vanilla names and descriptions for the cloned lining mods (the plugin reads them at build time)
(cd "$EXTRACT" && "$BAUNPACK" "$FO4/Data/Fallout4 - Interface.ba2" -- strings/fallout4_en >/dev/null)
ASSAULT_BUILD="$OUT" python3 -I "$HERE/buildplugin.py" "$MOD/assaultron-armor.esp"
# the metal armor's recoloured material and texture (matched to the plating's colour): the heavy forearm's spike and clasps use it (Sinister Hand)
mkdir -p "$EXTRACT/matcmp" "$EXTRACT/texcmp"
(cd "$EXTRACT/matcmp" && "$BAUNPACK" "$FO4/Data/Fallout4 - Materials.ba2" -- materials/armor/metal/metalarmor1 >/dev/null)
(cd "$EXTRACT/matcmp" && "$BAUNPACK" "$FO4/Data/DLCRobot - Main.ba2" -- materials/actors/robot/constructionrobotkit >/dev/null)
for A in "$FO4/Data/Fallout4 - Textures"*.ba2; do (cd "$EXTRACT/texcmp" && "$BAUNPACK" "$A" -- armor/metal/metalarmor1_d actors/sentrybot/wastelandrobotkit_d actors/sentrybot/constructionrobotkit_d >/dev/null); done
python3 -I "$HERE/makeforearm.py" "$EXTRACT" "$MOD"
# the hand models (1.1): the wetsuit gloves, the metal armor's forearm and the Mechanist body (the container with every bone)
(cd "$EXTRACT/wet" && "$BAUNPACK" "$FO4/Data/DLCCoast - Main.ba2" -- dlc03/armor/combatunderarmor/fgloves.nif >/dev/null)
mkdir -p "$EXTRACT/mechanist" "$EXTRACT/metalarm" && (cd "$EXTRACT/mechanist" && "$BAUNPACK" "$FO4/Data/DLCRobot - Main.ba2" -- dlc01/armor/mechanist/mechanistbody.nif >/dev/null)
(cd "$EXTRACT/metalarm" && "$BAUNPACK" "$FO4/Data/Fallout4 - Meshes.ba2" -- armor/metal/farmr_lite_1.nif armor/metal/farmr_heavy_1.nif >/dev/null)
python3 -I "$HERE/writehands.py" "$EXTRACT" "$MOD/Meshes/assaultron-armor/Armor"
# 1.2: the combined hand and waist models
python3 -I "$HERE/writewaist.py" "$EXTRACT" "$MOD/Meshes/assaultron-armor/Armor"
# the Hydraulic Hand's paint: the Mechanist diffuse and material, tinted once per paint colour (the metal shape's material swaps)
mkdir -p "$EXTRACT/mechtex" && for A in "$FO4/Data/DLCRobot - Textures"*.ba2; do (cd "$EXTRACT/mechtex" && "$BAUNPACK" "$A" -- dlc01/armor/mechanist/mechanist_d >/dev/null); done
(cd "$EXTRACT/mechanist" && "$BAUNPACK" "$FO4/Data/DLCRobot - Main.ba2" -- dlc01/armor/mechanist/mechanist.bgsm >/dev/null)
python3 -I "$HERE/handpaint.py" "$EXTRACT" "$MOD"
# the frame's ground and workbench model (a static copy of the chassis and plates in the shell of the wetsuit's own ground model)
mkdir -p "$EXTRACT/coast" && (cd "$EXTRACT/coast" && "$BAUNPACK" "$FO4/Data/DLCCoast - Main.ba2" -- dlc03/armor/combatunderarmor/outfitgo.nif >/dev/null)
python3 -I "$HERE/make_ground.py" "$MOD" "$EXTRACT/coast/meshes/dlc03/armor/combatunderarmor/outfitgo.nif"
# the combined factory chest plate was only the ground model's source: it is not part of the mod, so it is not shipped
rm -f "$MOD/Meshes/assaultron-armor/Armor/AssaultPlateChest.nif"
# first-person arm models without the Voltaic hose and the Warmonger shoulder plates
python3 -I "$HERE/make1st.py" "$MOD"
# the rider probe (a console test tool, not part of the mod): compiled beforehand with build/compile.sh Assault:RiderProbe; shipped only with the rider test build
PEX="$HOME/Games/papyrus/out/Assault/RiderProbe.pex"
if [ "${ASSAULT_RIDER_TEST:-0}" = "1" ] && [ -f "$PEX" ]; then mkdir -p "$MOD/Scripts/Assault" && cp "$PEX" "$MOD/Scripts/Assault/RiderProbe.pex"; fi
# every model and first-person file the plugin names must exist
python3 -I "$HERE/check_build.py" "$MOD"
# the plugin must carry what docs/values.md says (resistances, weight, materials, perks, unlocks)
python3 -I "$HERE/check_values.py" "$MOD"
echo "built $MOD"
