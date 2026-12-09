# Note: piece naming and body (frame) mods

Owner's input, 2026-12-06, dropped for the build thread while the owner researches. Not yet decided in `docs/v0.9.md` (it covers naming only as plan item 7 and the open question "Names"). Fold into the spec when settled. Items marked **(owner)** are stated; **(proposal)** are open.

## 1. Naming

- **Model prefix (owner):** a piece's name is prefixed by its model, "Voltaic" or "Primal" (and the other kits), the way 0.8 prefixed the frame ("Fury Assault Frame"). Done with a naming rule per piece type; prefix only, a suffix is not possible (handoff, 2026-12-05).
- **Piece names (owner, leaning):** put the limb first and the side in brackets, so both arms and both legs sort together in the pip-boy list: **"Arm (left)"**, **"Arm (right)"**, **"Leg (left)"**, **"Leg (right)"**. With the prefix: "Voltaic Arm (left)".
- **Open, worth a look:** "Assault Frame" against "Assaultron" in the names (the item is the Assaultron's own body, so "Assaultron Arm (left)" is accurate, "Assault Frame Arm (left)" is our term and ties to the mod name). **(proposal)** keep "Assault Frame" for the body item and plain limb names for the pieces; the prefix already says which robot kit it is. Check how the naming rule reads when the model is a mixed kit ("Fury Plate").
- Check the sort in game: the pip-boy sorts by name, so the prefix will separate left from right pieces of different models. Bracketed side after the limb only keeps pairs together within one model.

## 2. Body (frame) mods, like the torso's generic mods

The **body item** (the frame, slots 33 to 40), not the chest piece / front armor, gets a set of generic mods of its own, the way a vanilla torso piece has generic mods (linings and the like). Candidate effects **(owner)**:

| Candidate | Source / note |
|---|---|
| Stealth, as the Chinese stealth suit | Vanilla stealth armor, see Alexandria `fo4-modular-armor-mods` ("how vanilla stealth armor works"). Owner is unsure it belongs on the player-facing list. |
| Tesla field | An electric damage aura. The Voltaic frame already has the Overboss EMP field (handoff); check whether it can be reused as a body mod rather than a Voltaic-only effect. |
| Radiation field | Owner thinks one exists; not verified. Find it before promising it. The 2026-12-04 decision dropped the radiation *rider* (too brief to confirm) but a field is a different effect. |

- **Healing: not offered (owner)**: not a good one for the player to have.
- **Stealth: maybe not (owner)**: undecided. Infiltrator already carries stealth on the 0.8 frames; if the pieces carry stealth effects, a body stealth mod may double up.

### Open
- Which of the three survive (stealth is the doubtful one).
- Whether they are one mod slot (pick one) or independent mods.
- Cost and gate per mod; where they sit in the slot order (the workbench list order is odd, handoff 2026-12-05).
- Interaction with the on-hit perk crowding finding: a field is a passive effect or a spell, not a hit perk, so it should not crowd riders, but untested.

## 3. The robot's own torso misc mods (mined 2026-12-06, `DLCRobot.esm`, `DLC01Bot_Torso_Misc_*`)

The game's list is nine, plus Null and the Mechanist antennas (cosmetic). Names and descriptions are the game's strings.

| Mod | In game | Fit for the frame |
|---|---|---|
| Tesla Coils (`Cloak_EMP`) | Deals Energy damage to nearby enemies. | Yes, the owner's "tesla field". Voltaic's Overboss EMP field is a different record. |
| Radiation Coils (`Cloak_Radiation`) | Deals Radiation damage to nearby enemies. | Yes, the owner's "radiation field". It is the game's own, so it exists. |
| Resistance Field (`Cloak_Shield`) | Increases Damage Resistance of nearby allies. | **(proposal)** yes: a small DR bump for the wearer. Check it counts the wearer, not only allies. |
| Stealth Field (`Cloak_Stealth`) | Increases Stealth of nearby allies. | Owner doubtful. Allies only, so likely no use to a lone player. |
| Regeneration Field (`Cloak_Heal`) | Heals nearby human allies, outside combat. | Owner: no. Human allies only, so it would not heal the robot wearer anyway. |
| Sensor Array (`Cloak_Detection`) | Increases Perception of nearby allies. | **(proposal)** maybe: a plain +Perception. |
| Recon Sensors (`Cloak_Recon`) | Tracks targets. | **(proposal)** maybe, if it shows targets on the compass; untested for the player. |
| Hacking Module / Lockpick Module | Adds a hacking / lock picking subroutine. | **(proposal)** yes, the robot-flavoured ones: terminal and lock help for the wearer. Check they act for a player and not only a robot companion; if not, our own perk. |

All of these are companion-robot mods written for allies, so each one needs a test that it affects a player wearing it. Cloning the effect and re-aiming it at the wearer (as the Voltaic energy did) is the fallback.

**Suggested body set, small:** Tesla Coils, Radiation Coils, Resistance Field, one utility (Hacking or Lockpick Module, or both), and Null. Stealth and Sensor Array are the ones to cut.

## 4. Healing and radiation: the frame is a machine (owner, 2026-12-06)

The wearer is the Assaultron's body, so human medicine should not work on it. All **(proposal)** until the owner decides; each is a separate choice.

- **Stimpaks less effective, or not at all.** The robot's own heal is the Robot Repair Kit (`DLC01RepairKit`, `0x01004F12`, ALCH, Automatron). Option: while the frame is worn, stimpaks heal a fraction (or nothing) and the repair kit works in full. Needs a way to detect the frame on the player and change an item's effect: a conditioned effect on the item (vanilla conditions can test a keyword or perk on the player) or a worn-effect that counters it. Check whether the repair kit already heals the player (it may be conditioned on robots only).
- **RadAway ineffective** likewise. A machine does not need it, and it keeps the body-radiation story straight.
- **If RadAway is out, radiation needs an answer:** (a) a general **radiation decay** on the frame (a slow constant removal, an enchantment value or a small script on a timer), or (b) a **high radiation resistance**. The frame has 60 radiation already (handoff, v0.9 spec); "high" here means near-immunity, e.g. 100 plus a Radiation Coils mod that turns incoming radiation into output. Decay is the safer pick, since a resistance cap leaves long-term exposure; resistance is the easier build.
- **Why it hangs together:** healing from the repair kit only, radiation gone by itself, so the frame has its own upkeep and the vanilla meds are not a free fix. Risk: a player in a big radiation area with no means of cure can be stuck; decay should be fast enough to matter.
- Open: does it apply to food, drink and Med-X (all human); where the repair kit comes from for a player (Automatron vendors, crafting, the robot workbench); and whether to log this as a design decision when the owner settles it.

## 5. Player-centred body mods: what replaces the ally auras (owner, 2026-12-06)

Owner's direction: the robot's torso mods are written for allies; the frame's body mods should be about the wearer. **Stealth Field becomes plain Stealth** (for the wearer; the stealth idea in section 2 stands in that form). The **Resistance Field** and the **Regeneration (healing) aura** do not feel player-ish, so they are dropped from the set and need replacements. Nothing decided; this is a list to think from.

**Power armor's torso misc mods** (mined 2026-12-06, `Fallout4.esm`, `PA_*_Torso_Misc_*`; the game's strings):

| Mod | In game | Idea for the frame |
|---|---|---|
| Tesla Coils | Deals Energy damage to nearby enemies. | Same as the robot's. Keep. |
| Emergency Protocols | Below 20% health, speed +25% and incoming damage -50%. | Strong fit: a machine's last-stand mode. Needs a condition on health (vanilla has the effect to clone). |
| Medic Pump | Auto-uses a Stimpak when health is low. | Conflicts with the stimpak nerf below; could be a repair-kit pump instead (uses the Robot Repair Kit). |
| Blood Cleanser | Reduces chance of addiction from drugs. | Fits the drug-effectiveness rethink below. |
| Reactive Plates | Reflects 50% of melee damage to the attacker. | Fits a melee frame; pairs with the Warmonger / Merciless riders, but check it does not crowd them. |
| Kinetic Dynamo | Taking damage recharges Action Points. | Good for a fighter frame. |
| Core Assembly | Increases Action Point refresh speed. | Plain stat mod. |
| Motion-Assist Servos | Increases Strength. | Ties to the open base-frame Strength boost (v0.9, "Base frame strength"). |

**Ideas that are not vanilla** (own effects; all untested): a **rad scrubber** (constant radiation decay, section 4), **overclock** (short speed or damage burst, then a cooldown), **self-repair** (slow health regeneration out of combat for the wearer, the player-centred cousin of the dropped aura, needs the repair-kit or no-stimpak story to hang together), **thermal vents** (fire and energy resistance), **gyro stabiliser** (less stagger, more carry weight).

**Working set to think from:** Stealth (wearer), Tesla Coils, Radiation Coils, plus two or three of Emergency Protocols, Reactive Plates, Kinetic Dynamo, a rad scrubber, a utility module (hacking or lockpick), and Null. Keep the list short: one body slot, one choice.

## 6. Wider survival rework: for later consideration (owner, 2026-12-06)

If the stimpak / RadAway change goes ahead, look at the whole human-needs system at once, so the frame is consistent. **Not scheduled; collect here, decide later.**

- **Drug effectiveness:** every aid item, not only stimpaks and RadAway: Med-X, Buffout, Psycho and the rest. A machine body would not take them; options are reduced, none, or inverted. Blood Cleanser (above) and addiction fit here.
- **Food and drink:** needs, effects and decay while the frame is worn (a robot does not eat; it needs fuel or power instead?). Survival mode already has hunger, thirst and sleep; the question is whether the frame turns them off, replaces them with an energy need, or leaves them.
- **Disease:** the game has no disease resistance (Alexandria `fo4-hazards-and-disease`: only the Hazmat poison-gas immunity exists) and Survival mode adds disease risk. A machine body could be immune; check what the Survival mode hooks allow.
- **Radiation:** the decay / resistance question from section 4 belongs here too.
- **Interactions to resolve first:** Survival mode on or off for the target player; whether any of this should be an option the owner toggles (a mod setting or a holotape) so it does not lock out people who just want the armor; how it reads to a reviewer on release (a large gameplay change under an armor mod).
- The design question underneath: **is the frame a suit or a body?** A suit gets mods; a body changes the rules for the player. Settle this before building any of it.
