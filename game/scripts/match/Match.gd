extends Node3D
## The 11 v 11 match: stadium, teams, rules, AI, restarts, camera and clock.
## Coordinates: x along the pitch (-52.5..52.5), z across (-34..34), metres.

const HL := 52.5
const HW := 34.0
const GOAL_HW := 3.66
const GOAL_H := 2.44
const BOX_L := 16.5
const BOX_HW := 20.16

enum St { KICKOFF, PLAY, RESTART, GOAL, BREAK, FULLTIME, PENS }

# difficulty tables (index = Game.DIFFICULTIES)
const AI_SPEED := [0.86, 0.92, 1.0, 1.05, 1.1]
const AI_REACT := [0.55, 0.4, 0.28, 0.2, 0.13]
const AI_ERROR := [1.7, 1.35, 1.0, 0.8, 0.62]
const AI_TACKLE := [-0.16, -0.07, 0.0, 0.06, 0.12]
const AI_KEEP := [-0.18, -0.08, 0.0, 0.06, 0.12]

var cfg: Dictionary
var team_ids := ["", ""]
var team_names := ["", ""]
var team_colors := [Color.WHITE, Color.WHITE]
var players := [[], []]          # Array[Footballer] on the pitch
var bench := [[], []]            # pids
var subs_used := [0, 0]
var lineup_pids := [[], []]      # everyone who played
var dir := [1, -1]               # attacking direction (x sign) per team
var score := [0, 0]
var state := St.KICKOFF
var clock := 0.0                 # game minutes
var period := 1                  # 1,2 = halves, 3,4 = extra time
var period_end := 45.0
var ball: MatchBall
var cam: Camera3D
var hud: Node
var touch: Node
var humans := []                 # [{side, input, pl: Footballer}]
var events := []
var stats := {"shots": [0, 0], "on_target": [0, 0], "poss": [0.0, 0.0], "fouls": [0, 0], "corners": [0, 0],
	"yellow": [0, 0], "red": [0, 0], "offsides": [0, 0]}
var poss_team := -1
var restart := {}
var offside_set := []
var last_passer: Footballer = null
var last_pass_time := -100.0
var kickoff_team := 0
var state_t := 0.0
var diff := 2
var cam_mode := "broadcast"
var real_per_min := 4.0
var knockout := false
var first_leg := []
var pens := []
var paused := false
var time_scale := 1.0            # tests run the match faster
var headless_test := false
var _prev_keys := {}
var _shot_power := [0.0, 0.0]
var _shooting := [false, false]
var _ai_t := 0.0
var _crowd_level := 0.3
var _last_scorer: Footballer = null
var _goal_side := 0
var gk_kits := [[], []]


func _ready() -> void:
	cfg = Game.match_config if not Game.match_config.is_empty() else Game.make_match_config("bgs", "bgu", 0)
	headless_test = cfg.get("test", false)
	time_scale = float(cfg.get("time_scale", 1.0))
	team_ids = [cfg["home"], cfg["away"]]
	diff = int(cfg["difficulty"])
	knockout = bool(cfg.get("knockout", false))
	first_leg = cfg.get("first_leg", [])
	real_per_min = float(cfg["minutes"]) * 60.0 / 90.0
	cam_mode = Game.settings["camera"]
	Toon.outlines_enabled = int(Game.settings["quality"]) >= 1
	Sound.stop_music()
	_build_environment()
	_build_pitch()
	_build_stadium()
	_build_goals()
	_build_teams()
	ball = MatchBall.new()
	add_child(ball)
	ball.position = Vector3(0, MatchBall.R, 0)
	cam = Camera3D.new()
	cam.fov = 42
	cam.far = 600
	add_child(cam)
	cam.position = Vector3(0, 24, 42)
	cam.look_at(Vector3.ZERO)
	_setup_humans()
	if not headless_test:
		hud = preload("res://scripts/match/HUD.gd").new()
		hud.match_node = self
		add_child(hud)
		if Game.is_touch():
			touch = preload("res://scripts/match/TouchControls.gd").new()
			hud.add_child(touch)
		Sound.crowd_on(true)
	_begin_kickoff(0)


# ================================================================== BUILD
func _build_environment() -> void:
	var env = Environment.new()
	env.background_mode = Environment.BG_COLOR
	var night: bool = cfg["stadium"] in ["The Sphere", "The King Dome"] or randf() < 0.35
	env.background_color = Color("#0B1530") if night else Color("#8CC3E6")
	env.ambient_light_color = Color.WHITE
	var we = WorldEnvironment.new()
	we.environment = env
	add_child(we)


func _box(size: Vector3, pos: Vector3, m: Material, rot := Vector3.ZERO) -> MeshInstance3D:
	var b = BoxMesh.new()
	b.size = size
	var mi = MeshInstance3D.new()
	mi.mesh = b
	mi.material_override = m
	mi.position = pos
	mi.rotation = rot
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(mi)
	return mi


func _build_pitch() -> void:
	var outside = PlaneMesh.new()
	outside.size = Vector2(260, 200)
	var mo = MeshInstance3D.new()
	mo.mesh = outside
	var ground = Color("#C9A86A") if cfg["stadium"] == "The BG Constellation" else Color("#2E6B33")
	if cfg["stadium"] == "The King Dome":
		ground = Color("#D8B878")
	mo.material_override = Toon.flat(ground)
	mo.position.y = -0.05
	add_child(mo)
	var p = PlaneMesh.new()
	p.size = Vector2(111, 74)
	var mi = MeshInstance3D.new()
	mi.mesh = p
	mi.material_override = Toon.flat(Color.WHITE, load("res://assets/tex/pitch.png"))
	add_child(mi)


func _build_stadium() -> void:
	var crowd_t: Texture2D = load("res://assets/tex/crowd.png")
	var home_c = Color(Game.team(team_ids[0])["colors"][0])
	var roof_m = Toon.mat(home_c.darkened(0.25), int(Game.settings["quality"]) >= 2)
	var conc = Toon.mat(Color("#B9BCC4"), false)
	var tiers = 2 if int(Game.settings["quality"]) == 0 else 3
	for side in [-1, 1]:
		for t in tiers:
			var h = 3.2
			var d = 7.0
			# long sides
			var z = side * (HW + 7 + t * d)
			var st = _box(Vector3(130, h, d), Vector3(0, 1.6 + t * h, z), Toon.tex_mat(crowd_t, Color.WHITE, false, Vector2(10, 1), false))
			st.rotation.x = side * -0.18
			# ends
			var x = side * (HL + 8 + t * d)
			var se = _box(Vector3(d, h, 92), Vector3(x, 1.6 + t * h, 0), Toon.tex_mat(crowd_t, Color.WHITE, false, Vector2(7, 1), false))
			se.rotation.z = side * 0.18
		_box(Vector3(136, 1.0, 26), Vector3(0, 2.0 + tiers * 3.2 + 3.0, side * (HW + 16)), roof_m)
		_box(Vector3(26, 1.0, 96), Vector3(side * (HL + 17), 2.0 + tiers * 3.2 + 3.0, 0), roof_m)
		# ad boards
		var board_m = Toon.mat(Color("#0E1A3D"), false)
		_box(Vector3(108, 0.9, 0.2), Vector3(0, 0.45, side * (HW + 3.2)), board_m)
		_box(Vector3(0.2, 0.9, 70), Vector3(side * (HL + 3.2), 0.45, 0), board_m)
		for i in range(-4, 5):
			var lab = Label3D.new()
			lab.text = "KINGS OF THE PITCH" if i % 2 == 0 else str(cfg.get("comp_name", "")).to_upper()
			lab.font_size = 64
			lab.pixel_size = 0.012
			lab.modulate = Color("#E8B923") if i % 2 == 0 else Color.WHITE
			lab.position = Vector3(i * 12.0, 0.45, side * (HW + 3.08))
			lab.rotation.y = PI if side > 0 else 0.0
			add_child(lab)
		# floodlight towers
		for e in [-1, 1]:
			_box(Vector3(1.2, 34, 1.2), Vector3(e * (HL + 14), 17, side * (HW + 22)), conc)
			_box(Vector3(6, 3, 1), Vector3(e * (HL + 14), 34, side * (HW + 21.5)), Toon.flat(Color("#FFF6D0")))
	# signature stadium details
	match cfg["stadium"]:
		"The BG Constellation":
			var red = Toon.mat(Color("#D7141A"), true, 0.05)
			for i in 8:
				var a = TAU * (i + 0.5) / 8.0
				var px = cos(a) * 98.0
				var pz = sin(a) * 78.0
				var fin = _box(Vector3(2.5, 26, 7), Vector3(px, 12, pz), red)
				fin.rotation.y = -a
				fin.rotation.z = 0.35
		"BG Fortress":
			var sky = Toon.mat(Color("#4FB3E8"), true, 0.05)
			for sx in [-1, 1]:
				for sz in [-1, 1]:
					_box(Vector3(9, 26, 9), Vector3(sx * (HL + 18), 13, sz * (HW + 18)), sky)
					for k in 3:
						_box(Vector3(2.2, 3, 2.2), Vector3(sx * (HL + 18) + (k - 1) * 3.4, 27.5, sz * (HW + 18)), sky)
		"The King Dome", "The Sphere":
			var ring_c = Color("#F5C400") if cfg["stadium"] == "The King Dome" else Color("#DDE6F0")
			for i in 24:
				var a2 = TAU * i / 24.0
				var seg = _box(Vector3(3, 1.2, 24), Vector3(cos(a2) * 84, 26, sin(a2) * 64), Toon.mat(ring_c, false))
				seg.rotation.y = -a2 + PI / 2


func _build_goals() -> void:
	var white = Toon.mat(Color.WHITE, true, 0.02)
	var net = Toon.flat(Color(1, 1, 1, 0.28))
	for s in [-1, 1]:
		var x = s * HL
		for z in [-GOAL_HW, GOAL_HW]:
			var post = CylinderMesh.new()
			post.top_radius = 0.06
			post.bottom_radius = 0.06
			post.height = GOAL_H
			var mi = MeshInstance3D.new()
			mi.mesh = post
			mi.material_override = white
			mi.position = Vector3(x, GOAL_H / 2, z)
			add_child(mi)
		_box(Vector3(0.12, 0.12, GOAL_HW * 2 + 0.12), Vector3(x, GOAL_H, 0), white)
		_box(Vector3(2.0, 0.02, GOAL_HW * 2), Vector3(x + s * 1.0, GOAL_H, 0), net)
		_box(Vector3(0.02, GOAL_H, GOAL_HW * 2), Vector3(x + s * 2.0, GOAL_H / 2, 0), net)
		for z2 in [-GOAL_HW, GOAL_HW]:
			_box(Vector3(2.0, GOAL_H, 0.02), Vector3(x + s * 1.0, GOAL_H / 2, z2), net)
		for z3 in [-HW, HW]:
			_box(Vector3(0.05, 1.5, 0.05), Vector3(x, 0.75, z3), Toon.mat(Color("#E8B923"), false))


func _gk_kit(kit_a: Array, kit_b: Array) -> Array:
	var opts = [["plain", "#1FAF5A", "#0B0B0B", "#0B0B0B"], ["plain", "#FF8A00", "#111111", "#111111"],
		["plain", "#7B2CBF", "#FFFFFF", "#7B2CBF"], ["plain", "#E6E600", "#111111", "#111111"],
		["plain", "#00B4D8", "#0B0B0B", "#0B0B0B"]]
	for o in opts:
		var c = Color(o[1])
		if Game.color_dist(c, Color(kit_a[1])) > 0.5 and Game.color_dist(c, Color(kit_b[1])) > 0.5:
			return o
	return opts[0]


func _build_teams() -> void:
	var kits = []
	for side in 2:
		var t = Game.team(team_ids[side])
		team_names[side] = t["name"]
		var k: Array = t[cfg["home_kit"] if side == 0 else cfg["away_kit"]]
		kits.append(k)
		team_colors[side] = Color(k[1])
	gk_kits[0] = _gk_kit(kits[0], kits[1])
	gk_kits[1] = _gk_kit(kits[1], kits[0])
	if Game.color_dist(Color(gk_kits[0][1]), Color(gk_kits[1][1])) < 0.2:
		gk_kits[1] = ["plain", "#202020", "#FFD200", "#202020"]
	for side in 2:
		var xi = Game.lineup(team_ids[side])
		bench[side] = Game.bench(team_ids[side], xi)
		for slot in xi:
			var f = Footballer.new()
			add_child(f)
			f.setup(slot["pid"], Game.player(slot["pid"]), side, kits[side], gk_kits[side], slot)
			players[side].append(f)
			lineup_pids[side].append(slot["pid"])
	_apply_speed()


func _apply_speed() -> void:
	for side in 2:
		var is_ai_team = true
		for h in humans:
			if h["side"] == side:
				is_ai_team = false
		for f in players[side]:
			f.speed_mul = AI_SPEED[diff] if is_ai_team else 1.0


func _setup_humans() -> void:
	var us: int = int(cfg["user_side"])
	humans.clear()
	if us == 0 or us == 1:
		humans.append({"side": us, "dev": 0, "pl": null})
	elif us == 2:
		humans.append({"side": 0, "dev": 0, "pl": null})
		humans.append({"side": 1, "dev": 1, "pl": null})
	_apply_speed()


func is_human_side(side: int) -> bool:
	for h in humans:
		if h["side"] == side:
			return true
	return false


# ================================================================== GEOMETRY
func goal_pos(side: int) -> Vector3:
	## the goal that `side` attacks
	return Vector3(dir[side] * HL, 0, 0)


func own_goal(side: int) -> Vector3:
	return Vector3(-dir[side] * HL, 0, 0)


func slot_world(f: Footballer, attack_bias := 0.0) -> Vector3:
	var s: int = f.team
	var b = (ball.position.x * dir[s] + HL) / (2.0 * HL)   # 0 own goal .. 1 opposition goal
	var fx = f.base.x * 0.62 + b * 0.36 + attack_bias
	if f.role in ["CB", "LB", "RB"]:
		fx = min(fx, 0.62)
	fx = clampf(fx, 0.04, 0.9)
	var x = dir[s] * (-HL + fx * 2.0 * HL) * 0.96
	var z = f.base.y * dir[s] * HW * 0.82
	z += (ball.position.z - z) * 0.22
	return Vector3(x, 0, clampf(z, -HW + 1.5, HW - 1.5))


func in_box(p: Vector3, defending_side: int) -> bool:
	var gx = -dir[defending_side] * HL
	return abs(p.x - gx) < BOX_L and abs(p.z) < BOX_HW


func second_last_defender_x(def_side: int) -> float:
	## x (in attacking direction of the other team) of the second-last defender
	var att = 1 - def_side
	var xs = []
	for f in players[def_side]:
		xs.append(f.position.x * dir[att])
	xs.sort()
	return xs[xs.size() - 2] if xs.size() >= 2 else HL


func offside_now(f: Footballer) -> bool:
	var s: int = f.team
	var fx = f.position.x * dir[s]
	if fx <= 0.0:
		return false
	if fx <= ball.position.x * dir[s]:
		return false
	return fx > second_last_defender_x(1 - s) + 0.3


func nearest(side: int, p: Vector3, exclude: Footballer = null, skip_gk := true) -> Footballer:
	var best: Footballer = null
	var bd = 1e9
	for f in players[side]:
		if f == exclude or (skip_gk and f.is_gk) or f.sent_off:
			continue
		var d = f.position.distance_squared_to(p)
		if d < bd:
			bd = d
			best = f
	return best


func gk_of(side: int) -> Footballer:
	for f in players[side]:
		if f.is_gk:
			return f
	return players[side][0]


# ================================================================== LOOP
func _physics_process(delta: float) -> void:
	if paused:
		return
	var steps = int(ceil(time_scale))
	var dt = delta * time_scale / steps
	for i in steps:
		_tick(dt)
	if not headless_test:
		_update_camera(delta)


func _tick(dt: float) -> void:
	state_t += dt
	_read_inputs(dt)
	match state:
		St.PLAY:
			clock += dt / real_per_min
			_update_players(dt)
			ball.step(dt)
			_ball_rules(dt)
			if ball.owner_p:
				stats["poss"][ball.owner_p.team] += dt
			_ai_subs()
			if clock >= period_end:
				_end_period()
		St.KICKOFF, St.RESTART:
			_update_restart(dt)
			ball.step(dt)
		St.GOAL:
			for side in 2:
				for f in players[side]:
					f.steer(Vector3.ZERO, dt)
					f.animate(dt)
			if is_instance_valid(_last_scorer):
				_last_scorer.steer((Vector3(_last_scorer.position.x, 0, sign(_last_scorer.position.z + 0.01) * HW * 0.8) - _last_scorer.position).normalized() * 5.0, dt)
			ball.step(dt)
			if state_t > 3.2:
				_begin_kickoff(1 - _goal_side)
		St.BREAK:
			if state_t > (2.5 if headless_test else 4.0):
				_start_next_period()
		St.FULLTIME, St.PENS:
			for side in 2:
				for f in players[side]:
					f.steer(Vector3.ZERO, dt)
					f.animate(dt)
	for side in 2:
		for f in players[side]:
			f.kick_cd = max(0.0, f.kick_cd - dt)
			f.stun = max(0.0, f.stun - dt)
			f.tackle_cd = max(0.0, f.tackle_cd - dt)
			f.dive = max(0.0, f.dive - dt)
	var target = 0.35
	if state == St.PLAY and ball.owner_p:
		var att: int = ball.owner_p.team
		var dist_goal = ball.position.distance_to(goal_pos(att))
		target = clampf(1.0 - dist_goal / 70.0, 0.25, 1.0)
	_crowd_level = lerpf(_crowd_level, target, dt * 0.8)
	if not headless_test:
		Sound.crowd_intensity(_crowd_level)


# ------------------------------------------------------------------ input
func _key(k: int) -> bool:
	return Input.is_key_pressed(k)


func _edge(name: String, now: bool) -> bool:
	var was: bool = _prev_keys.get(name, false)
	_prev_keys[name] = now
	return now and not was


func _read_inputs(_dt: float) -> void:
	for h in humans:
		var dev: int = h["dev"]
		var mv = Vector2.ZERO
		var p_pass = false
		var p_shoot = false
		var p_thru = false
		var p_sprint = false
		var p_switch = false
		if dev == 0:
			mv = Vector2(float(_key(KEY_D)) - float(_key(KEY_A)), float(_key(KEY_S)) - float(_key(KEY_W)))
			if humans.size() == 1:
				mv += Vector2(float(_key(KEY_RIGHT)) - float(_key(KEY_LEFT)), float(_key(KEY_DOWN)) - float(_key(KEY_UP)))
			p_pass = _key(KEY_J)
			p_shoot = _key(KEY_K)
			p_thru = _key(KEY_L)
			p_sprint = _key(KEY_SHIFT)
			p_switch = _key(KEY_SPACE)
		else:
			mv = Vector2(float(_key(KEY_RIGHT)) - float(_key(KEY_LEFT)), float(_key(KEY_DOWN)) - float(_key(KEY_UP)))
			p_pass = _key(KEY_KP_1) or _key(KEY_COMMA)
			p_shoot = _key(KEY_KP_2) or _key(KEY_PERIOD)
			p_thru = _key(KEY_KP_3) or _key(KEY_SLASH)
			p_sprint = _key(KEY_KP_0) or _key(KEY_CTRL)
			p_switch = _key(KEY_KP_ENTER) or _key(KEY_ENTER)
		# gamepad
		var pads = Input.get_connected_joypads()
		if dev < pads.size():
			var j: int = pads[dev]
			var jv = Vector2(Input.get_joy_axis(j, JOY_AXIS_LEFT_X), Input.get_joy_axis(j, JOY_AXIS_LEFT_Y))
			if jv.length() > 0.2:
				mv += jv
			p_pass = p_pass or Input.is_joy_button_pressed(j, JOY_BUTTON_A)
			p_shoot = p_shoot or Input.is_joy_button_pressed(j, JOY_BUTTON_B)
			p_thru = p_thru or Input.is_joy_button_pressed(j, JOY_BUTTON_Y)
			p_sprint = p_sprint or Input.get_joy_axis(j, JOY_AXIS_TRIGGER_RIGHT) > 0.4 or Input.is_joy_button_pressed(j, JOY_BUTTON_RIGHT_SHOULDER)
			p_switch = p_switch or Input.is_joy_button_pressed(j, JOY_BUTTON_LEFT_SHOULDER) or Input.is_joy_button_pressed(j, JOY_BUTTON_X)
		# touch (player 1 only)
		if dev == 0 and touch:
			var ts: Dictionary = touch.state()
			mv += ts["move"]
			p_pass = p_pass or ts["pass"]
			p_shoot = p_shoot or ts["shoot"]
			p_thru = p_thru or ts["through"]
			p_sprint = p_sprint or ts["sprint"]
			p_switch = p_switch or ts["switch"]
			if ts.get("swipe_shot", false):
				h["swipe"] = ts["swipe_power"]
		if cfg.get("bot_input", false):
			var bi = _bot_input(h)
			mv = bi[0]; p_pass = bi[1]; p_shoot = bi[2]; p_thru = bi[3]; p_sprint = bi[4]; p_switch = bi[5]
		if mv.length() > 1.0:
			mv = mv.normalized()
		var tag = str(dev)
		h["move"] = mv
		h["pass"] = _edge("pass" + tag, p_pass)
		h["thru"] = _edge("thru" + tag, p_thru)
		h["switch"] = _edge("switch" + tag, p_switch)
		h["sprint"] = p_sprint
		h["shoot_held"] = p_shoot
		h["shoot_press"] = _edge("shoot" + tag, p_shoot)
		var released: bool = (not p_shoot) and _prev_keys.get("shoot_hold" + tag, false)
		_prev_keys["shoot_hold" + tag] = p_shoot
		h["shoot_release"] = released


var _bot_hold := 0.0


func _bot_input(h: Dictionary) -> Array:
	## crude scripted "human" used by automated tests to drive the human code paths
	var pl: Footballer = h["pl"]
	if pl == null:
		return [Vector2.ZERO, false, false, false, false, randf() < 0.05]
	var side: int = h["side"]
	var target = ball.position
	if ball.owner_p == pl:
		target = goal_pos(side)
	var d = target - pl.position
	var mv = Vector2(d.x, d.z).normalized() if d.length() > 0.5 else Vector2.ZERO
	var shoot = false
	var pass_ = false
	if ball.owner_p == pl:
		if pl.position.distance_to(goal_pos(side)) < 22.0 or _bot_hold > 0.0:
			_bot_hold += 0.016
			shoot = _bot_hold < 0.5
			if not shoot:
				_bot_hold = 0.0
		elif randf() < 0.02:
			pass_ = true
	else:
		_bot_hold = 0.0
		shoot = ball.owner_p != null and ball.owner_p.team != side and pl.position.distance_to(ball.position) < 2.0 and randf() < 0.1
	if state == St.RESTART or state == St.KICKOFF:
		pass_ = state_t > 1.0 and randf() < 0.1
	return [mv, pass_, shoot, randf() < 0.01, d.length() > 10.0, randf() < 0.01]


func world_move(mv: Vector2) -> Vector3:
	return Vector3(mv.x, 0, mv.y)


# ------------------------------------------------------------------ players
func _update_players(dt: float) -> void:
	_ai_t -= dt
	var think = _ai_t <= 0.0
	if think:
		_ai_t = 0.12
	var carrier = ball.owner_p
	for h in humans:
		_human_control(h, dt)
	for side in 2:
		var attacking = poss_team == side
		var presser = nearest(side, ball.predict(0.25))
		var cover = nearest(side, ball.predict(0.25), presser)
		for f in players[side]:
			if f.sent_off:
				continue
			if f.human >= 0:
				f.animate(dt)
				continue
			if f.is_gk:
				_gk_ai(f, dt)
				f.animate(dt)
				continue
			var target: Vector3
			var sprint = false
			if f == carrier:
				_carrier_ai(f, dt)
				f.animate(dt)
				continue
			if f.stun > 0.0:
				f.steer(Vector3.ZERO, dt)
				f.animate(dt)
				continue
			if carrier == null:
				# loose ball: nearest player chases, receivers move onto the pass
				if f.expect_ball or f == presser:
					target = _intercept_point(f)
					sprint = true
				else:
					target = slot_world(f, 0.04 if attacking else -0.04)
			elif attacking:
				target = slot_world(f, 0.1)
				if f.role in ["ST", "LW", "RW", "CAM"] or (f.role in ["LM", "RM", "LB", "RB"] and randf() < 0.002):
					var line = second_last_defender_x(1 - side)
					var cx = ball.position.x * dir[side]
					if cx > -10.0:
						var run_x: float = min(line - 0.4, HL - 8.0)
						target.x = dir[side] * max(run_x, target.x * dir[side])
				if f.position.distance_to(carrier.position) < 6.0:
					target += (f.position - carrier.position).normalized() * 3.0
			else:
				if f == presser:
					target = carrier.position + carrier.vel * 0.3
					sprint = true
					if f.position.distance_to(carrier.position) < 1.5 and think:
						_ai_tackle(f, carrier)
				elif f == cover:
					target = carrier.position.lerp(own_goal(side), 0.25)
				else:
					target = slot_world(f, -0.08)
					# mark the closest attacker in the zone
					var opp = nearest(1 - side, target)
					if opp and opp.position.distance_to(target) < 9.0:
						target = opp.position.lerp(own_goal(side), 0.12)
			target.x = clampf(target.x, -HL - 1.0, HL + 1.0)
			target.z = clampf(target.z, -HW - 1.0, HW + 1.0)
			var to = target - f.position
			to.y = 0
			var d = to.length()
			var spd = f.max_speed(sprint or d > 12.0) * clampf(d / 2.5, 0.0, 1.0)
			f.steer(to.normalized() * spd if d > 0.3 else Vector3.ZERO, dt)
			if d < 0.5:
				f.face(ball.position - f.position, dt)
			f.animate(dt)
	_separate()


func _separate() -> void:
	var all = players[0] + players[1]
	for i in all.size():
		var a: Footballer = all[i]
		for j in range(i + 1, all.size()):
			var b: Footballer = all[j]
			var d = a.position - b.position
			d.y = 0
			var l = d.length()
			if l < 0.7 and l > 0.001:
				var push = d / l * (0.7 - l) * 0.5
				a.position += push
				b.position -= push


func _intercept_point(f: Footballer) -> Vector3:
	var best = ball.predict(0.0)
	for k in range(1, 12):
		var t = k * 0.15
		var p = ball.predict(t)
		if f.position.distance_to(p) / f.max_speed(true) <= t:
			return p
		best = p
	return best


# ------------------------------------------------------------------ human
func _human_control(h: Dictionary, dt: float) -> void:
	var side: int = h["side"]
	var pl: Footballer = h["pl"]
	var carrier = ball.owner_p
	# keep control on the ball carrier; otherwise allow switching
	if carrier and carrier.team == side and not carrier.is_gk and pl != carrier:
		_set_control(h, carrier)
		pl = carrier
	if pl == null or pl.sent_off:
		_set_control(h, nearest(side, ball.position))
		pl = h["pl"]
	var defending = carrier == null or carrier.team != side
	if defending and h["switch"]:
		_set_control(h, nearest(side, ball.predict(0.3), pl))
		pl = h["pl"]
	elif defending and carrier == null and pl.position.distance_to(ball.position) > 22.0:
		var n = nearest(side, ball.predict(0.3))
		if n and n != pl and n.position.distance_to(ball.position) < pl.position.distance_to(ball.position) - 8.0:
			_set_control(h, n)
			pl = n
	if pl.stun > 0.0:
		pl.steer(Vector3.ZERO, dt)
		return
	var mv = world_move(h["move"])
	var sprint: bool = h["sprint"]
	pl.steer(mv * pl.max_speed(sprint), dt)
	if mv.length() < 0.1 and carrier != pl:
		pl.face(ball.position - pl.position, dt)
	if carrier == pl:
		var aim = mv if mv.length() > 0.2 else pl.facing
		if h["pass"]:
			_do_pass(pl, aim, false)
		elif h["thru"]:
			_do_pass(pl, aim, true)
		elif h.has("swipe"):
			_shoot(pl, float(h["swipe"]), mv.z)
			h.erase("swipe")
		elif h["shoot_held"]:
			_shot_power[side] = min(1.0, _shot_power[side] + dt * 1.25)
			_shooting[side] = true
		elif h["shoot_release"] and _shooting[side]:
			_shoot(pl, max(0.3, _shot_power[side]), mv.z)
			_shot_power[side] = 0.0
			_shooting[side] = false
	else:
		_shooting[side] = false
		_shot_power[side] = 0.0
		if carrier and carrier.team != side:
			if h["shoot_press"] and pl.position.distance_to(carrier.position) < 2.2 and pl.tackle_cd <= 0.0:
				_tackle(pl, carrier, true)
			elif h["thru"]:
				# call a team-mate to press
				var mate = nearest(side, carrier.position, pl)
				if mate:
					mate.expect_ball = true
		elif carrier == null:
			# first-time shot / header when the ball arrives
			if h["shoot_press"] and pl.position.distance_to(ball.position) < 1.6 and ball.position.y < 2.6:
				_shoot(pl, 0.7, mv.z)
			elif h["pass"] and pl.position.distance_to(ball.position) < 1.4:
				_do_pass(pl, mv if mv.length() > 0.2 else pl.facing, false)
	h["pl"] = pl


func _set_control(h: Dictionary, f: Footballer) -> void:
	var old: Footballer = h["pl"]
	if old == f:
		return
	if old:
		old.set_human(-1)
	h["pl"] = f
	if f:
		f.set_human(int(h["dev"]))


func shot_power(side: int) -> float:
	return _shot_power[side]


# ------------------------------------------------------------------ AI: carrier
func _carrier_ai(f: Footballer, dt: float) -> void:
	var side: int = f.team
	var goal = goal_pos(side)
	var to_goal = goal - f.position
	var dist = to_goal.length()
	f.decide_t -= dt
	var react: float = AI_REACT[diff] if not is_human_side(side) else 0.25
	if f.decide_t <= 0.0:
		f.decide_t = react + randf() * 0.15
		var pressure = 99.0
		var opp = nearest(1 - side, f.position, null, false)
		if opp:
			pressure = opp.position.distance_to(f.position)
		var angle_ok: bool = abs(f.position.z) < 18.0
		if dist < 13.0 or (dist < 28.0 and angle_ok and randf() < (0.6 if dist < 20 else 0.3)):
			_shoot(f, randf_range(0.55, 0.9), randf_range(-0.9, 0.9))
			return
		var best = _best_pass(f)
		var adv_ok: bool = best.size() > 0 and float(best["score"]) > (0.7 if pressure > 4.0 else 0.0)
		if adv_ok and (pressure < 3.5 or randf() < 0.35):
			_do_pass(f, (best["f"] as Footballer).position - f.position, best["through"], best["f"])
			return
	# dribble towards goal, steering away from the nearest opponent
	var steer_dir = to_goal.normalized()
	var opp2 = nearest(1 - side, f.position + steer_dir * 3.0, null, false)
	if opp2 and opp2.position.distance_to(f.position) < 5.0:
		var away = (f.position - opp2.position).normalized()
		steer_dir = (steer_dir * 1.2 + away * 0.9).normalized()
	if abs(f.position.z) > HW - 3.0:
		steer_dir.z -= sign(f.position.z) * 0.6
	f.steer(steer_dir.normalized() * f.max_speed(dist > 25.0) * 0.92, dt)


func _best_pass(f: Footballer) -> Dictionary:
	var side: int = f.team
	var best = {}
	var bs = -99.0
	for q in players[side]:
		if q == f or q.sent_off or q.is_gk:
			continue
		var d = q.position.distance_to(f.position)
		if d < 5.0 or d > 45.0:
			continue
		var gain = (q.position.x - f.position.x) * dir[side]
		var open_d = 10.0
		var o = nearest(1 - side, q.position, null, false)
		if o:
			open_d = min(10.0, o.position.distance_to(q.position))
		var lane = _lane_clear(f.position, q.position, 1 - side)
		var s = gain * 0.12 + open_d * 0.2 + (1.0 if lane else -2.0) - d * 0.015
		if offside_now(q):
			s -= 4.0
		var through = false
		if q.role in ["ST", "LW", "RW", "CAM"] and gain > 0 and lane and randf() < 0.35:
			through = true
			s += 0.4
		if s > bs:
			bs = s
			best = {"f": q, "score": s, "through": through}
	return best


func _lane_clear(a: Vector3, b: Vector3, opp_side: int) -> bool:
	var ab = b - a
	var l2 = ab.length_squared()
	for o in players[opp_side]:
		var t = clampf((o.position - a).dot(ab) / max(l2, 0.01), 0.0, 1.0)
		if (a + ab * t).distance_to(o.position) < 1.6:
			return false
	return true


func _ai_tackle(f: Footballer, carrier: Footballer) -> void:
	if f.tackle_cd > 0.0:
		return
	var chance = 0.2 + (AI_TACKLE[diff] if not is_human_side(f.team) else 0.0) * 0.6
	if randf() < chance:
		_tackle(f, carrier, false)
	else:
		f.tackle_cd = 0.4


# ------------------------------------------------------------------ AI: keeper
func _gk_ai(g: Footballer, dt: float) -> void:
	var side: int = g.team
	var goal = own_goal(side)
	if ball.owner_p == g:
		g.steer(Vector3.ZERO, dt)
		g.facing = Vector3(dir[side], 0, 0)
		g.position.x = clampf(g.position.x, -HL + 1.0, HL - 1.0)
		g.decide_t -= dt
		if g.decide_t <= 0.0 and not is_human_side(side):
			_gk_distribute(g)
		elif g.decide_t <= -3.0:
			_gk_distribute(g)
		return
	var ball_to_goal = ball.position - goal
	var incoming = ball.owner_p == null and ball.vel.x * -dir[side] > 6.0
	var target: Vector3
	if incoming:
		var line_x = goal.x + dir[side] * 0.6
		var t = (line_x - ball.position.x) / ball.vel.x if abs(ball.vel.x) > 0.1 else 99.0
		var pz = ball.position.z + ball.vel.z * t
		target = Vector3(line_x, 0, clampf(pz, -GOAL_HW - 0.5, GOAL_HW + 0.5))
		if t < 0.6 and abs(pz - g.position.z) > 0.8 and g.dive <= 0.0 and abs(pz) < GOAL_HW + 1.0:
			g.dive = 0.9
			g.dive_side = sign(pz - g.position.z) * -dir[side]
	elif ball.owner_p == null and in_box(ball.position, side) and nearest(side, ball.position, null, false) == g:
		target = _intercept_point(g)
	else:
		var d = clampf(ball_to_goal.length() * 0.1, 0.6, 5.0)
		target = goal + ball_to_goal.normalized() * d
		target.z = clampf(target.z, -GOAL_HW, GOAL_HW)
	var to = target - g.position
	to.y = 0
	var spd = (5.5 + g.dfn * 0.03) * (1.8 if g.dive > 0.0 else 1.0)
	g.steer(to.normalized() * min(spd, to.length() * 4.0) if to.length() > 0.1 else Vector3.ZERO, dt)
	g.face(ball.position - g.position, dt)


func _gk_distribute(g: Footballer) -> void:
	var best = _best_pass(g)
	if best.is_empty():
		var v = Vector3(dir[g.team] * 24.0, 9.0, randf_range(-6, 6))
		ball.kick(v, g, "clear")
		Sound.play("kick", -2.0)
		return
	_do_pass(g, (best["f"] as Footballer).position - g.position, false, best["f"])


# ------------------------------------------------------------------ actions
func _do_pass(f: Footballer, aim: Vector3, through: bool, target: Footballer = null) -> void:
	var side: int = f.team
	aim.y = 0
	if aim.length() < 0.01:
		aim = f.facing
	aim = aim.normalized()
	if target == null:
		var bs = -9.0
		for q in players[side]:
			if q == f or q.sent_off:
				continue
			var v = q.position - f.position
			v.y = 0
			var d = v.length()
			if d < 2.0:
				continue
			var c = v.normalized().dot(aim)
			if c < 0.55:
				continue
			var s = c * 2.0 - d / 45.0
			if s > bs:
				bs = s
				target = q
	var dest: Vector3
	if target:
		dest = target.position + target.vel * 0.45
		if through:
			dest = target.position + Vector3(dir[side], 0, 0) * 7.0 + target.vel * 0.6
			target.has_run = true
		target.expect_ball = true
	else:
		dest = f.position + aim * 16.0
	dest.x = clampf(dest.x, -HL + 0.5, HL - 0.5)
	dest.z = clampf(dest.z, -HW + 0.5, HW - 0.5)
	var vec = dest - f.position
	vec.y = 0
	var d = vec.length()
	var err = (1.0 - f.pas / 100.0) * 0.22 * (AI_ERROR[diff] if not is_human_side(side) else 0.85)
	vec = vec.rotated(Vector3.UP, randf_range(-err, err))
	var v3: Vector3
	if d > 30.0 or (target and not _lane_clear(f.position, dest, 1 - side) and d > 14.0):
		var tt = clampf(d / 19.0, 0.8, 2.6)
		v3 = vec.normalized() * (d / tt) * 0.95
		v3.y = 0.5 * MatchBall.G * tt
	else:
		v3 = vec.normalized() * clampf(5.5 + d * 0.95, 9.0, 27.0)
	offside_set.clear()
	for q in players[side]:
		if q != f and offside_now(q):
			offside_set.append(q)
	last_passer = f
	last_pass_time = clock
	ball.kick(v3, f, "through" if through else "pass")
	Sound.play("kick_soft", -4.0)


func _shoot(f: Footballer, power: float, aim_z: float) -> void:
	var side: int = f.team
	var g = goal_pos(side)
	var dist = f.position.distance_to(g)
	var human = is_human_side(side)
	var tz = clampf(aim_z, -1.0, 1.0) * GOAL_HW * 0.82
	if abs(aim_z) < 0.15:
		tz = -sign(f.position.z + 0.01) * GOAL_HW * 0.55  # far post by default
	var ty = 0.35 + power * 1.55
	var acc = (1.0 - f.sho / 100.0) * 3.4 + dist / 20.0 * 1.0
	acc *= AI_ERROR[diff] if not human else 0.9
	if power > 0.92:
		ty += (power - 0.92) * 12.0
	tz += randf_range(-acc, acc)
	ty += randf_range(-acc * 0.4, acc * 0.5)
	if not stats.has("restarts"):
		stats["restarts"] = {}
	var target = Vector3(g.x, max(0.15, ty), tz)
	var vec = target - ball.position
	var hd = Vector2(vec.x, vec.z).length()
	var spd = 17.0 + power * 13.0 + f.sho * 0.05
	var tt = hd / spd
	var v = Vector3(vec.x, 0, vec.z).normalized() * spd
	v.y = (target.y - ball.position.y) / tt + 0.5 * MatchBall.G * tt
	ball.kick(v, f, "shot")
	stats["shots"][side] += 1
	if abs(tz) < GOAL_HW and target.y < GOAL_H:
		stats["on_target"][side] += 1
	offside_set.clear()
	Sound.play("kick", 0.0)


func _tackle(t: Footballer, c: Footballer, human: bool) -> void:
	t.tackle_cd = 0.7
	var chance = 0.38 + (t.dfn - c.dri) / 110.0
	if not human and not is_human_side(t.team):
		chance += AI_TACKLE[diff]
	if not is_human_side(c.team) and human:
		chance -= AI_TACKLE[diff] * 0.5
	chance = clampf(chance, 0.12, 0.85)
	var from_behind = (t.position - c.position).normalized().dot(c.facing) < -0.4
	if randf() < chance:
		c.stun = 0.55
		ball.kick((t.facing + Vector3(randf_range(-0.4, 0.4), 0, randf_range(-0.4, 0.4))).normalized() * 4.5, t, "tackle")
		t.kick_cd = 0.0
		Sound.play("kick_soft", -6.0)
	else:
		t.stun = 0.45
		var foul_p = 0.14 + (0.3 if from_behind else 0.0) - t.dfn / 600.0
		if randf() < foul_p:
			_foul(t, c, from_behind)


func _foul(t: Footballer, victim: Footballer, from_behind: bool) -> void:
	stats["fouls"][t.team] += 1
	var r = randf()
	if r < (0.05 if from_behind else 0.015):
		_card(t, true)
	elif r < (0.45 if from_behind else 0.2):
		_card(t, false)
	var side: int = victim.team
	if in_box(victim.position, t.team):
		_begin_restart("penalty", side, Vector3(-dir[t.team] * (HL - 11.0), 0, 0))
	else:
		_begin_restart("freekick", side, victim.position)


func _card(f: Footballer, red: bool) -> void:
	if not red:
		f.yellow += 1
		stats["yellow"][f.team] += 1
		_banner("YELLOW CARD", f.pname, Color("#FFD200"))
		if f.yellow >= 2:
			red = true
	if red:
		stats["red"][f.team] += 1
		_banner("RED CARD", f.pname, Color("#E53935"))
		_send_off(f)


func _send_off(f: Footballer) -> void:
	f.sent_off = true
	f.visible = false
	f.position = Vector3(0, -50, 0)
	for h in humans:
		if h["pl"] == f:
			_set_control(h, null)
	players[f.team].erase(f)
	events.append({"type": "red", "side": f.team, "pid": f.pid, "minute": int(clock)})


# ------------------------------------------------------------------ ball rules
func _ball_rules(dt: float) -> void:
	var b = ball.position
	# possession
	if ball.owner_p == null:
		var best: Footballer = null
		var bd = 99.0
		for side in 2:
			for f in players[side]:
				if f.kick_cd > 0.0 or f.stun > 0.0 or f.sent_off:
					continue
				var hd = Vector2(f.position.x - b.x, f.position.z - b.z).length()
				var reach = 1.0
				var height_ok = b.y < 1.0
				if f.is_gk and in_box(f.position, f.team):
					reach = 1.0 + f.dfn / 100.0 * (1.3 if f.dive > 0.0 else 0.6)
					height_ok = b.y < 2.6
				if hd < reach and height_ok and hd < bd:
					bd = hd
					best = f
		if best:
			_touch(best)
		elif b.y > 1.0 and b.y < 2.7:
			_headers()
	else:
		var o = ball.owner_p
		if o.sent_off:
			ball.owner_p = null
	# out of play (a keeper holding the ball is always in play)
	if ball.owner_p and ball.owner_p.is_gk:
		ball.position.x = clampf(ball.position.x, -HL + 0.4, HL - 0.4)
		return
	if abs(b.z) > HW + MatchBall.R:
		var lt = ball.last_touch
		var side = 1 - (lt.team if lt else 0)
		_begin_restart("throw", side, Vector3(clampf(b.x, -HL + 1, HL - 1), 0, sign(b.z) * HW))
		return
	if abs(b.x) > HL + MatchBall.R:
		var end = int(sign(b.x))
		var defending = 0 if dir[0] == -end else 1
		var attacking = 1 - defending
		if abs(b.z) < GOAL_HW and b.y < GOAL_H:
			_goal(attacking)
			return
		# woodwork bounce
		if abs(abs(b.z) - GOAL_HW) < 0.18 and b.y < GOAL_H + 0.1 or (abs(b.y - GOAL_H) < 0.16 and abs(b.z) < GOAL_HW):
			ball.position.x = end * (HL - 0.05)
			ball.vel.x = -ball.vel.x * 0.55
			Sound.play("ooh", -2.0)
			_banner("OFF THE WOODWORK!", "", Color.WHITE)
			return
		var lt2 = ball.last_touch
		if ball.last_kick_type == "shot":
			Sound.play("ooh", -3.0)
		if lt2 and lt2.team == defending:
			stats["corners"][attacking] += 1
			_begin_restart("corner", attacking, Vector3(end * HL, 0, sign(b.z) * HW))
		else:
			_begin_restart("goalkick", defending, Vector3(end * (HL - 5.5), 0, sign(b.z + 0.01) * 4.0))


func _touch(f: Footballer) -> void:
	var prev = ball.last_touch
	var spd = ball.speed()
	# keeper saves
	if f.is_gk and ball.last_kick_type == "shot" and prev and prev.team != f.team:
		var keep = 0.84 + (f.dfn - 70.0) / 60.0 - spd / 105.0 + (AI_KEEP[diff] if not is_human_side(f.team) else 0.0)
		if is_human_side(f.team) and not is_human_side(1 - f.team):
			keep += 0.04
		if randf() > clampf(keep, 0.12, 0.93):
			f.kick_cd = 0.5
			return  # beaten
		Sound.play("ooh", -1.0)
		if spd > 21.0 or randf() < 0.35:
			var out = Vector3(dir[f.team] * randf_range(3, 8), randf_range(2, 5), sign(ball.position.z + randf_range(-1, 1)) * randf_range(6, 12))
			ball.kick(out, f, "parry")
			_banner("GREAT SAVE!", f.pname, Color.WHITE)
			return
		_banner("SAVED", f.pname, Color.WHITE)
	elif spd > 23.0 and randf() > f.dri / 115.0:
		# miscontrol
		ball.kick(ball.vel * -0.25 + Vector3(randf_range(-2, 2), 0.5, randf_range(-2, 2)), f, "deflect")
		return
	# offside
	if offside_set.has(f) and prev and prev.team == f.team and ball.last_kick_type in ["pass", "through", "cross"]:
		stats["offsides"][f.team] += 1
		_banner("OFFSIDE", f.pname, Color.WHITE)
		_begin_restart("freekick", 1 - f.team, f.position)
		return
	offside_set.clear()
	ball.owner_p = f
	ball.last_touch = f
	ball.vel = Vector3.ZERO
	f.expect_ball = false
	f.decide_t = AI_REACT[diff] * 0.5
	if f.is_gk:
		f.decide_t = 1.2
	if poss_team != f.team:
		poss_team = f.team
	for side in 2:
		for q in players[side]:
			q.expect_ball = false


func _headers() -> void:
	var b = ball.position
	for side in 2:
		for f in players[side]:
			if f.is_gk or f.kick_cd > 0.0:
				continue
			if Vector2(f.position.x - b.x, f.position.z - b.z).length() < 0.9:
				var attacking = (b.x * dir[side]) > HL - 22.0
				if attacking and abs(b.z) < 14.0:
					var aim = randf_range(-0.8, 0.8)
					for h in humans:
						if h["pl"] == f:
							aim = h["move"].y
					_shoot(f, 0.55, aim)
				else:
					var v = Vector3(dir[side] * randf_range(10, 16), randf_range(3, 6), randf_range(-6, 6))
					ball.kick(v, f, "clear")
				return


# ------------------------------------------------------------------ goals & periods
func _goal(side: int) -> void:
	score[side] += 1
	var scorer = ball.last_touch
	var own = scorer != null and scorer.team != side
	var assist = ""
	if last_passer and not own and last_passer != scorer and last_passer.team == side and clock - last_pass_time < 0.6:
		assist = last_passer.pid
	events.append({"type": "goal", "side": side, "pid": scorer.pid if scorer and not own else "",
		"own_goal": own, "name": scorer.pname if scorer else "", "assist": assist, "minute": int(ceil(clock))})
	_last_scorer = scorer if scorer and not own else null
	if _last_scorer:
		_last_scorer.celebrate = 3.0
	_goal_side = side
	state = St.GOAL
	state_t = 0.0
	ball.owner_p = null
	ball.vel *= 0.2
	Sound.play("net", 0.0)
	Sound.play("cheer", 2.0 if not is_human_side(1 - side) or is_human_side(side) else -2.0)
	_banner("GOAL!", ("%s %d'" % [scorer.pname, int(ceil(clock))] if scorer and not own else "Own goal") , team_colors[side])


func _end_period() -> void:
	match period:
		1:
			_break("HALF TIME", 2, 90.0)
		2:
			if _needs_extra_time():
				_break("FULL TIME - EXTRA TIME", 3, 105.0)
			else:
				_full_time()
		3:
			_break("EXTRA TIME - HALF TIME", 4, 120.0)
		4:
			if _aggregate()[0] == _aggregate()[1]:
				_penalties()
			else:
				_full_time()


func _aggregate() -> Array:
	var a = [score[0], score[1]]
	if first_leg.size() == 2:
		a[0] += int(first_leg[0])
		a[1] += int(first_leg[1])
	return a


func _needs_extra_time() -> bool:
	if not knockout:
		return false
	var a = _aggregate()
	return a[0] == a[1]


func _break(title: String, next_period: int, next_end: float) -> void:
	state = St.BREAK
	state_t = 0.0
	period = next_period
	period_end = next_end
	ball.owner_p = null
	Sound.play("whistle_long", 0.0)
	if hud:
		hud.show_break(title)


func _start_next_period() -> void:
	if period == 2:
		clock = 45.0
	elif period == 3:
		clock = 90.0
	elif period == 4:
		clock = 105.0
	dir = [-dir[0], -dir[1]]
	if hud:
		hud.hide_break()
	_begin_kickoff(1 if period % 2 == 0 else 0)


func _penalties() -> void:
	state = St.PENS
	pens = Sim.shootout()
	var winner = 0 if pens[0] > pens[1] else 1
	events.append({"type": "pens", "home": pens[0], "away": pens[1]})
	Sound.play("whistle_long", 0.0)
	if hud:
		hud.show_penalties(pens, team_names[winner])
	var tmr = get_tree().create_timer(5.0 / max(1.0, time_scale) if not headless_test else 0.1)
	tmr.timeout.connect(_full_time)


func _full_time() -> void:
	state = St.FULLTIME
	Sound.play("whistle_end", 0.0)
	Sound.crowd_on(false)
	if hud:
		hud.show_full_time()


func result() -> Dictionary:
	var lu = [[], []]
	for side in 2:
		lu[side] = lineup_pids[side].duplicate()
	return {"hg": score[0], "ag": score[1], "et": period >= 3, "pens": pens, "events": events.filter(func(e): return e["type"] == "goal"),
		"lineups": lu, "stats": stats}


func finish() -> void:
	Game.finish_match(result())


# ------------------------------------------------------------------ restarts
func _begin_kickoff(side: int) -> void:
	kickoff_team = side
	_begin_restart("kickoff", side, Vector3.ZERO)


func _begin_restart(kind: String, side: int, pos: Vector3) -> void:
	state = St.KICKOFF if kind == "kickoff" else St.RESTART
	state_t = 0.0
	ball.owner_p = null
	offside_set.clear()
	restart = {"kind": kind, "side": side, "pos": pos, "placed": false, "taker": null, "wait": 0.0}
	if not stats.has("restarts"):
		stats["restarts"] = {}
	stats["restarts"][kind] = int(stats["restarts"].get(kind, 0)) + 1
	if kind in ["freekick", "penalty", "goalkick", "corner"]:
		Sound.play("whistle", -3.0)


func _update_restart(dt: float) -> void:
	var kind: String = restart["kind"]
	var side: int = restart["side"]
	if not restart["placed"]:
		for s in 2:
			for f in players[s]:
				f.steer(Vector3.ZERO, dt)
				f.animate(dt)
		if state_t < (0.2 if headless_test else 0.9):
			return
		_place_for_restart(kind, side, restart["pos"])
		restart["placed"] = true
		state_t = 0.0
		return
	var taker: Footballer = restart["taker"]
	for s in 2:
		for f in players[s]:
			f.steer(Vector3.ZERO, dt)
			f.face(ball.position - f.position, dt)
			f.animate(dt)
	if taker == null:
		return
	taker.face(goal_pos(side) - taker.position if kind in ["penalty", "freekick", "kickoff"] else Vector3(dir[side], 0, -sign(taker.position.z) * 0.6), dt)
	var human_h = {}
	for h in humans:
		if h["side"] == side:
			human_h = h
	if not human_h.is_empty() and kind != "goalkick":
		_set_control(human_h, taker)
		var mv = world_move(human_h["move"])
		if state_t > 0.3:
			if human_h["pass"] or human_h["thru"]:
				_take_restart(taker, kind, side, mv, false)
			elif human_h["shoot_release"] or (human_h["shoot_press"] and kind == "penalty"):
				_take_restart(taker, kind, side, mv, true)
			elif state_t > 8.0:
				_take_restart(taker, kind, side, mv, false)
		return
	if state_t > (0.4 if headless_test else 1.1):
		_take_restart(taker, kind, side, Vector3.ZERO, kind == "penalty" or (kind == "freekick" and taker.position.distance_to(goal_pos(side)) < 27.0 and randf() < 0.6))


func _place_for_restart(kind: String, side: int, pos: Vector3) -> void:
	for s in 2:
		for f in players[s]:
			var p = slot_world(f, 0.0)
			if kind == "kickoff":
				p = Vector3(dir[s] * -(1.0 - f.base.x) * HL * 0.9, 0, f.base.y * dir[s] * HW * 0.8)
				if p.x * dir[s] > -1.0:
					p.x = -dir[s] * 1.5
				if f.is_gk:
					p = own_goal(s) + Vector3(dir[s] * 1.0, 0, 0)
			elif kind == "penalty":
				if f.is_gk and s != side:
					p = own_goal(s) + Vector3(dir[s] * 0.3, 0, 0)
				elif f.is_gk:
					p = own_goal(s) + Vector3(dir[s] * 1.0, 0, 0)
				else:
					p = Vector3(pos.x - dir[side] * randf_range(19, 24), 0, randf_range(-16, 16))
			elif kind == "corner":
				if not f.is_gk and f.role not in ["CB"] or (s == side and f.role == "CB"):
					var box_c = goal_pos(side) - Vector3(dir[side] * 9.0, 0, 0)
					if (s == side and f.role in ["ST", "CB", "CAM", "CM", "LW", "RW"]) or (s != side and f.role in ["CB", "LB", "RB", "CDM", "CM", "ST"]):
						p = box_c + Vector3(randf_range(-4, 4), 0, randf_range(-8, 8))
				if f.is_gk:
					p = own_goal(s) + Vector3(dir[s] * 0.8, 0, 0)
			elif kind == "goalkick":
				if s != side:
					p.x = clampf(p.x, -HL + 20, HL - 20) if abs(p.x - pos.x) < 18 else p.x
			elif kind == "freekick":
				if s != side and p.distance_to(pos) < 9.2:
					p = pos + (p - pos).normalized() * 9.5
			f.position = p
			f.vel = Vector3.ZERO
	# wall
	if kind == "freekick" and pos.distance_to(goal_pos(side)) < 32.0:
		var to_g = (goal_pos(side) - pos).normalized()
		var n = 0
		for f in players[1 - side]:
			if f.is_gk or n >= 3:
				continue
			if f.role in ["CB", "CM", "CDM", "ST"]:
				f.position = pos + to_g * 9.2 + to_g.cross(Vector3.UP) * (n - 1) * 0.8
				n += 1
	# taker
	var taker: Footballer
	if kind == "goalkick":
		taker = gk_of(side)
	elif kind == "kickoff":
		var best: Footballer = null
		for f in players[side]:
			if f.role == "ST" or (best == null and f.role in ["CAM", "CM"]):
				best = f
		taker = best if best else players[side][players[side].size() - 1]
	elif kind == "penalty":
		taker = players[side][0]
		for f in players[side]:
			if not f.is_gk and f.sho > taker.sho:
				taker = f
	else:
		taker = nearest(side, pos)
	var behind = -Vector3(dir[side], 0, 0) * 0.7
	if kind == "throw":
		behind = Vector3(0, 0, sign(pos.z) * 0.6)
	elif kind == "corner":
		behind = Vector3(sign(pos.x) * 0.6, 0, sign(pos.z) * 0.6)
	taker.position = Vector3(pos.x, 0, pos.z) + behind
	ball.position = Vector3(pos.x, MatchBall.R, pos.z)
	ball.vel = Vector3.ZERO
	restart["taker"] = taker
	if kind == "kickoff":
		var mate: Footballer = null
		for f in players[side]:
			if f != taker and not f.is_gk and (mate == null or f.base.x > mate.base.x):
				mate = f
		if mate:
			mate.position = Vector3(-dir[side] * 0.5, 0, 2.5)


func _take_restart(taker: Footballer, kind: String, side: int, aim: Vector3, shoot: bool) -> void:
	state = St.PLAY
	state_t = 0.0
	if kind == "kickoff":
		Sound.play("whistle", -6.0)
	match kind:
		"penalty":
			var az = aim.z if aim.length() > 0.2 else randf_range(-1, 1)
			_shoot(taker, randf_range(0.55, 0.8), az)
		"corner":
			var tgt: Footballer = null
			var bx = -999.0
			for f in players[side]:
				if f != taker and not f.is_gk and in_box(f.position, 1 - side):
					var sc = randf()
					if sc > bx:
						bx = sc
						tgt = f
			if tgt:
				var d = tgt.position - ball.position
				var tt = clampf(d.length() / 20.0, 0.9, 1.8)
				var v = Vector3(d.x, 0, d.z) / tt
				v.y = 0.5 * MatchBall.G * tt + 0.4
				ball.kick(v, taker, "cross")
				last_passer = taker
				last_pass_time = clock
			else:
				_do_pass(taker, aim if aim.length() > 0.2 else Vector3(-sign(taker.position.x), 0, -sign(taker.position.z)), false)
		"freekick":
			if shoot:
				_shoot(taker, 0.75, aim.z if aim.length() > 0.2 else randf_range(-0.9, 0.9))
			else:
				_do_pass(taker, aim if aim.length() > 0.2 else Vector3(dir[side], 0, 0), false)
		"goalkick":
			if randf() < 0.5:
				_do_pass(taker, Vector3(dir[side], 0, randf_range(-1, 1)), false)
			else:
				ball.kick(Vector3(dir[side] * 25.0, 10.0, randf_range(-8, 8)), taker, "clear")
				Sound.play("kick", -3.0)
		"throw":
			_do_pass(taker, aim if aim.length() > 0.2 else Vector3(dir[side], 0, -sign(taker.position.z)), false)
			ball.last_kick_type = "throw"
		_:
			_do_pass(taker, aim if aim.length() > 0.2 else Vector3(-dir[side], 0, randf_range(-0.6, 0.6)), false)
	ball.last_touch = taker


func _banner(title: String, sub: String, col: Color) -> void:
	if hud:
		hud.banner(title, sub, col)


# ------------------------------------------------------------------ camera
func _update_camera(delta: float) -> void:
	var b = ball.position
	if state == St.GOAL and is_instance_valid(_last_scorer):
		b = _last_scorer.position
	var pos: Vector3
	var look: Vector3
	if cam_mode == "topdown":
		pos = Vector3(b.x, 30.0, b.z + 11.0)
		look = Vector3(b.x, 0, b.z)
		cam.fov = 46
	else:
		pos = Vector3(clampf(b.x * 0.9, -44, 44), 15.5, 33.0 + b.z * 0.35)
		look = Vector3(clampf(b.x * 0.96, -48, 48), 0, b.z * 0.7 + 1.0)
		cam.fov = 38
	cam.position = cam.position.lerp(pos, clampf(delta * 3.2, 0.0, 1.0))
	_cam_look = _cam_look.lerp(look, clampf(delta * 4.0, 0.0, 1.0))
	cam.look_at(_cam_look)


var _sub_checks := {}


func _ai_subs() -> void:
	for side in 2:
		if is_human_side(side):
			continue
		for minute in [60, 70, 78]:
			var key = "%d_%d" % [side, minute]
			if clock >= minute and not _sub_checks.has(key) and not ball.owner_p:
				_sub_checks[key] = true
				var tired: Footballer = null
				for f in players[side]:
					if not f.is_gk and (tired == null or f.stamina < tired.stamina):
						tired = f
				if tired == null:
					continue
				for pid in bench[side]:
					var p = Game.player(pid)
					var fit: Array = Game.ROLE_FIT.get(tired.role, [])
					if fit.has(p["pos"]):
						if substitute(side, tired, pid):
							_banner("SUBSTITUTION", "%s on, %s off" % [p["s"], tired.pname], team_colors[side])
						break


var _cam_look := Vector3.ZERO


func set_camera_mode(m: String) -> void:
	cam_mode = m


func substitute(side: int, out_f: Footballer, in_pid: String) -> bool:
	if subs_used[side] >= 5 or not bench[side].has(in_pid):
		return false
	var data = Game.player(in_pid)
	var f = Footballer.new()
	add_child(f)
	var kits = [Game.team(team_ids[side])[cfg["home_kit"] if side == 0 else cfg["away_kit"]], gk_kits[side]]
	f.setup(in_pid, data, side, kits[0], kits[1], {"role": out_f.role, "x": out_f.base.x, "y": out_f.base.y})
	f.position = out_f.position
	var idx: int = players[side].find(out_f)
	players[side][idx] = f
	for h in humans:
		if h["pl"] == out_f:
			_set_control(h, f)
	if ball.owner_p == out_f:
		ball.owner_p = f
	if _last_scorer == out_f:
		_last_scorer = null
	if last_passer == out_f:
		last_passer = null
	if ball.last_touch == out_f:
		ball.last_touch = f
	offside_set.erase(out_f)
	out_f.queue_free()
	bench[side].erase(in_pid)
	lineup_pids[side].append(in_pid)
	subs_used[side] += 1
	return true
