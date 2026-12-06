ScriptName Assault:RiderProbe

; Rider probe: a test tool for the robot-style riders (bleed, poison, radiation, energy, stagger). Not part of the released mod; it ships only with a test build (ASSAULT_RIDER_TEST=1).
; Run from the console with the game running (the compiled script must be in the mod, see build/build.sh):
;
;   cgf "Assault:RiderProbe.Show"         one popup with your five rider values
;   cgf "Assault:RiderProbe.Run" 12       spawns a still feral ghoul (AI off, extra health) in front of you, waits for your first hit, then watches it for 12 seconds
;                                         and shows one popup: your values, the damage of the hit, the damage over time second by second, which effects were seen, radiation gained
;
; The dummy cannot show the scale of a damage-over-time effect; this reads the target's health directly. Compare runs with 1, 2, 4 and 6 bleed points to see whether the bleed rungs add up
; or only the highest applies. Hit once with the same weapon each time. Values below are ids in Fallout4.esm and DLCRobot.esm (the robot's own rider values).

ActorValue Function Av(int aiId, string asFile) global
	return Game.GetFormFromFile(aiId, asFile) as ActorValue
EndFunction

string Function Values() global
	Actor p = Game.GetPlayer()
	string s = "bleed " + (p.GetValue(Av(0x1254, "DLCRobot.esm")) as int)
	s += ", poison " + (p.GetValue(Av(0x1257, "DLCRobot.esm")) as int)
	s += ", radiation " + (p.GetValue(Av(0x1256, "DLCRobot.esm")) as int)
	s += ", energy " + (p.GetValue(Av(0x1292, "DLCRobot.esm")) as int)
	s += ", stagger " + (p.GetValue(Av(0x12A3, "DLCRobot.esm")) as int)
	return s
EndFunction

Function Show() global
	Debug.MessageBox("Rider values: " + Values())
EndFunction

; aiSeconds: how long to watch after the first hit (4 to 60)
Function Run(int aiSeconds = 12) global
	Actor pl = Game.GetPlayer()
	if aiSeconds < 4
		aiSeconds = 4
	endif
	if aiSeconds > 60
		aiSeconds = 60
	endif
	ActorValue hp = Av(0x2D4, "Fallout4.esm")
	ActorValue rads = Av(0x2E1, "Fallout4.esm")
	MagicEffect mBleed = Game.GetFormFromFile(0x1A03FD, "Fallout4.esm") as MagicEffect
	MagicEffect mPoison = Game.GetFormFromFile(0x0856FA, "Fallout4.esm") as MagicEffect
	MagicEffect mRads = Game.GetFormFromFile(0x0DCDFA, "Fallout4.esm") as MagicEffect
	MagicEffect mStagger = Game.GetFormFromFile(0x1E81A8, "Fallout4.esm") as MagicEffect
	MagicEffect mKnock = Game.GetFormFromFile(0x12A1, "DLCRobot.esm") as MagicEffect

	; the feral ghoul list the console notes used in game (player.placeatme 0022B62D); a super mutant id taken from the game files spawned an invisible target
	Form base = Game.GetFormFromFile(0x22B62D, "Fallout4.esm")
	ObjectReference r = pl.PlaceAtMe(base, 1, False, False, True)
	Actor t = r as Actor
	if t == None
		Debug.MessageBox("Rider probe: the target did not appear.")
		return
	endif
	t.Enable()
	t.EnableAI(False)
	t.StopCombat()
	float z = pl.GetAngleZ()
	t.MoveTo(pl, Math.sin(z) * 110.0, Math.cos(z) * 110.0, 0.0)
	t.ModValue(hp, 3000.0)
	t.RestoreValue(hp, 3000.0)
	int tries = 0
	while !t.Is3DLoaded() && tries < 20
		Utility.Wait(0.25)
		tries += 1
	endwhile
	if !t.Is3DLoaded()
		Debug.MessageBox("Rider probe: the target spawned but its model never loaded. Move to open ground and try again.")
		t.Disable()
		t.Delete()
		return
	endif
	Utility.Wait(0.5)
	float startHp = t.GetValue(hp)
	float startRads = t.GetValue(rads)
	Debug.Notification("Rider probe: hit the target once (" + (startHp as int) + " health, 30 seconds)")

	; wait for the first hit
	float cur = startHp
	int waited = 0
	while waited < 300 && cur > startHp - 0.5
		Utility.Wait(0.1)
		cur = t.GetValue(hp)
		waited += 1
	endwhile
	if cur > startHp - 0.5
		Debug.MessageBox("Rider probe: no hit in 30 seconds.")
		t.Disable()
		t.Delete()
		return
	endif

	; the hit has landed: what you carry, and the damage of the hit itself
	string mine = Values()
	float afterHit = cur
	float prev = cur
	bool sawBleed = False
	bool sawPoison = False
	bool sawRads = False
	bool sawStagger = False
	bool sawKnock = False
	string windows = ""
	float peak = 0.0
	int sec = 0
	while sec < aiSeconds
		int q = 0
		while q < 4
			Utility.Wait(0.25)
			if t.HasMagicEffect(mBleed)
				sawBleed = True
			endif
			if t.HasMagicEffect(mPoison)
				sawPoison = True
			endif
			if t.HasMagicEffect(mRads)
				sawRads = True
			endif
			if t.HasMagicEffect(mStagger)
				sawStagger = True
			endif
			if t.HasMagicEffect(mKnock)
				sawKnock = True
			endif
			q += 1
		endwhile
		cur = t.GetValue(hp)
		float lost = prev - cur
		if lost > peak
			peak = lost
		endif
		sec += 1
		windows += (lost as int) + " "
		prev = cur
	endwhile

	float total = afterHit - cur
	float radsGained = t.GetValue(rads) - startRads
	string report = "Rider probe\n" + mine + "\n"
	report += "Hit: " + ((startHp - afterHit) as int) + " damage (health " + (startHp as int) + " to " + (afterHit as int) + ")\n"
	report += "Damage in each second after: " + windows + "\n"
	report += "Total after the hit: " + (total as int) + ", the worst second: " + (peak as int) + "\n"
	report += "Effects seen: bleed " + sawBleed + ", poison " + sawPoison + ", radiation " + sawRads + ", stagger " + sawStagger + ", knockdown " + sawKnock + "\n"
	report += "Radiation gained by the target: " + (radsGained as int)
	Debug.Trace("Assault:RiderProbe " + report)
	Debug.MessageBox(report)
	t.Disable()
	t.Delete()
EndFunction
