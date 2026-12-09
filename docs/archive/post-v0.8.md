# After v0.8: ideas, not scheduled

Owner's ideas for after the first playable version (2026-12-05). **Not being worked on.** Nothing here is designed; open questions are listed, not guessed at. When one is picked up, move its spec into `docs/` and its open questions into the handoff.

## 1. A discovery quest, and the frame as a body (a "conversion")

- A quest to find or start the frame, replacing today's "build it at the chemistry station" start (the recipe stays for now).
- The frame swaps in as **a body**, treated as a conversion of the player and not as underarmor.
- Open: what a body swap changes (race, skeleton, a script) against today's bound item (body slots 33 to 45, vanilla female body only); how the quest hands it out.

## 2. Build individual limbs (mix and match)

- Choose and build limbs one at a time, like the robot workbench does, so a player can mix legs (and arms) from different frames.
- Open: whether this means putting the player's own head into the robot workbench (the way Jezebel does) while leaving hands alone so guns still work, or something else. Not yet looked at.
- Today the Armor option swaps the whole frame at once (`AddonIndex`); per-limb choice would be a different split of the same models.

## 3. Wearing clothing over or with the frame

- Let the frame wear clothing: a lab coat or a dress, for example. The owner wants this for an Assaultron character in the quest, and expects players to want it too.
- Owner's idea: it may be slot work, the way "overcoat" mods (a Maxson overcoat, shirtless outfits) claim a different slot. Fine by the owner.
- The shoulders are wider than a human's, so clothing will need resizing for the Assaultron body.
- Today no other armor layers on the frame, because it replaces the body slot (decision 2026-12-03 in Rhodes `docs/decisions.md`). Open: which slots clothing can use without fighting the frame.
