class_name Tournament
extends RefCounted
## Tournament engine. A tournament is a plain Dictionary (so it saves to JSON):
##   build(comp_id, mode, user_team) -> state
##   next_user_fixture(state), sim_round(state), record_result(state, fid, result)
## Formats supported: league (single/double round-robin, optional regional groups),
## groups (+best thirds, nation/continent separation), swiss (Kings Cup league phase),
## knockout (byes/preliminary round, one or two legs, separation rules, neutral finals).

const SPHERE := "The Sphere"

# ------------------------------------------------------------------ catalogue
static func catalogue() -> Array:
	## Menu list: [id, name, scope, group label]
	return [
		["slL", "Super Lions League", "club", "World League"], ["elL", "Elephants League", "club", "World League"],
		["eaL", "Eagles League", "club", "World League"], ["buL", "Buffalo League", "club", "World League"],
		["rhL", "Rhino League", "club", "World League"],
		["kgc", "Kings Cup", "club", "Global club cups"], ["asc", "The Association Cup", "club", "Global club cups"],
		["spc", "Super Cup", "club", "Global club cups"], ["wnc", "Winners Cup", "club", "Global club cups"],
		["slC", "Pride Cup", "club", "Tier cups"], ["elC", "Tusk Trophy", "club", "Tier cups"],
		["eaC", "Talon Cup", "club", "Tier cups"], ["buC", "Horn Cup", "club", "Tier cups"],
		["rhC", "Charge Cup", "club", "Tier cups"],
		["afcc", "Africa Club Cup", "club", "Continental club cups"], ["eucc", "European Club Cup", "club", "Continental club cups"],
		["ascc", "Asian Club Cup", "club", "Continental club cups"], ["sacc", "South American Club Cup", "club", "Continental club cups"],
		["nacc", "North American Club Cup", "club", "Continental club cups"], ["occc", "Oceania Club Cup", "club", "Continental club cups"],
		["wcr", "World Crown", "national", "Global national cups"], ["smt", "Summit Cup", "national", "Global national cups"],
		["ubc", "Ubuntu Cup", "national", "Continental national cups"], ["chc", "Charlemagne Cup", "national", "Continental national cups"],
		["msn", "Monsoon Cup", "national", "Continental national cups"], ["cnd", "Condor Cup", "national", "Continental national cups"],
		["wq_afr", "World Crown Qualifying - Africa", "national", "World Crown qualifying"],
		["wq_eur", "World Crown Qualifying - Europe", "national", "World Crown qualifying"],
		["wq_asi", "World Crown Qualifying - Asia", "national", "World Crown qualifying"],
		["wq_oce", "World Crown Qualifying - Oceania", "national", "World Crown qualifying"],
		["wq_nam", "World Crown Qualifying - North America", "national", "World Crown qualifying"],
		["wq_sam", "World Crown Qualifying - South America", "national", "World Crown qualifying"],
	]


# ------------------------------------------------------------------ helpers
static func _cont(tid: String) -> String:
	return str(Game.team(tid)["cont"])


static func _country(tid: String) -> String:
	return str(Game.team(tid)["country"])


static func _by_rating(ids: Array) -> Array:
	var a = ids.duplicate()
	a.sort_custom(func(x, y): return Game.team_rating(x) > Game.team_rating(y))
	return a


static func _clubs_where(f: Callable) -> Array:
	var out = []
	for c in Game.db["clubs"]:
		if f.call(c):
			out.append(c["id"])
	return out


static func _nations_where(f: Callable) -> Array:
	var out = []
	for n in Game.db["nations"]:
		if f.call(n):
			out.append("N:" + n["code"])
	return out


static func _top_per_cont(pool: Array, quotas: Dictionary) -> Array:
	var out = []
	for cont in quotas.keys():
		var c = []
		for t in pool:
			if _cont(t) == cont:
				c.append(t)
		out += _by_rating(c).slice(0, int(quotas[cont]))
	return out


# ------------------------------------------------------------------ build
static func build(comp_id: String, mode: String, user_team: String, forced_teams: Array = []) -> Dictionary:
	var full = mode == "full"
	var L = 2 if full else 1
	var teams: Array = []
	var specs: Array = []
	var name: String = Game.comps[comp_id]["name"] if Game.comps.has(comp_id) else comp_id
	var scope = "club"
	var qual_rule = ""
	match comp_id:
		"slL", "elL", "eaL", "rhL":
			var tier: int = {"slL": 1, "elL": 2, "eaL": 3, "rhL": 5}[comp_id]
			teams = Game.clubs_in_tier(tier)
			specs = [{"type": "league", "legs": L, "name": "League"}]
		"buL":
			teams = Game.clubs_in_tier(4)
			specs = [{"type": "league", "legs": L, "name": "League", "regions": true}]
		"slC", "elC", "eaC", "buC", "rhC":
			var tier2: int = {"slC": 1, "elC": 2, "eaC": 3, "buC": 4, "rhC": 5}[comp_id]
			teams = Game.clubs_in_tier(tier2)
			specs = [{"type": "ko", "legs": 1, "final_legs": 1, "final_venue": SPHERE}]
		"asc":
			teams = Game.all_club_ids()
			specs = [{"type": "ko", "legs": 1, "final_legs": 1, "sep": "cont32", "neutral_sf": true, "final_venue": SPHERE}]
		"spc":
			teams = Game.all_club_ids()
			specs = [{"type": "ko", "legs": 1, "final_legs": 1, "draw": "open", "final_venue": SPHERE}]
		"kgc":
			teams = _top_per_cont(Game.all_club_ids(), {"AFR": 8, "EUR": 8, "ASI": 8, "SAM": 4, "NAM": 4, "OCE": 2})
			specs = [{"type": "swiss", "games": 8 if full else 6, "name": "League phase"},
				{"type": "ko", "take": "kc_playoff", "legs": L, "final_legs": L, "name": "Knockout play-offs", "single_round": true},
				{"type": "ko", "take": "kc_r16", "legs": L, "final_legs": 1, "sep": "cont", "final_venue": SPHERE}]
		"afcc":
			teams = _clubs_where(func(c): return c["cont"] == "AFR" and int(c["tier"]) <= 4)
			specs = [{"type": "groups", "n": 6, "legs": L, "top": 2, "thirds": 4, "sep": "country"},
				{"type": "ko", "take": "groups", "legs": L, "final_legs": L}]
		"eucc", "ascc":
			var ct = "EUR" if comp_id == "eucc" else "ASI"
			teams = _clubs_where(func(c): return c["cont"] == ct and int(c["tier"]) <= 4)
			specs = [{"type": "groups", "n": 4, "legs": L, "top": 2, "thirds": 0, "sep": "country"},
				{"type": "ko", "take": "groups", "legs": L, "final_legs": L}]
		"sacc":
			teams = _clubs_where(func(c): return c["cont"] == "SAM" and int(c["tier"]) <= 4)
			specs = [{"type": "league", "legs": L, "name": "League"},
				{"type": "ko", "take": "league_top4", "legs": L, "final_legs": L, "sep": "country"}]
		"nacc":
			teams = _clubs_where(func(c): return c["cont"] == "NAM" and int(c["tier"]) <= 4)
			specs = [{"type": "groups", "n": 2, "legs": L, "top": 2, "thirds": 0, "sep": "country"},
				{"type": "ko", "take": "groups", "legs": L, "final_legs": L, "sep": "country"}]
		"occc":
			teams = _clubs_where(func(c): return c["cont"] == "OCE" and int(c["tier"]) <= 4)
			specs = [{"type": "ko", "legs": L, "final_legs": L, "sep": "country"}]
		"wnc":
			var champs = _top_per_cont(Game.all_club_ids(), {"AFR": 1, "EUR": 1, "ASI": 1, "SAM": 1, "NAM": 1, "OCE": 1})
			var rest = _by_rating(Game.all_club_ids()).filter(func(x): return not champs.has(x))
			teams = champs + [rest[0]]
			var hosts = rest.slice(1)
			teams.append(hosts[randi() % hosts.size()])
			specs = [{"type": "ko", "legs": 1, "final_legs": 1, "final_venue": SPHERE}]
		"wcr":
			scope = "national"
			var nat = Game.all_nation_ids()
			teams = _top_per_cont(nat, {"AFR": 6, "EUR": 6, "ASI": 5, "OCE": 1})
			var am = _top_per_cont(nat, {"NAM": 2, "SAM": 2})
			teams += am
			var am_rest = _by_rating(nat.filter(func(x): return _cont(x) in ["NAM", "SAM"] and not am.has(x)))
			teams.append(am_rest[0])
			var host_pool = nat.filter(func(x): return not teams.has(x))
			teams.append(host_pool[randi() % host_pool.size()])
			specs = [{"type": "groups", "n": 6, "legs": 1, "top": 2, "thirds": 4, "sep": "cont"},
				{"type": "ko", "take": "groups", "legs": 1, "final_legs": 1, "final_venue": SPHERE}]
		"smt":
			scope = "national"
			var nat2 = Game.all_nation_ids()
			teams = _top_per_cont(nat2, {"AFR": 1, "EUR": 1})
			teams += _by_rating(nat2.filter(func(x): return _cont(x) in ["ASI", "OCE"])).slice(0, 1)
			teams += _by_rating(nat2.filter(func(x): return _cont(x) in ["NAM", "SAM"])).slice(0, 1)
			var rest2 = _by_rating(nat2.filter(func(x): return not teams.has(x)))
			teams.append(rest2[0])
			teams.append(rest2[1 + randi() % (rest2.size() - 1)])
			specs = [{"type": "groups", "n": 2, "legs": 1, "top": 2, "thirds": 0, "sep": ""},
				{"type": "ko", "take": "groups", "legs": 1, "final_legs": 1, "final_venue": SPHERE}]
		"ubc", "chc", "msn", "cnd":
			scope = "national"
			var conts: Array = {"ubc": ["AFR"], "chc": ["EUR"], "msn": ["ASI", "OCE"], "cnd": ["NAM", "SAM"]}[comp_id]
			teams = _nations_where(func(n): return conts.has(n["cont"]))
			if comp_id == "cnd":
				specs = [{"type": "groups", "n": 3, "legs": 1, "top": 2, "thirds": 2, "sep": ""}]
			elif comp_id == "chc":
				specs = [{"type": "groups", "n": 2, "legs": 1, "top": 4, "thirds": 0, "sep": ""}]
			else:
				specs = [{"type": "groups", "n": 2, "legs": 1, "top": 4, "thirds": 0, "sep": ""}]
			specs.append({"type": "ko", "take": "groups", "legs": 1, "final_legs": 1})
		"wq_afr":
			scope = "national"
			teams = _nations_where(func(n): return n["cont"] == "AFR")
			specs = [{"type": "groups", "n": 3, "legs": L, "top": 0, "thirds": 0, "sep": "", "final": true}]
			qual_rule = "winners+2"
		"wq_eur", "wq_asi":
			scope = "national"
			var c2 = "EUR" if comp_id == "wq_eur" else "ASI"
			var pool = _by_rating(_nations_where(func(n): return n["cont"] == c2))
			var exempt: String = pool[0]
			teams = pool.filter(func(x): return x != exempt)
			specs = [{"type": "groups", "n": 3, "legs": L, "top": 0, "thirds": 0, "sep": "", "final": comp_id == "wq_eur"}]
			if comp_id == "wq_asi":
				specs.append({"type": "league", "take": "runners_up", "legs": 1, "name": "Runners-up play-off"})
			qual_rule = "winners+2" if comp_id == "wq_eur" else "winners+playoff"
		"wq_oce":
			scope = "national"
			teams = ["N:AUS", "N:NZL"]
			specs = [{"type": "ko", "legs": 2 if full else 1, "final_legs": 2 if full else 1}]
			qual_rule = "winner"
		"wq_nam", "wq_sam":
			scope = "national"
			var c3 = "NAM" if comp_id == "wq_nam" else "SAM"
			teams = _nations_where(func(n): return n["cont"] == c3)
			specs = [{"type": "league", "legs": L, "name": "League"}]
			qual_rule = "top2"
	if not forced_teams.is_empty():
		teams = forced_teams.duplicate()
	var T = {
		"id": comp_id, "name": name, "scope": scope, "mode": mode, "user_team": user_team,
		"teams": teams, "specs": specs, "stages": [], "stage_idx": 0, "finished": false,
		"champion": "", "runner_up": "", "semis": [], "stats": {}, "team_games": {}, "qualified": [],
		"qual_rule": qual_rule, "awards": {}, "elim": {}, "fid": 0, "news": [],
	}
	_start_stage(T, 0, teams)
	return T


# ------------------------------------------------------------------ stages
static func _start_stage(T: Dictionary, idx: int, teams: Array) -> void:
	var spec: Dictionary = T["specs"][idx]
	var st = {"type": spec["type"], "name": spec.get("name", ""), "spec": spec, "teams": teams,
		"groups": [], "fixtures": [], "done": false, "ties": {}, "round_names": {}, "ko_round": 0}
	T["stages"].append(st)
	T["stage_idx"] = idx
	match spec["type"]:
		"league":
			if spec.get("regions", false):
				var w = teams.filter(func(t): return Game.clubs[t].get("region", "") == "West")
				var e = teams.filter(func(t): return Game.clubs[t].get("region", "") != "West")
				st["groups"] = [w, e]
				st["group_names"] = ["West", "East"]
			else:
				st["groups"] = [teams]
				st["group_names"] = [spec.get("name", "League")]
			for gi in st["groups"].size():
				_round_robin(T, st, st["groups"][gi], int(spec["legs"]), gi)
			if st["name"] == "":
				st["name"] = "League"
		"groups":
			st["groups"] = _draw_groups(teams, int(spec["n"]), str(spec.get("sep", "")))
			var gn = []
			for i in st["groups"].size():
				gn.append("Group " + "ABCDEFGHIJKL"[i])
			st["group_names"] = gn
			for gi in st["groups"].size():
				_round_robin(T, st, st["groups"][gi], int(spec["legs"]), gi)
			st["name"] = "Group stage"
		"swiss":
			st["groups"] = [teams]
			st["group_names"] = ["League phase"]
			_swiss(T, st, teams, int(spec["games"]))
		"ko":
			if st["name"] == "":
				st["name"] = "Knockout"
			_ko_first_round(T, st, teams)


static func _new_fix(T: Dictionary, st: Dictionary, rnd: int, h: String, a: String, extra := {}) -> Dictionary:
	T["fid"] = int(T["fid"]) + 1
	var f = {"id": "f%d" % int(T["fid"]), "round": rnd, "home": h, "away": a, "hg": -1, "ag": -1,
		"played": false, "group": -1, "tie": "", "leg": 0, "pens": [], "et": false, "venue": ""}
	f.merge(extra, true)
	st["fixtures"].append(f)
	return f


static func _round_robin(T: Dictionary, st: Dictionary, teams: Array, legs: int, gi: int) -> void:
	var ts = teams.duplicate()
	ts.shuffle()
	if ts.size() % 2 == 1:
		ts.append("BYE")
	var n = ts.size()
	var rounds = []
	for r in range(n - 1):
		var pairs = []
		for i in range(n / 2):
			var a: String = ts[i]
			var b: String = ts[n - 1 - i]
			if a != "BYE" and b != "BYE":
				pairs.append([a, b] if (r + i) % 2 == 0 else [b, a])
		rounds.append(pairs)
		ts.insert(1, ts.pop_back())
	var base = _max_round(st) + 1
	for leg in range(legs):
		for r in range(rounds.size()):
			for p in rounds[r]:
				var h: String = p[0] if leg == 0 else p[1]
				var a: String = p[1] if leg == 0 else p[0]
				_new_fix(T, st, base + leg * rounds.size() + r, h, a, {"group": gi})


static func _max_round(st: Dictionary) -> int:
	var m = -1
	for f in st["fixtures"]:
		m = max(m, int(f["round"]))
	return m


static func _draw_groups(teams: Array, n: int, sep: String) -> Array:
	var sorted = _by_rating(teams)
	for attempt in range(200):
		var groups = []
		for i in n:
			groups.append([])
		var ok = true
		var pots = []
		for i in range(0, sorted.size(), n):
			var pot: Array = sorted.slice(i, i + n)
			pot.shuffle()
			pots.append(pot)
		for pot in pots:
			var order = range(n)
			order.shuffle()
			for t in pot:
				var placed = false
				for gi in order:
					if groups[gi].size() >= ceili(float(teams.size()) / n):
						continue
					if _conflict(groups[gi], t, sep, attempt):
						continue
					groups[gi].append(t)
					placed = true
					break
				if not placed:
					ok = false
					break
			if not ok:
				break
		if ok:
			return groups
	# fallback: no separation
	var g2 = []
	for i in n:
		g2.append([])
	for i in sorted.size():
		g2[i % n].append(sorted[i])
	return g2


static func _conflict(group: Array, t: String, sep: String, attempt: int) -> bool:
	if sep == "":
		return false
	for o in group:
		if sep == "country" and _country(o) == _country(t):
			return true
		if sep == "cont" and _cont(o) == _cont(t):
			# continents with more teams than groups must share; allow 2 per group after a few attempts
			if attempt > 40 and group.filter(func(x): return _cont(x) == _cont(t)).size() < 2 and _cont(t) in ["AFR", "EUR"]:
				continue
			return true
	return false


static func _swiss(T: Dictionary, st: Dictionary, teams: Array, games: int) -> void:
	# each round is a perfect matching that avoids repeats and same-continent opponents
	for attempt in range(300):
		var played = {}
		var rounds = []
		var ok = true
		for r in range(games):
			var m = _matching(teams, played)
			if m.is_empty():
				ok = false
				break
			rounds.append(m)
			for p in m:
				played[p[0] + "|" + p[1]] = true
				played[p[1] + "|" + p[0]] = true
		if ok:
			var home_count = {}
			for t in teams:
				home_count[t] = 0
			for r in range(rounds.size()):
				for p in rounds[r]:
					var h: String = p[0]
					var a: String = p[1]
					if int(home_count[h]) > int(home_count[a]):
						var tmp = h
						h = a
						a = tmp
					home_count[h] = int(home_count[h]) + 1
					_new_fix(T, st, r, h, a, {"group": 0})
			return
	push_error("swiss draw failed")


static func _matching(teams: Array, played: Dictionary) -> Array:
	for attempt in range(60):
		var pool = teams.duplicate()
		pool.shuffle()
		var pairs = []
		var ok = true
		while pool.size() > 1:
			var a: String = pool.pop_back()
			var found = -1
			for i in range(pool.size() - 1, -1, -1):
				var b: String = pool[i]
				if _cont(a) != _cont(b) and not played.has(a + "|" + b):
					found = i
					break
			if found < 0:
				ok = false
				break
			pairs.append([a, pool[found]])
			pool.remove_at(found)
		if ok:
			return pairs
	return []


# ------------------------------------------------------------------ knockout
static func _round_name(n: int) -> String:
	match n:
		2: return "Final"
		4: return "Semi-finals"
		8: return "Quarter-finals"
		16: return "Round of 16"
		32: return "Round of 32"
		64: return "Round of 64"
	return "Round of %d" % n


static func _ko_first_round(T: Dictionary, st: Dictionary, teams: Array) -> void:
	var spec: Dictionary = st["spec"]
	var take: String = spec.get("take", "")
	var pairs = []
	if take == "kc_playoff":
		var r: Array = teams  # already ordered 9th..24th
		for i in range(8):
			pairs.append([r[15 - i], r[i]])  # higher seed hosts the second leg
		st["round_names"]["0"] = "Knockout play-offs"
	elif take == "kc_r16":
		var top8: Array = teams.slice(0, 8)
		var win: Array = teams.slice(8)
		pairs = _pair_avoid(win, top8, "cont")
	else:
		var n = teams.size()
		var p2 = 1
		while p2 * 2 <= n:
			p2 *= 2
		var seeded = _by_rating(teams) if spec.get("draw", "") != "open" else teams.duplicate()
		if spec.get("draw", "") == "open":
			seeded.shuffle()
		if take == "groups" or take == "league_top4":
			seeded = teams.duplicate()  # ordered winners first, runners-up after
		if p2 < n:
			# preliminary round for the lowest seeds
			var extra = n - p2
			var byes: Array = seeded.slice(0, n - extra * 2)
			var prelim: Array = seeded.slice(n - extra * 2)
			prelim.shuffle()
			st["byes"] = byes
			for i in range(0, prelim.size(), 2):
				pairs.append([prelim[i], prelim[i + 1]])
			st["round_names"]["0"] = "Preliminary round"
		else:
			var half = seeded.size() / 2
			var top: Array = seeded.slice(0, half)
			var bot: Array = seeded.slice(half)
			if take == "groups" or take == "league_top4":
				bot.reverse()
			var sep: String = spec.get("sep", "")
			if sep == "cont32":
				sep = "cont" if n > 32 else ""
			pairs = _pair_avoid(bot, top, sep)
			st["round_names"]["0"] = _round_name(n)
	_make_ties(T, st, pairs, 0)


static func _pair_avoid(a_list: Array, b_list: Array, sep: String) -> Array:
	for attempt in range(200):
		var a = a_list.duplicate()
		a.shuffle()
		var ok = true
		var out = []
		for i in range(b_list.size()):
			if sep != "" and attempt < 150:
				var x: String = a[i]
				var y: String = b_list[i]
				if (sep == "cont" and _cont(x) == _cont(y)) or (sep == "country" and _country(x) == _country(y)):
					ok = false
					break
			out.append([a[i], b_list[i]])
		if ok:
			return out
	var o2 = []
	for i in range(b_list.size()):
		o2.append([a_list[i], b_list[i]])
	return o2


static func _make_ties(T: Dictionary, st: Dictionary, pairs: Array, ko_round: int) -> void:
	var spec: Dictionary = st["spec"]
	var remaining = pairs.size() * 2 + (st.get("byes", []) as Array).size() if ko_round == 0 else pairs.size() * 2
	var is_final: bool = pairs.size() == 1 and not spec.get("single_round", false) and remaining == 2
	var legs: int = int(spec["final_legs"]) if is_final else int(spec["legs"])
	var rnd = _max_round(st) + 1
	if not st["round_names"].has(str(ko_round)):
		st["round_names"][str(ko_round)] = _round_name(remaining)
	for i in range(pairs.size()):
		var tid = "t%d_%d" % [ko_round, i]
		var a: String = pairs[i][0]
		var b: String = pairs[i][1]
		st["ties"][tid] = {"a": a, "b": b, "legs": legs, "winner": "", "round": ko_round}
		var venue = ""
		if is_final and legs == 1:
			venue = spec.get("final_venue", "")
		elif remaining == 4 and spec.get("neutral_sf", false):
			venue = "Neutral ground"
		_new_fix(T, st, rnd, a, b, {"tie": tid, "leg": 1, "venue": venue, "ko_round": ko_round})
		if legs == 2:
			_new_fix(T, st, rnd + 1, b, a, {"tie": tid, "leg": 2, "ko_round": ko_round})
	st["ko_round"] = ko_round


static func _tie_fixtures(st: Dictionary, tid: String) -> Array:
	return st["fixtures"].filter(func(f): return f["tie"] == tid)


## For a two-legged tie's second leg: first-leg score from the point of view of the 2nd-leg home team.
static func first_leg_for(T: Dictionary, f: Dictionary) -> Array:
	if int(f.get("leg", 0)) != 2:
		return []
	var st: Dictionary = _stage_of(T, f)
	for g in _tie_fixtures(st, f["tie"]):
		if int(g["leg"]) == 1:
			return [int(g["ag"]), int(g["hg"])]
	return []


static func _resolve_ko_round(T: Dictionary, st: Dictionary) -> void:
	var kr: int = int(st["ko_round"])
	var winners = []
	var losers = []
	for tid in st["ties"].keys():
		var tie: Dictionary = st["ties"][tid]
		if int(tie["round"]) != kr:
			continue
		var fx = _tie_fixtures(st, tid)
		var ga = 0
		var gb = 0
		var pens = []
		for f in fx:
			if f["home"] == tie["a"]:
				ga += int(f["hg"]); gb += int(f["ag"])
			else:
				ga += int(f["ag"]); gb += int(f["hg"])
			if not (f["pens"] as Array).is_empty():
				pens = [f["pens"][0], f["pens"][1]] if f["home"] == tie["a"] else [f["pens"][1], f["pens"][0]]
		var w: String = tie["a"]
		if gb > ga or (ga == gb and not pens.is_empty() and int(pens[1]) > int(pens[0])):
			w = tie["b"]
		tie["winner"] = w
		winners.append(w)
		losers.append(tie["b"] if w == tie["a"] else tie["a"])
	for l in losers:
		T["elim"][l] = st["round_names"].get(str(kr), "Knockout")
	var spec: Dictionary = st["spec"]
	if spec.get("single_round", false):
		st["done"] = true
		st["winners"] = winners
		return
	if kr == 0 and st.has("byes"):
		winners = (st["byes"] as Array) + winners
		st.erase("byes")
	if winners.size() == 1:
		st["done"] = true
		T["champion"] = winners[0]
		T["runner_up"] = losers[0]
		return
	if winners.size() == 2:
		T["semis"] = losers.duplicate()
	var ordered = _by_rating(winners) if spec.get("draw", "") != "open" else winners.duplicate()
	if spec.get("draw", "") == "open":
		ordered.shuffle()
	var pairs = []
	var sep: String = spec.get("sep", "")
	if sep == "cont32":
		sep = "cont" if winners.size() > 32 else ""
	if winners.size() > 2:
		var half = ordered.size() / 2
		pairs = _pair_avoid(ordered.slice(half), ordered.slice(0, half), sep if sep != "country" or winners.size() == 4 else "")
	else:
		pairs = [[winners[0], winners[1]]]
	_make_ties(T, st, pairs, kr + 1)


# ------------------------------------------------------------------ standings
static func standings(st: Dictionary, gi: int) -> Array:
	var rows = {}
	var teams: Array = st["groups"][gi] if gi >= 0 and gi < (st["groups"] as Array).size() else st["teams"]
	for t in teams:
		rows[t] = {"team": t, "p": 0, "w": 0, "d": 0, "l": 0, "gf": 0, "ga": 0, "pts": 0}
	for f in st["fixtures"]:
		if not f["played"] or int(f["group"]) != gi:
			continue
		var h: String = f["home"]
		var a: String = f["away"]
		if not rows.has(h) or not rows.has(a):
			continue
		var hg = int(f["hg"])
		var ag = int(f["ag"])
		for side in [[h, hg, ag], [a, ag, hg]]:
			var r: Dictionary = rows[side[0]]
			r["p"] += 1; r["gf"] += side[1]; r["ga"] += side[2]
			if side[1] > side[2]:
				r["w"] += 1; r["pts"] += 3
			elif side[1] == side[2]:
				r["d"] += 1; r["pts"] += 1
			else:
				r["l"] += 1
	var out = rows.values()
	out.sort_custom(func(x, y):
		if x["pts"] != y["pts"]: return x["pts"] > y["pts"]
		var gdx: int = x["gf"] - x["ga"]
		var gdy: int = y["gf"] - y["ga"]
		if gdx != gdy: return gdx > gdy
		if x["gf"] != y["gf"]: return x["gf"] > y["gf"]
		return Game.team_rating(x["team"]) > Game.team_rating(y["team"]))
	return out


static func _row_cmp(x: Dictionary, y: Dictionary) -> bool:
	if x["pts"] != y["pts"]:
		return x["pts"] > y["pts"]
	var gdx: int = x["gf"] - x["ga"]
	var gdy: int = y["gf"] - y["ga"]
	if gdx != gdy:
		return gdx > gdy
	return x["gf"] > y["gf"]


static func _finish_table_stage(T: Dictionary, st: Dictionary) -> void:
	st["done"] = true
	var idx: int = int(T["stage_idx"])
	var specs: Array = T["specs"]
	var spec: Dictionary = st["spec"]
	var tables = []
	for gi in (st["groups"] as Array).size():
		tables.append(standings(st, gi))
	st["final_tables"] = tables
	if idx + 1 >= specs.size():
		# competition ends with a table
		if st["type"] == "league" and T["qual_rule"] == "":
			T["champion"] = tables[0][0]["team"]
			T["runner_up"] = tables[0][1]["team"] if tables[0].size() > 1 else ""
			if (st["groups"] as Array).size() == 2:
				T["runner_up"] = tables[1][0]["team"]
				T["news"].append("%s and %s win their groups and are promoted." % [
					Game.team(tables[0][0]["team"])["name"], Game.team(tables[1][0]["team"])["name"]])
		_apply_qualification(T, st, tables)
		T["finished"] = true
		return
	var nxt: Dictionary = specs[idx + 1]
	var take: String = nxt.get("take", "")
	var adv = []
	match take:
		"groups":
			var top: int = int(spec["top"])
			var winners = []
			var seconds = []
			for t in tables:
				for k in range(top):
					if k == 0:
						winners.append(t[k]["team"])
					else:
						seconds.append(t[k]["team"])
			var thirds = []
			if int(spec.get("thirds", 0)) > 0:
				var th = []
				for t in tables:
					if t.size() > top:
						th.append(t[top])
				th.sort_custom(_row_cmp)
				for r in th.slice(0, int(spec["thirds"])):
					thirds.append(r["team"])
			adv = winners + seconds + thirds
			for t in tables:
				for r in t:
					if not adv.has(r["team"]):
						T["elim"][r["team"]] = "Group stage"
		"league_top4":
			var tbl: Array = tables[0]
			for r in tbl:
				var clash = adv.filter(func(x): return _country(x) == _country(r["team"])).size() > 0
				if not clash and adv.size() < 4:
					adv.append(r["team"])
			for r in tbl:
				if not adv.has(r["team"]):
					T["elim"][r["team"]] = "League stage"
		"kc_playoff":
			var tb: Array = tables[0]
			st["kc_top8"] = []
			for i in range(8):
				st["kc_top8"].append(tb[i]["team"])
			for i in range(8, 24):
				adv.append(tb[i]["team"])
			for i in range(24, tb.size()):
				T["elim"][tb[i]["team"]] = "League phase"
		"runners_up":
			for t in tables:
				T["qualified"].append(t[0]["team"])
				if t.size() > 1:
					adv.append(t[1]["team"])
	_start_stage(T, idx + 1, adv)


static func _apply_qualification(T: Dictionary, st: Dictionary, tables: Array) -> void:
	match T["qual_rule"]:
		"winners+2":
			var seconds = []
			for t in tables:
				T["qualified"].append(t[0]["team"])
				seconds.append(t[1])
			seconds.sort_custom(_row_cmp)
			for r in seconds.slice(0, 2):
				T["qualified"].append(r["team"])
		"winners+playoff":
			T["qualified"].append(tables[0][0]["team"])
		"top2":
			T["qualified"].append(tables[0][0]["team"])
			T["qualified"].append(tables[0][1]["team"])


# ------------------------------------------------------------------ progress
static func current_stage(T: Dictionary) -> Dictionary:
	return T["stages"][int(T["stage_idx"])]


static func _stage_of(T: Dictionary, f: Dictionary) -> Dictionary:
	for st in T["stages"]:
		for g in st["fixtures"]:
			if g["id"] == f["id"]:
				return st
	return current_stage(T)


static func current_round(T: Dictionary) -> int:
	var st = current_stage(T)
	var r = 1 << 30
	for f in st["fixtures"]:
		if not f["played"]:
			r = min(r, int(f["round"]))
	return r if r != (1 << 30) else -1


static func round_fixtures(T: Dictionary) -> Array:
	var r = current_round(T)
	return current_stage(T)["fixtures"].filter(func(f): return int(f["round"]) == r and not f["played"])


static func next_user_fixture(T: Dictionary) -> Dictionary:
	if T["finished"]:
		return {}
	for f in round_fixtures(T):
		if f["home"] == T["user_team"] or f["away"] == T["user_team"]:
			return f
	return {}


static func user_alive(T: Dictionary) -> bool:
	return not T["elim"].has(T["user_team"]) and (T["teams"] as Array).has(T["user_team"])


static func round_title(T: Dictionary) -> String:
	var st = current_stage(T)
	var r = current_round(T)
	if st["type"] == "ko":
		for f in st["fixtures"]:
			if int(f["round"]) == r:
				var nm: String = st["round_names"].get(str(int(f.get("ko_round", 0))), "Knockout")
				return nm + ("" if int(f["leg"]) == 0 or _tie_legs(st, f) == 1 else " - leg %d" % int(f["leg"]))
	var rounds = {}
	for f in st["fixtures"]:
		rounds[int(f["round"])] = true
	var keys = rounds.keys()
	keys.sort()
	return "%s - Matchday %d of %d" % [st["name"], keys.find(r) + 1, keys.size()]


static func _tie_legs(st: Dictionary, f: Dictionary) -> int:
	return int(st["ties"][f["tie"]]["legs"]) if st["ties"].has(f["tie"]) else 1


static func is_knockout_decider(T: Dictionary, f: Dictionary) -> bool:
	var st = _stage_of(T, f)
	if st["type"] != "ko":
		return false
	return _tie_legs(st, f) == 1 or int(f["leg"]) == 2


## Simulates every unplayed fixture of the current round except `skip_id`.
static func sim_round(T: Dictionary, skip_id := "") -> void:
	for f in round_fixtures(T):
		if f["id"] == skip_id:
			continue
		var r = Sim.play(f["home"], f["away"], f.get("venue", "") != "", is_knockout_decider(T, f), first_leg_for(T, f))
		record_result(T, f["id"], r, false)
	_advance(T)


static func sim_to_end(T: Dictionary) -> void:
	var guard = 0
	while not T["finished"] and guard < 2000:
		sim_round(T)
		guard += 1


static func find_fixture(T: Dictionary, fid: String) -> Dictionary:
	for st in T["stages"]:
		for f in st["fixtures"]:
			if f["id"] == fid:
				return f
	return {}


## result = {hg, ag, pens:[h,a] or [], et:bool, events:[{type:"goal",pid,assist,side}], lineups:[[pids],[pids]]}
static func record_result(T: Dictionary, fid: String, r: Dictionary, advance := true) -> void:
	var f = find_fixture(T, fid)
	if f.is_empty() or f["played"]:
		return
	f["hg"] = int(r["hg"])
	f["ag"] = int(r["ag"])
	f["pens"] = r.get("pens", [])
	f["et"] = r.get("et", false)
	f["played"] = true
	_stats(T, f, r)
	if advance:
		_advance(T)


static func _stats(T: Dictionary, f: Dictionary, r: Dictionary) -> void:
	var S: Dictionary = T["stats"]
	var lineups: Array = r.get("lineups", [[], []])
	var goals = [int(f["hg"]), int(f["ag"])]
	var tg: Dictionary = T["team_games"]
	tg[f["home"]] = int(tg.get(f["home"], 0)) + 1
	tg[f["away"]] = int(tg.get(f["away"], 0)) + 1
	var contrib = {}
	for ev in r.get("events", []):
		if ev["type"] != "goal":
			continue
		var pid: String = ev["pid"]
		if pid != "":
			_st(S, pid, f["home"] if int(ev["side"]) == 0 else f["away"])["g"] += 1
			contrib[pid] = float(contrib.get(pid, 0.0)) + 1.0
		var ast: String = ev.get("assist", "")
		if ast != "":
			_st(S, ast, f["home"] if int(ev["side"]) == 0 else f["away"])["a"] += 1
			contrib[ast] = float(contrib.get(ast, 0.0)) + 0.6
	for side in range(2):
		var tid: String = f["home"] if side == 0 else f["away"]
		var won: bool = goals[side] > goals[1 - side]
		var drew: bool = goals[side] == goals[1 - side]
		var clean: bool = goals[1 - side] == 0
		for pid in lineups[side]:
			var s = _st(S, pid, tid)
			s["apps"] += 1
			var pos: String = Game.player(pid).get("pos", "CM")
			var rt = 6.2 + (0.6 if won else (0.2 if drew else -0.3)) + float(contrib.get(pid, 0.0)) + randf_range(-0.4, 0.5)
			if clean and pos in ["GK", "CB", "LB", "RB", "CDM"]:
				rt += 0.6
				if pos == "GK":
					s["cs"] += 1
			s["rt"] += clampf(rt, 4.0, 10.0)


static func _st(S: Dictionary, pid: String, tid: String) -> Dictionary:
	if not S.has(pid):
		S[pid] = {"g": 0, "a": 0, "cs": 0, "apps": 0, "rt": 0.0, "team": tid}
	return S[pid]


static func _advance(T: Dictionary) -> void:
	var guard = 0
	while not T["finished"] and guard < 10:
		guard += 1
		var st = current_stage(T)
		var pending: Array = st["fixtures"].filter(func(f): return not f["played"])
		if not pending.is_empty():
			return
		match st["type"]:
			"league", "groups", "swiss":
				_finish_table_stage(T, st)
			"ko":
				var before: int = int(st["ko_round"])
				_resolve_ko_round(T, st)
				if st["done"]:
					var idx: int = int(T["stage_idx"])
					if idx + 1 < (T["specs"] as Array).size():
						var nxt: Dictionary = T["specs"][idx + 1]
						var teams: Array = st.get("winners", [])
						if nxt.get("take", "") == "kc_r16":
							var prev: Dictionary = T["stages"][idx - 1]
							teams = (prev["kc_top8"] as Array) + teams
						_start_stage(T, idx + 1, teams)
					else:
						if T["qual_rule"] == "winner":
							T["qualified"].append(T["champion"])
						T["finished"] = true
				elif int(st["ko_round"]) == before:
					return
	if T["finished"] and (T["awards"] as Dictionary).is_empty():
		T["awards"] = compute_awards(T)


# ------------------------------------------------------------------ awards
static func compute_awards(T: Dictionary) -> Dictionary:
	var S: Dictionary = T["stats"]
	var tg: Dictionary = T["team_games"]
	var best = []
	for pid in S.keys():
		var s: Dictionary = S[pid]
		var games: int = int(tg.get(s["team"], 1))
		if int(s["apps"]) < max(1, games / 2):
			continue
		var avg: float = float(s["rt"]) / max(1, int(s["apps"]))
		var pos: String = Game.player(pid).get("pos", "CM")
		var bonus = 0.0
		if s["team"] == T["champion"]:
			bonus = 3.0
		elif s["team"] == T["runner_up"]:
			bonus = 2.0
		var cs_w = 1.0 if pos in ["GK", "CB", "LB", "RB"] else 0.2
		var score = avg * 4.0 + int(s["g"]) * 1.0 + int(s["a"]) * 0.75 + int(s["cs"]) * cs_w + bonus
		best.append({"pid": pid, "score": score, "avg": avg, "pos": pos})
	best.sort_custom(func(a, b): return a["score"] > b["score"])
	var by = func(key: String) -> Array:
		var arr = S.keys()
		arr.sort_custom(func(a, b):
			if S[a][key] != S[b][key]: return S[a][key] > S[b][key]
			return S[a]["apps"] < S[b]["apps"])
		return arr
	var aw = {}
	if not best.is_empty():
		aw["player"] = best[0]["pid"]
	var gs: Array = by.call("g")
	if not gs.is_empty() and int(S[gs[0]]["g"]) > 0:
		aw["scorer"] = gs[0]
	var asts: Array = by.call("a")
	if not asts.is_empty() and int(S[asts[0]]["a"]) > 0:
		aw["assist"] = asts[0]
	var gks = S.keys().filter(func(p): return Game.player(p).get("pos", "") == "GK")
	gks.sort_custom(func(a, b): return S[a]["cs"] > S[b]["cs"])
	if not gks.is_empty():
		aw["glove"] = gks[0]
	var xi = []
	var need = {"GK": 1, "DEF": 4, "MID": 3, "FWD": 3}
	var line = {"GK": "GK", "CB": "DEF", "LB": "DEF", "RB": "DEF", "CDM": "MID", "CM": "MID", "CAM": "MID",
		"LM": "MID", "RM": "MID", "LW": "FWD", "RW": "FWD", "ST": "FWD"}
	for b in best:
		var ln: String = line.get(b["pos"], "MID")
		if int(need[ln]) > 0:
			need[ln] = int(need[ln]) - 1
			xi.append(b["pid"])
	aw["team"] = xi
	if T["champion"] != "":
		aw["manager"] = Game.team(T["champion"])["manager"]
	return aw


static func top_scorers(T: Dictionary, n := 10) -> Array:
	var S: Dictionary = T["stats"]
	var arr = S.keys().filter(func(p): return int(S[p]["g"]) > 0)
	arr.sort_custom(func(a, b):
		if S[a]["g"] != S[b]["g"]: return S[a]["g"] > S[b]["g"]
		return S[a]["a"] > S[b]["a"])
	return arr.slice(0, n)


## The teams that take part (some competitions draw a random host, so pass this list back to build()).
static func participants(comp_id: String) -> Array:
	return build(comp_id, "half", "")["teams"]
