extends Node
## Global game state: world database, settings, team helpers and scene flow.

const SETTINGS_PATH := "user://settings.cfg"
const TOURNAMENT_PATH := "user://tournament.json"
const EDITION := "LITE"           # LITE | FULL
const TEST_BUILD := true          # free test build: no ads, everything unlocked inside Lite

const DIFFICULTIES := ["Sunday League", "Academy", "Pro", "Elite", "King"]
const QUALITY := ["Low", "Medium", "High"]

const FORMATIONS := {
	# role, x (0 own goal -> 1 opposition goal), y (-1 left .. 1 right, from the team's view)
	"4-4-2": [["GK", .02, 0], ["RB", .22, .72], ["CB", .18, .25], ["CB", .18, -.25], ["LB", .22, -.72],
		["RM", .46, .75], ["CM", .42, .22], ["CM", .42, -.22], ["LM", .46, -.75], ["ST", .68, .2], ["ST", .68, -.2]],
	"4-4-2 (diamond)": [["GK", .02, 0], ["RB", .22, .72], ["CB", .18, .25], ["CB", .18, -.25], ["LB", .22, -.72],
		["CDM", .34, 0], ["RM", .45, .45], ["LM", .45, -.45], ["CAM", .56, 0], ["ST", .7, .18], ["ST", .7, -.18]],
	"4-3-3": [["GK", .02, 0], ["RB", .22, .72], ["CB", .18, .25], ["CB", .18, -.25], ["LB", .22, -.72],
		["CM", .40, .32], ["CDM", .34, 0], ["CM", .40, -.32], ["RW", .66, .7], ["ST", .72, 0], ["LW", .66, -.7]],
	"4-3-3 (wide)": [["GK", .02, 0], ["RB", .26, .82], ["CB", .18, .25], ["CB", .18, -.25], ["LB", .26, -.82],
		["CM", .42, .3], ["CDM", .34, 0], ["CM", .42, -.3], ["RW", .66, .9], ["ST", .72, 0], ["LW", .66, -.9]],
	"4-2-3-1": [["GK", .02, 0], ["RB", .22, .72], ["CB", .18, .25], ["CB", .18, -.25], ["LB", .22, -.72],
		["CDM", .34, .2], ["CDM", .34, -.2], ["RW", .54, .68], ["CAM", .54, 0], ["LW", .54, -.68], ["ST", .72, 0]],
	"3-5-2": [["GK", .02, 0], ["CB", .18, .4], ["CB", .16, 0], ["CB", .18, -.4], ["RM", .44, .82],
		["CM", .40, .25], ["CDM", .32, 0], ["CM", .40, -.25], ["LM", .44, -.82], ["ST", .68, .18], ["ST", .68, -.18]],
	"5-3-2": [["GK", .02, 0], ["RB", .26, .8], ["CB", .17, .38], ["CB", .15, 0], ["CB", .17, -.38], ["LB", .26, -.8],
		["CM", .40, .32], ["CM", .38, 0], ["CM", .40, -.32], ["ST", .66, .18], ["ST", .66, -.18]],
	"4-1-4-1": [["GK", .02, 0], ["RB", .22, .72], ["CB", .18, .25], ["CB", .18, -.25], ["LB", .22, -.72],
		["CDM", .32, 0], ["RM", .48, .75], ["CM", .46, .25], ["CM", .46, -.25], ["LM", .48, -.75], ["ST", .7, 0]],
	"3-4-3": [["GK", .02, 0], ["CB", .18, .4], ["CB", .16, 0], ["CB", .18, -.4], ["RM", .44, .8],
		["CM", .40, .2], ["CM", .40, -.2], ["LM", .44, -.8], ["RW", .66, .6], ["ST", .72, 0], ["LW", .66, -.6]],
	"4-2-2-2": [["GK", .02, 0], ["RB", .22, .72], ["CB", .18, .25], ["CB", .18, -.25], ["LB", .22, -.72],
		["CDM", .34, .2], ["CDM", .34, -.2], ["CAM", .52, .45], ["CAM", .52, -.45], ["ST", .7, .18], ["ST", .7, -.18]],
	"4-3-1-2": [["GK", .02, 0], ["RB", .22, .72], ["CB", .18, .25], ["CB", .18, -.25], ["LB", .22, -.72],
		["CM", .40, .32], ["CDM", .34, 0], ["CM", .40, -.32], ["CAM", .55, 0], ["ST", .7, .18], ["ST", .7, -.18]],
}
const ROLE_FIT := {
	"GK": ["GK"], "CB": ["CB", "CDM", "RB", "LB"], "RB": ["RB", "RM", "CB", "LB"], "LB": ["LB", "LM", "CB", "RB"],
	"CDM": ["CDM", "CM", "CB"], "CM": ["CM", "CDM", "CAM"], "CAM": ["CAM", "CM", "LW", "RW"],
	"RM": ["RM", "RW", "RB", "CM"], "LM": ["LM", "LW", "LB", "CM"], "RW": ["RW", "RM", "ST", "CAM"],
	"LW": ["LW", "LM", "ST", "CAM"], "ST": ["ST", "CAM", "LW", "RW"],
}

var db: Dictionary = {}
var clubs := {}
var nations := {}
var players := {}
var comps := {}
var settings := {
	"match_minutes": 6, "difficulty": 2, "camera": "broadcast", "controls": "buttons",
	"music_vol": 0.7, "sfx_vol": 0.9, "crowd_vol": 0.8, "quality": 1, "radar": true,
	"player_names": true, "vibration": true, "touch_on_desktop": false,
}

## the match the player is about to play (see make_match_config)
var match_config: Dictionary = {}
var match_result: Dictionary = {}
var return_screen := "main"
var tournament: Dictionary = {}

signal settings_changed


func _ready() -> void:
	randomize()
	load_world()
	load_settings()


# ------------------------------------------------------------------ data
func load_world() -> void:
	var f = FileAccess.open("res://data/world.json", FileAccess.READ)
	db = JSON.parse_string(f.get_as_text())
	for c in db["clubs"]:
		clubs[c["id"]] = c
	for n in db["nations"]:
		nations[n["code"]] = n
	players = db["players"]
	for c in db["comps"]:
		comps[c["id"]] = c


func is_touch() -> bool:
	return OS.has_feature("mobile") or OS.has_feature("web_android") or OS.has_feature("web_ios") \
		or bool(settings["touch_on_desktop"])


## Unified team record for a club id ("bgs") or a nation ("N:ZIM").
func team(id: String) -> Dictionary:
	if id.begins_with("N:"):
		var n: Dictionary = nations[id.substr(2)]
		return {"id": id, "kind": "nation", "name": n["name"], "short": n["code"], "colors": [n["home"][1], n["home"][2], n["home"][3]],
			"home": n["home"], "away": n["away"], "squad": n["squad"], "form": n["form"], "rating": n["rating"],
			"stadium": n["stadium"], "cont": n["cont"], "country": n["code"], "nick": n["nick"],
			"manager": n["manager"], "crest": "", "league": "National team"}
	var c: Dictionary = clubs[id]
	return {"id": id, "kind": "club", "name": c["name"], "short": c["short"], "colors": c["colors"], "home": c["home"],
		"away": c["away"], "squad": c["squad"], "form": c["form"], "rating": c["rating"], "stadium": c["stadium"],
		"cont": c["cont"], "country": c["country"], "nick": c["nick"], "manager": c["manager"],
		"crest": "res://assets/art/crests/%s.png" % id, "league": league_name(int(c["tier"])), "tier": int(c["tier"])}


func league_name(tier: int) -> String:
	return ["", "Super Lions League", "Elephants League", "Eagles League", "Buffalo League", "Rhino League"][tier]


func player(pid: String) -> Dictionary:
	return players.get(pid, {})


func clubs_in_tier(tier: int) -> Array:
	var out = []
	for c in db["clubs"]:
		if int(c["tier"]) == tier:
			out.append(c["id"])
	return out


func all_club_ids() -> Array:
	var out = []
	for c in db["clubs"]:
		out.append(c["id"])
	return out


func all_nation_ids() -> Array:
	var out = []
	for n in db["nations"]:
		out.append("N:" + n["code"])
	return out


func team_rating(id: String) -> float:
	return float(team(id)["rating"])


## Picks the best XI for the team's formation. Returns [{pid, role, x, y}].
func lineup(team_id: String, exclude: Array = []) -> Array:
	var t = team(team_id)
	var form: String = t["form"] if FORMATIONS.has(t["form"]) else "4-4-2"
	var slots: Array = FORMATIONS[form]
	var pool: Array = []
	for pid in t["squad"]:
		if not exclude.has(pid):
			pool.append(pid)
	var used = {}
	var out = []
	# fill the slots in an order that makes sure the keeper and spine are picked first
	var order = range(slots.size())
	order.sort_custom(func(a, b): return _slot_priority(slots[a][0]) < _slot_priority(slots[b][0]))
	var picked = {}
	for i in order:
		var role: String = slots[i][0]
		var best = ""
		var best_score = -999.0
		for pid in pool:
			if used.has(pid):
				continue
			var p: Dictionary = players[pid]
			var fit: Array = ROLE_FIT[role]
			var k = fit.find(p["pos"])
			var score = float(p["ovr"]) - (40.0 if k < 0 else k * 6.0)
			if role == "GK" and p["pos"] != "GK":
				score -= 100
			if role != "GK" and p["pos"] == "GK":
				score -= 100
			if score > best_score:
				best_score = score
				best = pid
		used[best] = true
		picked[i] = best
	for i in range(slots.size()):
		out.append({"pid": picked[i], "role": slots[i][0], "x": slots[i][1], "y": slots[i][2]})
	return out


func _slot_priority(role: String) -> int:
	return {"GK": 0, "ST": 1, "CB": 2, "CAM": 3, "CM": 4, "CDM": 5}.get(role, 6)


func bench(team_id: String, xi: Array) -> Array:
	var used = {}
	for s in xi:
		used[s["pid"]] = true
	var out = []
	for pid in team(team_id)["squad"]:
		if not used.has(pid):
			out.append(pid)
	out.sort_custom(func(a, b): return players[a]["ovr"] > players[b]["ovr"])
	return out.slice(0, 9)


func lineup_strength(team_id: String) -> float:
	var s = 0.0
	var xi = lineup(team_id)
	for sl in xi:
		s += float(players[sl["pid"]]["ovr"])
	return s / max(1, xi.size())


# ------------------------------------------------------------------ kits
func color_dist(a: Color, b: Color) -> float:
	return Vector3(a.r - b.r, a.g - b.g, a.b - b.b).length()


## Chooses kits so the two teams never clash. Returns ["home"/"away", "home"/"away"].
func choose_kits(home_id: String, away_id: String) -> Array:
	var h = team(home_id)
	var a = team(away_id)
	var hc = Color(h["home"][1])
	var ac_home = Color(a["home"][1])
	var ac_away = Color(a["away"][1])
	if color_dist(hc, ac_home) < 0.45 and color_dist(hc, ac_away) > color_dist(hc, ac_home):
		return ["home", "away"]
	return ["home", "home"]


# ------------------------------------------------------------------ match
func make_match_config(home_id: String, away_id: String, user_side: int, opts: Dictionary = {}) -> Dictionary:
	var kits = choose_kits(home_id, away_id)
	var cfg = {
		"home": home_id, "away": away_id, "home_kit": kits[0], "away_kit": kits[1],
		"user_side": user_side,  # 0 home, 1 away, 2 both (local 1v1), -1 watch
		"minutes": int(settings["match_minutes"]), "difficulty": int(settings["difficulty"]),
		"knockout": false, "first_leg": [], "comp_name": "Friendly", "comp_id": "",
		"stadium": team(home_id)["stadium"], "fixture_id": "",
	}
	cfg.merge(opts, true)
	return cfg


func start_match(cfg: Dictionary, back_to: String) -> void:
	match_config = cfg
	return_screen = back_to
	get_tree().change_scene_to_file("res://scenes/Match.tscn")


func finish_match(result: Dictionary) -> void:
	match_result = result
	get_tree().change_scene_to_file("res://scenes/Main.tscn")


# ------------------------------------------------------------------ settings
func load_settings() -> void:
	var cf = ConfigFile.new()
	if cf.load(SETTINGS_PATH) == OK:
		for k in settings.keys():
			settings[k] = cf.get_value("settings", k, settings[k])
	apply_settings()


func save_settings() -> void:
	var cf = ConfigFile.new()
	for k in settings.keys():
		cf.set_value("settings", k, settings[k])
	cf.save(SETTINGS_PATH)
	apply_settings()


func apply_settings() -> void:
	if is_instance_valid(Sound):
		Sound.apply_volumes()
	settings_changed.emit()


# ------------------------------------------------------------------ tournament save
func save_tournament() -> void:
	if tournament.is_empty():
		if FileAccess.file_exists(TOURNAMENT_PATH):
			DirAccess.remove_absolute(TOURNAMENT_PATH)
		return
	var f = FileAccess.open(TOURNAMENT_PATH, FileAccess.WRITE)
	f.store_string(JSON.stringify(tournament))


func load_tournament() -> bool:
	if not FileAccess.file_exists(TOURNAMENT_PATH):
		return false
	var f = FileAccess.open(TOURNAMENT_PATH, FileAccess.READ)
	var d = JSON.parse_string(f.get_as_text())
	if typeof(d) != TYPE_DICTIONARY:
		return false
	tournament = d
	return true


func has_saved_tournament() -> bool:
	return FileAccess.file_exists(TOURNAMENT_PATH)
