class_name Sim
extends RefCounted
## Quick match simulation used for "Sim match" and for every match the player doesn't play.

static var _xi_cache := {}


static func xi(team_id: String) -> Array:
	if not _xi_cache.has(team_id):
		var arr = []
		for s in Game.lineup(team_id):
			arr.append(s["pid"])
		_xi_cache[team_id] = arr
	return _xi_cache[team_id]


static func strength(team_id: String) -> float:
	var s = 0.0
	var ids = xi(team_id)
	for pid in ids:
		s += float(Game.player(pid)["ovr"])
	return s / max(1, ids.size())


static func _poisson(lam: float) -> int:
	var L = exp(-lam)
	var k = 0
	var p = 1.0
	while true:
		p *= randf()
		if p <= L:
			return k
		k += 1
		if k > 12:
			return k
	return k


static func _pick(ids: Array, weight: Callable) -> String:
	var tot = 0.0
	var ws = []
	for pid in ids:
		var w: float = weight.call(Game.player(pid))
		ws.append(w)
		tot += w
	var r = randf() * tot
	for i in ids.size():
		r -= ws[i]
		if r <= 0:
			return ids[i]
	return ids[-1]


const SCORE_W := {"ST": 5.0, "LW": 3.5, "RW": 3.5, "CAM": 3.0, "LM": 2.0, "RM": 2.0, "CM": 1.5, "CDM": 0.7,
	"LB": 0.6, "RB": 0.6, "CB": 0.6, "GK": 0.0}
const ASSIST_W := {"CAM": 4.0, "LW": 3.2, "RW": 3.2, "LM": 3.0, "RM": 3.0, "CM": 2.6, "ST": 2.0, "LB": 1.6,
	"RB": 1.6, "CDM": 1.2, "CB": 0.5, "GK": 0.1}


static func _goal_event(side: int, ids: Array, minute: int) -> Dictionary:
	var scorer = _pick(ids, func(p): return SCORE_W.get(p["pos"], 1.0) * pow(float(p["a"][1]) / 70.0, 2.0))
	var assist = ""
	if randf() < 0.75:
		var others = ids.filter(func(x): return x != scorer)
		assist = _pick(others, func(p): return ASSIST_W.get(p["pos"], 1.0) * pow(float(p["a"][2]) / 70.0, 2.0))
	return {"type": "goal", "side": side, "pid": scorer, "assist": assist, "minute": minute}


## first_leg: [home_goals, away_goals] of the first leg from THIS match's home team's point of view.
static func play(home: String, away: String, neutral := false, decider := false, first_leg := []) -> Dictionary:
	var sh = strength(home)
	var sa = strength(away)
	var adv = 0.0 if neutral else 0.18
	var lh = clampf(1.25 * exp((sh - sa) / 9.0) + adv, 0.15, 4.5)
	var la = clampf(1.05 * exp((sa - sh) / 9.0), 0.15, 4.5)
	var hg = _poisson(lh)
	var ag = _poisson(la)
	var events = []
	var hx = xi(home)
	var ax = xi(away)
	for i in hg:
		events.append(_goal_event(0, hx, randi_range(1, 90)))
	for i in ag:
		events.append(_goal_event(1, ax, randi_range(1, 90)))
	var et = false
	var pens = []
	if decider:
		var th = hg + (int(first_leg[0]) if first_leg.size() == 2 else 0)
		var ta = ag + (int(first_leg[1]) if first_leg.size() == 2 else 0)
		if th == ta:
			et = true
			var eh = _poisson(lh * 0.3)
			var ea = _poisson(la * 0.3)
			for i in eh:
				events.append(_goal_event(0, hx, randi_range(91, 120)))
			for i in ea:
				events.append(_goal_event(1, ax, randi_range(91, 120)))
			hg += eh
			ag += ea
			if th + eh == ta + ea:
				pens = shootout()
	events.sort_custom(func(a, b): return a["minute"] < b["minute"])
	return {"hg": hg, "ag": ag, "et": et, "pens": pens, "events": events, "lineups": [hx, ax]}


static func shootout() -> Array:
	var h = 0
	var a = 0
	for i in 5:
		if randf() < 0.76: h += 1
		if randf() < 0.76: a += 1
	while h == a:
		var x = randf() < 0.72
		var y = randf() < 0.72
		h += int(x)
		a += int(y)
	return [h, a]
