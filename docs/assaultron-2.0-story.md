# Assaultron armor 2.0: story draft

Phase: Concept. Started 2026-12-24. Brainstorming, not canon. Nothing here is built or tested.

**Who said what:** [O] is the owner's, in chat. [G] is from the owner's early Gemini draft: inspiration only. [C] is Claude's suggestion, not agreed unless it says so.

## The story in short

A pre-war Army and RobCo program, **Einherjar** [O], tried to get wounded and dying soldiers back into the fight by moving them into Assaultron bodies [O, G]. It was hidden in a sealed bay off Vault 111 [O, G].

After the bombs, the researchers used the procedure on themselves. It worked, but they grew impatient and left before they had healed [O]. The radiation outside ruined them, and they became the Ghoul-atrons [O, G].

Two people waited: Betsy Moreland and Dr. Howard Whitaker [O]. Both came through whole. Whitaker went out later and died in the wasteland, as himself and not as a ghoul [O]. Betsy is still nervous about the outside, so she stays [O]. She thinks she has since perfected the change [O].

**The myth:** Orpheus lost Eurydice because he looked back too soon. The researchers "looked back" by leaving early. Betsy did not [O]. Whether this stays alongside the Norse name is undecided [O].

**The name:** the einherjar are the dead warriors of Valhalla, who fight each day, are made whole again and wait for the last battle. It is also a pun, and the pun is the point: **(E)in her jar** [O]. See the sign, below.

## Characters

| Name | Who they are |
|---|---|
| **Betsy Moreland** | Research aide [G]. The one who waited [O]. An Assaultron in a lab coat [C, from the owner's older note about an Assaultron character in clothing]. Kind and nervous, not scheming [C]. Her head is in a Nuka-Girl helmet, "in her jar" [O]. |
| **Dr. Howard Whitaker** | Researcher who headed for University Point [G]. He also waited, so he healed; he died in the wasteland and is not a ghoul [O]. He went out to find generator parts and meant to come back [C]. |
| **Betsy and Whitaker** | Mentor and close friend, not a romance. He taught her to wait, and promised to come back [C; the owner left this to Claude]. |
| **Ghoul-atrons** | The other researchers: changed, not healed, ruined by radiation [O]. |
| **Headless Assaultrons** | Dormant bodies still waiting for a head [C]. No head laser, so melee only [C]. |

## The sign gag

- EINHERJAR in marquee or neon letters, with the E unlit or broken, so it reads **INHERJAR** [O].
- The sign is dark at first. When you repair the generator it lights up, all but the E, just before the trailer opens and you see her [C].
- Nobody explains it, or Betsy is quietly pleased if you ask [C].
- The Army would have used a plain stencil, so Betsy built the sign herself out of boredom [C].

## Quest flow

1. **The door.** A new door off Vault 111 [O]. You can see it on the way out, but it is sealed [C].
2. **Discovery.** You meet a wandering Ghoul-atron carrying Whitaker's note and passkey [G]. It is another researcher, not Whitaker [C]. The passkey opens the door [C].
3. **Infiltration.** Fight through the Ghoul-atrons in the bay and find the sealed trailer [G].
4. **Contact.** Betsy speaks over the intercom and asks for generator parts [G].
5. **Recovery.** The parts are at University Point, on Whitaker's body [C]. He is dead but not rotted into a ghoul, which shows the change can last outside. His last holotape is for Betsy [C].
6. **Defense.** Betsy warns you that the power might wake "the others" [C]. Repairing the generator wakes the headless Assaultrons [G]. Send them in waves instead of 12 at once [C].
7. **Meeting Betsy.** The trailer opens and you see what she is [C]. She offers you the change [C]. She believes she has perfected it, but you would be the first to try it: a gamble [O]. The risk is story only; the change never fails at random [C].
8. **The change.** You enter the pod, the screen fades, and you come out with a robot body and your own head. Your headless human body stays in the pod [O]. Your companion may react (see `assaultron-2.0-cast.md`) [O].
9. **After.** The lab gets a direct fast travel option [O]. You travel back there to change again [O]. Betsy stays and looks after your body [C].

## Betsy's head: still being thought through (owner, 2026-12-31)

Newer than the rest of this file. Where they disagree, this is the current direction, but it is not settled.

- When you find her, Betsy is **only a head**, detached, in her jar on a desk. She has been there a long time, waiting for someone to help [O].
- She was doing maintenance on herself while Whitaker was out [O, "or"], and the power failed [C]. So she had already finished her change and healed, as the story above says.
- Without power she cannot control the arms [O]. Read here as the lab's surgical arms.
- There may be two frames inside. Once you restore the power, she is back on hers [O, "maybe"]. The second is the one you get [C].
- Suggestion: the generator was already failing, Whitaker went for the parts, and she thought it would last long enough for a quick job [C].
- Suggestion: the player should see her in the jar before the arms put her back on her frame, or the pun is lost. So the trailer opens first, then the arms move [C].
- The lab coat goes on once she has her body back [C].
- Fits what exists: the vanilla cryopod model already has moving arm parts (Rhodes, `scratch/equip-lock/handoff.md`); what they look like in game is unchecked [C].

## Decided for the first version

- The frame is a body, reached only through the quest. The current chemistry station suit stays as it is [O].
- Changing happens at the lab only. No settlement object [O].
- The lab is behind a new door off Vault 111, with fast travel once found [O].
- Aggroed enemies cannot follow you in [O].
- Companions are allowed in [O].

## Rule for the body path: no power armor

The change is a body conversion (decided 2026-12-31), so the player cannot use power armor while a robot. That includes every PAX suit: robot or PAX, not both [O, 2026-12-31].

How, without the script extender (from web research, nothing tested) [C]:

1. **Block entry.** A hidden perk, held only while a robot, replaces the enter option on anything with the `FurnitureTypePowerArmor` keyword with a message such as "Your frame won't fit."
2. **Safety net.** If the player gets in some other way, a script calls `SwitchToPowerArmor(None)`, which the Creation Kit wiki says makes them get out on the spot.

Also [C]:

- The pod refuses a player who is wearing power armor.
- Turning human again removes the block at once.
- Betsy warns the player before the change.

Deck test, in order: the perk on a vanilla suit, on a PAX suit, then the safety net, then turning human and entering a suit normally.

## Saved for later

- The buildable trailer as a settlement object [G].
- Ghoul-atrons in random encounters across the Commonwealth [G]. Could be in the first version; undecided.
- Betsy gets a few new lines based on where you have been, and slowly grows braver [C].

## Open

- **Why can you leave safely when the researchers could not?** Betsy thinks she has perfected the change [O]. She may also make you wait until you have healed, during the fade [C; the owner said "and or"].
- **Why did Whitaker go out, and what killed him?** Suggestion: he went for the generator parts, and something ordinary killed him, such as raiders [C].
- **Betsy's voice: decided.** She talks from her jar, as Bradberton does in Nuka-World. Subtitles only at first; someone the owner knows records her later [O]. Record once her lines stop changing [C].
  - Deck check, in the Creation Kit: is Bradberton an actor or a talking object; does his face move; what gives his voice the jar effect [C].
- **What if the player kills Betsy or refuses?** Suggestion: the pod still works from her notes [C].
- **Names.** The program is Einherjar [O]. F.R.O.S.T. and Valkyrie are out because other mods use them. A web search on 2026-12-31 found no Fallout 4 mod called Einherjar, but it was not exhaustive. A Doom II mod is called "Project Einherjar", so avoid that exact phrase [C]. The quest still needs a name. Orpheus and Eurydice: undecided, perhaps private to Betsy and Whitaker [C].
- **Why does Betsy need the jar when the player does not?** Suggestion: her version of the change only works sealed, and the perfected one does not need it [C]. It could also be her reason, or excuse, for staying [C]. If Whitaker died of a cracked dome, his body shows the change can last, not that it is safe outside [C].
- **Deck checks for the helmet and sign:** is the Nuka-Girl dome clear enough to see a face; does it fit over a head on the Assaultron body; which vanilla or DLC neon or marquee letters exist, and can one be unlit while the rest are on.
- **The vault door.** Look: a vault door with a "restricted" sign [O, "maybe"]. Place our own, in the entrance area before the inner doors [C]. Web research, 2026-12-24 (nothing checked in the game files):
  - Normal game: players and guides report returning to the vault long after leaving, using the button outside.
  - Kellogg: only one source (the page for Nexus mod 44322, made for alternate starts) says the vault is unpowered and the main hall doors lock afterwards. Not confirmed elsewhere.
  - An Xbox player (GameFAQs) could reach the entrance area but found the inner doors inaccessible. Cause unknown. Our door would still have been reachable.
  - Alternate-start mods: the inner doors, and sometimes the main vault door, may never open. The passkey should also open the outside hatch, so the quest does not depend on the vault [C].
  - Deck checks: which scripts or quest stages change the vault's doors and power, then the play test below.
- **The lock:** whether the game stops the player swapping out of a locked body is untested (Rhodes, `scratch/equip-lock/handoff.md`).

## Play test: does Kellogg lock Vault 111? (not run yet)

The owner suspects the reported lockout was a misbehaving mod. The owner can run this.

**Run 1: is it Kellogg?**

1. Clean MO2 profile: the game, the DLCs and SKK Fast Start Reunions (Nexus 30926) only. Not Fast Start: it starts outside the vault and sets the vault doors to open by themselves, which would hide the cause.
2. Start normally, walk out of the vault and save. Keep the save for later tests.
3. Go straight back in. Note the main door, the inner doors and the lights.
4. Leave and use Fast Reunions (enable it before visiting Diamond City or Vault 114). It stops with Kellogg alive, so kill him yourself.
5. Return and check the same things.

**Run 2: does it still work with a skipped start?** The same, with SKK Fast Start New Game (Nexus 29227) added.

**While there:** screenshot the entrance area, especially blank walls big enough for a vault door, seen on the way out, with nothing important behind them.

If run 1 is clean, drop the Kellogg concern. Either way: many mods edit Vault 111, so add our door and sign without moving or changing anything vanilla [C].
