extends CanvasLayer
## In-match HUD: score bug, clock, banners, radar, shot power, pause menu,
## substitutions, half-time and full-time panels.

var match_node: Node
var score_lbl: Label
var clock_lbl: Label
var name_l: Label
var name_r: Label
var banner_box: PanelContainer
var banner_title: Label
var banner_sub: Label
var banner_t := 0.0
var radar: Control
var power_bar: ProgressBar
var pause_layer: Control
var overlay: Control
var player_lbl: Label


func _ready() -> void:
	layer = 5
	process_mode = Node.PROCESS_MODE_ALWAYS
	var root = Control.new()
	root.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(root)
	# --- score bug
	var bug = HBoxContainer.new()
	bug.position = Vector2(24, 18)
	bug.add_theme_constant_override("separation", 0)
	root.add_child(bug)
	var m: Node = match_node
	name_l = _chip(bug, Game.team(m.team_ids[0])["short"], m.team_colors[0])
	var sc = PanelContainer.new()
	sc.add_theme_stylebox_override("panel", UI.box(Color("#F4F4F4"), 0, Color(0, 0, 0, 0), 0, 14))
	score_lbl = UI.label("0 - 0", 26, UI.NAVY_D, "display", HORIZONTAL_ALIGNMENT_CENTER)
	score_lbl.custom_minimum_size = Vector2(88, 40)
	sc.add_child(score_lbl)
	bug.add_child(sc)
	name_r = _chip(bug, Game.team(m.team_ids[1])["short"], m.team_colors[1])
	var ck = PanelContainer.new()
	ck.add_theme_stylebox_override("panel", UI.box(UI.GOLD, 0, Color(0, 0, 0, 0), 0, 12))
	clock_lbl = UI.label("00:00", 22, UI.NAVY_D, "display", HORIZONTAL_ALIGNMENT_CENTER)
	clock_lbl.custom_minimum_size = Vector2(84, 40)
	ck.add_child(clock_lbl)
	bug.add_child(ck)
	var comp = UI.label(str(m.cfg.get("comp_name", "Friendly")).to_upper(), 13, UI.WHITE, "bold")
	comp.position = Vector2(26, 84)
	root.add_child(comp)
	# --- banner
	banner_box = PanelContainer.new()
	banner_box.add_theme_stylebox_override("panel", UI.box(Color(0.03, 0.05, 0.13, 0.9), 6, UI.GOLD, 0, 26))
	banner_box.set_anchors_preset(Control.PRESET_CENTER_TOP)
	banner_box.position = Vector2(-220, 90)
	banner_box.custom_minimum_size = Vector2(440, 0)
	var bv = VBoxContainer.new()
	banner_title = UI.label("GOAL!", 46, UI.WHITE, "display", HORIZONTAL_ALIGNMENT_CENTER)
	banner_sub = UI.label("", 20, UI.GOLD, "bold", HORIZONTAL_ALIGNMENT_CENTER)
	bv.add_child(banner_title)
	bv.add_child(banner_sub)
	banner_box.add_child(bv)
	banner_box.visible = false
	root.add_child(banner_box)
	# --- radar
	radar = Control.new()
	radar.custom_minimum_size = Vector2(210, 136)
	radar.size = Vector2(210, 136)
	radar.set_anchors_preset(Control.PRESET_CENTER_BOTTOM)
	radar.position = Vector2(-105, -150)
	radar.mouse_filter = Control.MOUSE_FILTER_IGNORE
	radar.draw.connect(_draw_radar)
	radar.visible = bool(Game.settings["radar"])
	root.add_child(radar)
	player_lbl = UI.label("", 18, UI.WHITE, "bold", HORIZONTAL_ALIGNMENT_CENTER)
	player_lbl.set_anchors_preset(Control.PRESET_CENTER_BOTTOM)
	player_lbl.position = Vector2(-150, -180)
	player_lbl.custom_minimum_size = Vector2(300, 24)
	root.add_child(player_lbl)
	power_bar = ProgressBar.new()
	power_bar.show_percentage = false
	power_bar.custom_minimum_size = Vector2(220, 12)
	power_bar.set_anchors_preset(Control.PRESET_CENTER_BOTTOM)
	power_bar.position = Vector2(-110, -196)
	power_bar.add_theme_stylebox_override("background", UI.box(Color(0, 0, 0, 0.5), 6))
	power_bar.add_theme_stylebox_override("fill", UI.box(UI.GOLD, 6))
	power_bar.max_value = 1.0
	power_bar.visible = false
	root.add_child(power_bar)
	# --- pause button
	var pb = UI.button("II", toggle_pause, 22)
	pb.set_anchors_preset(Control.PRESET_TOP_RIGHT)
	pb.position = Vector2(-84, 18)
	pb.custom_minimum_size = Vector2(60, 52)
	root.add_child(pb)
	overlay = Control.new()
	overlay.set_anchors_preset(Control.PRESET_FULL_RECT)
	overlay.mouse_filter = Control.MOUSE_FILTER_IGNORE
	root.add_child(overlay)


func _chip(parent: Node, text: String, col: Color) -> Label:
	var p = PanelContainer.new()
	p.add_theme_stylebox_override("panel", UI.box(col, 0, Color(0, 0, 0, 0), 0, 14))
	var l = UI.label(text, 22, Color.BLACK if col.get_luminance() > 0.55 else Color.WHITE, "display", HORIZONTAL_ALIGNMENT_CENTER)
	l.custom_minimum_size = Vector2(72, 40)
	p.add_child(l)
	parent.add_child(p)
	return l


func _process(delta: float) -> void:
	var m: Node = match_node
	score_lbl.text = "%d - %d" % [m.score[0], m.score[1]]
	var mins = int(m.clock)
	var secs = int((m.clock - mins) * 60.0)
	clock_lbl.text = "%02d:%02d" % [mins, secs]
	if banner_t > 0.0:
		banner_t -= delta
		if banner_t <= 0.0:
			banner_box.visible = false
	radar.queue_redraw()
	var label = ""
	var pw = 0.0
	for h in m.humans:
		var pl: Footballer = h["pl"]
		if pl:
			label = "%d  %s" % [pl.number, pl.pname.to_upper()]
		pw = max(pw, m.shot_power(h["side"]))
	player_lbl.text = label
	power_bar.visible = pw > 0.02
	power_bar.value = pw
	if Input.is_action_just_pressed("ui_cancel") or Input.is_key_pressed(KEY_ESCAPE) and not _esc_down:
		toggle_pause()
	_esc_down = Input.is_key_pressed(KEY_ESCAPE)


var _esc_down := false


func banner(title: String, sub: String, col: Color) -> void:
	banner_title.text = title
	banner_sub.text = sub
	banner_box.add_theme_stylebox_override("panel", UI.box(Color(0.03, 0.05, 0.13, 0.92), 6, col, 3, 26))
	banner_box.visible = true
	banner_t = 2.6


func _draw_radar() -> void:
	var m: Node = match_node
	var r = Rect2(Vector2.ZERO, radar.size)
	radar.draw_rect(r, Color(0.07, 0.3, 0.12, 0.62))
	radar.draw_rect(r, Color(1, 1, 1, 0.5), false, 1.5)
	radar.draw_line(Vector2(r.size.x / 2, 0), Vector2(r.size.x / 2, r.size.y), Color(1, 1, 1, 0.4), 1.0)
	var to = func(p: Vector3) -> Vector2:
		return Vector2((p.x + 52.5) / 105.0 * r.size.x, (p.z + 34.0) / 68.0 * r.size.y)
	for side in 2:
		for f in m.players[side]:
			var c: Color = m.team_colors[side]
			if f.human >= 0:
				radar.draw_circle(to.call(f.position), 6.0, Color("#FFD200") if f.human == 0 else Color("#39C7FF"))
			radar.draw_circle(to.call(f.position), 4.0, c)
			radar.draw_arc(to.call(f.position), 4.0, 0, TAU, 12, Color(0, 0, 0, 0.7), 1.0)
	radar.draw_circle(to.call(m.ball.position), 3.0, Color.WHITE)


# ------------------------------------------------------------------ overlays
func _clear_overlay() -> void:
	for c in overlay.get_children():
		c.queue_free()


func _center_panel(w := 560.0) -> VBoxContainer:
	_clear_overlay()
	var dim = ColorRect.new()
	dim.color = Color(0, 0, 0, 0.55)
	dim.set_anchors_preset(Control.PRESET_FULL_RECT)
	overlay.add_child(dim)
	var cc = CenterContainer.new()
	cc.set_anchors_preset(Control.PRESET_FULL_RECT)
	overlay.add_child(cc)
	var p = UI.panel()
	p.custom_minimum_size = Vector2(w, 0)
	cc.add_child(p)
	var v = VBoxContainer.new()
	v.add_theme_constant_override("separation", 10)
	p.add_child(v)
	return v


func toggle_pause() -> void:
	var m: Node = match_node
	if m.state == m.St.FULLTIME:
		return
	m.paused = not m.paused
	if m.paused:
		_show_pause()
	else:
		_clear_overlay()


func _show_pause() -> void:
	var m: Node = match_node
	var v = _center_panel(480)
	v.add_child(UI.label("PAUSED", 40, UI.WHITE, "display", HORIZONTAL_ALIGNMENT_CENTER))
	v.add_child(UI.label("%s  %d - %d  %s" % [m.team_names[0], m.score[0], m.score[1], m.team_names[1]], 18, UI.GOLD, "bold", HORIZONTAL_ALIGNMENT_CENTER))
	v.add_child(UI.button("RESUME", toggle_pause, 22, true))
	v.add_child(UI.button("CAMERA: " + ("TOP-DOWN" if m.cam_mode == "topdown" else "BROADCAST"), func():
		m.set_camera_mode("broadcast" if m.cam_mode == "topdown" else "topdown")
		_show_pause(), 20))
	if m.humans.size() > 0:
		v.add_child(UI.button("SUBSTITUTIONS", func(): _show_subs(m.humans[0]["side"]), 20))
	v.add_child(UI.button("RADAR: " + ("ON" if radar.visible else "OFF"), func():
		radar.visible = not radar.visible
		_show_pause(), 20))
	v.add_child(UI.label("Keyboard: WASD move · J pass · L through · K shoot (hold) · Shift sprint · Space switch/tackle", 12, UI.MUTED, "regular", HORIZONTAL_ALIGNMENT_CENTER))
	v.add_child(UI.button("QUIT MATCH", _confirm_quit, 18))


func _confirm_quit() -> void:
	var v = _center_panel(460)
	v.add_child(UI.label("Quit this match?", 28, UI.WHITE, "display", HORIZONTAL_ALIGNMENT_CENTER))
	var msg = "In a tournament the match will be simulated instead." if str(match_node.cfg.get("fixture_id", "")) != "" else "The result will not be saved."
	v.add_child(UI.label(msg, 15, UI.MUTED, "regular", HORIZONTAL_ALIGNMENT_CENTER))
	v.add_child(UI.button("YES, QUIT", func():
		get_tree().paused = false
		var r: Dictionary = match_node.result()
		r["abandoned"] = true
		Game.finish_match(r), 20, true))
	v.add_child(UI.button("NO, KEEP PLAYING", _show_pause, 20))


var _sub_out: Footballer = null


func _show_subs(side: int) -> void:
	var m: Node = match_node
	var v = _center_panel(760)
	v.add_child(UI.label("SUBSTITUTIONS  (%d of 5 used)" % m.subs_used[side], 28, UI.WHITE, "display"))
	v.add_child(UI.label("Pick a player coming off, then a player from the bench.", 14, UI.MUTED, "regular"))
	var h = HBoxContainer.new()
	h.add_theme_constant_override("separation", 20)
	v.add_child(h)
	var on_pitch = VBoxContainer.new()
	var bench_v = VBoxContainer.new()
	on_pitch.custom_minimum_size = Vector2(340, 0)
	bench_v.custom_minimum_size = Vector2(340, 0)
	h.add_child(on_pitch)
	h.add_child(bench_v)
	on_pitch.add_child(UI.label("ON THE PITCH", 14, UI.GOLD, "bold"))
	for f in m.players[side]:
		var txt = "%s  %s  %d  · stamina %d%%" % [f.role, f.pname, f.ovr, int(f.stamina * 100)]
		var b = UI.button(txt, func():
			_sub_out = f
			_show_subs(side), 14, f == _sub_out)
		on_pitch.add_child(b)
	bench_v.add_child(UI.label("BENCH", 14, UI.GOLD, "bold"))
	for pid in m.bench[side]:
		var p = Game.player(pid)
		var b2 = UI.button("%s  %s  %d" % [p["pos"], p["s"], p["ovr"]], func():
			if _sub_out and m.substitute(side, _sub_out, pid):
				_sub_out = null
			_show_subs(side), 14)
		b2.disabled = _sub_out == null or m.subs_used[side] >= 5
		bench_v.add_child(b2)
	v.add_child(UI.button("BACK", _show_pause, 18))


func show_break(title: String) -> void:
	var m: Node = match_node
	var v = _center_panel(560)
	v.add_child(UI.label(title, 34, UI.WHITE, "display", HORIZONTAL_ALIGNMENT_CENTER))
	v.add_child(UI.label("%s  %d - %d  %s" % [m.team_names[0], m.score[0], m.score[1], m.team_names[1]], 22, UI.GOLD, "bold", HORIZONTAL_ALIGNMENT_CENTER))
	_stats_rows(v)


func hide_break() -> void:
	_clear_overlay()


func show_penalties(pens: Array, winner: String) -> void:
	var m: Node = match_node
	var v = _center_panel(560)
	v.add_child(UI.label("PENALTY SHOOT-OUT", 32, UI.WHITE, "display", HORIZONTAL_ALIGNMENT_CENTER))
	v.add_child(UI.label("%s  %d - %d  %s" % [m.team_names[0], pens[0], pens[1], m.team_names[1]], 24, UI.GOLD, "bold", HORIZONTAL_ALIGNMENT_CENTER))
	v.add_child(UI.label("%s win on penalties" % winner, 18, UI.WHITE, "semibold", HORIZONTAL_ALIGNMENT_CENTER))


func show_full_time() -> void:
	var m: Node = match_node
	var v = _center_panel(640)
	v.add_child(UI.label("FULL TIME", 40, UI.WHITE, "display", HORIZONTAL_ALIGNMENT_CENTER))
	var line = "%s  %d - %d  %s" % [m.team_names[0], m.score[0], m.score[1], m.team_names[1]]
	if m.period >= 3:
		line += "  (a.e.t.)"
	v.add_child(UI.label(line, 24, UI.GOLD, "bold", HORIZONTAL_ALIGNMENT_CENTER))
	if not m.pens.is_empty():
		v.add_child(UI.label("Penalties %d - %d" % [m.pens[0], m.pens[1]], 18, UI.WHITE, "semibold", HORIZONTAL_ALIGNMENT_CENTER))
	var goals = ""
	for e in m.events:
		if e["type"] == "goal":
			goals += "%d'  %s%s (%s)\n" % [e["minute"], e["name"], " (og)" if e.get("own_goal", false) else "", Game.team(m.team_ids[e["side"]])["short"]]
	if goals != "":
		v.add_child(UI.label(goals.strip_edges(), 15, UI.WHITE, "regular", HORIZONTAL_ALIGNMENT_CENTER))
	_stats_rows(v)
	v.add_child(UI.button("CONTINUE", m.finish, 24, true))


func _stats_rows(v: VBoxContainer) -> void:
	var m: Node = match_node
	var st: Dictionary = m.stats
	var tot: float = max(0.01, st["poss"][0] + st["poss"][1])
	var rows = [["Possession", "%d%%" % int(st["poss"][0] / tot * 100), "%d%%" % int(st["poss"][1] / tot * 100)],
		["Shots", str(st["shots"][0]), str(st["shots"][1])], ["On target", str(st["on_target"][0]), str(st["on_target"][1])],
		["Corners", str(st["corners"][0]), str(st["corners"][1])], ["Fouls", str(st["fouls"][0]), str(st["fouls"][1])],
		["Offsides", str(st["offsides"][0]), str(st["offsides"][1])], ["Cards", "%d / %d" % [st["yellow"][0], st["red"][0]], "%d / %d" % [st["yellow"][1], st["red"][1]]]]
	var g = GridContainer.new()
	g.columns = 3
	g.add_theme_constant_override("h_separation", 30)
	for r in rows:
		g.add_child(UI.label(r[1], 17, UI.WHITE, "bold", HORIZONTAL_ALIGNMENT_RIGHT))
		g.add_child(UI.label(r[0], 15, UI.MUTED, "semibold", HORIZONTAL_ALIGNMENT_CENTER))
		g.add_child(UI.label(r[2], 17, UI.WHITE, "bold", HORIZONTAL_ALIGNMENT_LEFT))
	for c in g.get_children():
		c.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	v.add_child(g)
