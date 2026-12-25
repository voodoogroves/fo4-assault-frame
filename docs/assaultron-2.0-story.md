# Assaultron armor 2.0: story draft

Phase: Concept. Started 2026-12-24. Brainstorming, not canon. Nothing here is built or tested.

**Who said what:** [O] is the owner's, in chat. [G] is from the owner's early Gemini draft: inspiration only. [C] is Claude's suggestion, not agreed unless it says so.

## The story in short

A pre-war Army and RobCo program tried to save dying soldiers by moving them into Assaultron bodies [G]. It was hidden in a sealed bay off Vault 111 [O, G].

After the bombs, the researchers used the procedure on themselves. It worked, but they grew impatient and left before they had healed [O]. The radiation outside ruined them, and they became the Ghoul-atrons [O, G].

Two people waited: Betsy Moreland and Dr. Howard Whitaker [O]. Both came through whole. Whitaker went out later and died in the wasteland, as himself and not as a ghoul [O]. Betsy is still nervous about the outside, so she stays [O]. She thinks she has since perfected the change [O].

**The myth:** Orpheus lost Eurydice because he looked back too soon. The researchers "looked back" by leaving early. Betsy did not [O].

## Characters

| Name | Who they are |
|---|---|
| **Betsy Moreland** | Research aide [G]. The one who waited [O]. An Assaultron in a lab coat [C, from the owner's older note about an Assaultron character in clothing]. Kind and nervous, not scheming [C]. |
| **Dr. Howard Whitaker** | Researcher who headed for University Point [G]. He also waited, so he healed; he died in the wasteland and is not a ghoul [O]. He went out to find generator parts and meant to come back [C]. |
| **Betsy and Whitaker** | Mentor and close friend, not a romance. He taught her to wait, and promised to come back [C; the owner left this to Claude]. |
| **Ghoul-atrons** | The other researchers: changed, not healed, ruined by radiation [O]. |
| **Headless Assaultrons** | Dormant bodies still waiting for a head [C]. No head laser, so melee only [C]. |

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

## Decided for the first version

- Changing happens at the lab only. No settlement object [O].
- The lab is behind a new door off Vault 111, with fast travel once found [O].
- Aggroed enemies cannot follow you in [O].
- Companions are allowed in [O].

## Saved for later

- The buildable trailer as a settlement object [G].
- Ghoul-atrons in random encounters across the Commonwealth [G]. Could be in the first version; undecided.
- Betsy gets a few new lines based on where you have been, and slowly grows braver [C].

## Open

- **Why can you leave safely when the researchers could not?** Betsy thinks she has perfected the change [O]. She may also make you wait until you have healed, during the fade [C; the owner said "and or"].
- **Why did Whitaker go out, and what killed him?** Suggestion: he went for the generator parts, and something ordinary killed him, such as raiders [C].
- **Betsy's voice:** typed on a terminal, or a recorded robotic voice.
- **What if the player kills Betsy or refuses?** Suggestion: the pod still works from her notes [C].
- **Names.** The program and quest need one. F.R.O.S.T. and Valkyrie are out because other mods use them. Candidates: Orpheus for the program, Eurydice for the pod. Not yet checked against existing mods.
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
