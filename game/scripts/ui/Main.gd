extends Control
## Front end: main menu, Kick-Off, Tournaments (setup + hub), Settings, locked Full Edition modes.
## Layout follows the classic football-game front end: big tiles on the left, a live
## preview panel on the right, a "Now Playing" music banner along the bottom.

var bg: TextureRect
var title_lbl: Label
var sub_lbl: Label
var body: Control
var now_box: PanelContainer
var now_lbl: Label
var now_t := 0.0
var toast_box: PanelContainer
var toast_lbl: Label
var toast_t := 0.0
var screen := ""
var back_cb: Callable

# kick-off state
var ko_cat := [0, 0]
var ko_idx := [0, 1]
var ko_control := 0
var ko_kit := ["home", "away"]

# tournament setup state
var tsel_comp := ""
var tsel_parts: Array = []
var tsel_team := 0
var tsel_mode := "full"
var hub_view := "table"

const CATS := [["Super Lions League", 1], ["Elephants League", 2], ["Eagles League", 3], ["Buffalo League", 4],
	["Rhino League", 5], ["National Teams", 0]]


func _ready() -> void:
	set_anchors_preset(Control.PRESET_FULL_RECT)
	bg = TextureRect.new()
	bg.texture = load("res://assets/tex/menu_bg.jpg")
	bg.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	bg.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_COVERED
	bg.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(bg)
	# header
	var logo = UI.image("res://assets/art/logo/kings_of_the_pitch_dark.png", Vector2(150, 100))
	logo.position = Vector2(28, 10)
	add_child(logo)
	title_lbl = UI.label("", 44, UI.WHITE, "display")
	title_lbl.position = Vector2(200, 22)
	add_child(title_lbl)
	sub_lbl = UI.label("", 16, UI.GOLD, "bold")
	sub_lbl.position = Vector2(204, 76)
	add_child(sub_lbl)
	var ed = UI.label("LITE EDITION · FREE TEST BUILD", 13, UI.MUTED, "bold", HORIZONTAL_ALIGNMENT_RIGHT)
	ed.set_anchors_preset(Control.PRESET_TOP_RIGHT)
	ed.position = Vector2(-360, 28)
	ed.custom_minimum_size = Vector2(330, 20)
	add_child(ed)
	var gold_line = ColorRect.new()
	gold_line.color = UI.GOLD
	gold_line.position = Vector2(200, 106)
	gold_line.size = Vector2(240, 4)
	add_child(gold_line)
	body = Control.new()
	body.set_anchors_preset(Control.PRESET_FULL_RECT)
	body.offset_top = 124
	body.offset_bottom = -56
	body.offset_left = 28
	body.offset_right = -28
	add_child(body)
	# footer: now playing + hints
	now_box = PanelContainer.new()
	now_box.add_theme_stylebox_override("panel", UI.box(Color(0.03, 0.05, 0.13, 0.85), 4, UI.GOLD, 0, 14))
	now_box.set_anchors_preset(Control.PRESET_BOTTOM_LEFT)
	now_box.position = Vector2(0, -46)
	now_lbl = UI.label("", 14, UI.WHITE, "semibold")
	now_box.add_child(now_lbl)
	add_child(now_box)
	var hint = UI.label("ENTER / A  select      ESC / B  back", 13, UI.MUTED, "bold", HORIZONTAL_ALIGNMENT_RIGHT)
	hint.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
	hint.position = Vector2(-430, -40)
	hint.custom_minimum_size = Vector2(400, 24)
	add_child(hint)
	toast_box = PanelContainer.new()
	toast_box.add_theme_stylebox_override("panel", UI.box(UI.GOLD, 8, Color(0, 0, 0, 0), 0, 18))
	toast_box.set_anchors_preset(Control.PRESET_CENTER_TOP)
	toast_box.position = Vector2(-260, 14)
	toast_box.custom_minimum_size = Vector2(520, 0)
	toast_lbl = UI.label("", 17, UI.NAVY_D, "bold", HORIZONTAL_ALIGNMENT_CENTER)
	toast_lbl.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	toast_box.add_child(toast_lbl)
	toast_box.visible = false
	add_child(toast_box)
	Sound.now_playing.connect(_on_now_playing)
	Sound.crowd_on(false)
	Sound.play_music()
	if Sound.current_title != "":
		_on_now_playing(Sound.current_title, Sound.current_artist)
	_route_after_match()


func _route_after_match() -> void:
	if Game.match_result.is_empty():
		show_main()
		return
	var r = Game.match_result
	Game.match_result = {}
	if Game.return_screen == "hub" and not Game.tournament.is_empty():
		var T = Game.tournament
		var fid: String = Game.match_config.get("fixture_id", "")
		var f = Tournament.find_fixture(T, fid)
		if r.get("abandoned", false):
			var s = Sim.play(f["home"], f["away"], f.get("venue", "") != "", Tournament.is_knockout_decider(T, f), Tournament.first_leg_for(T, f))
			Tournament.record_result(T, fid, s, false)
			toast("Match simulated: %s %d - %d %s" % [Game.team(f["home"])["short"], s["hg"], s["ag"], Game.team(f["away"])["short"]])
		else:
			Tournament.record_result(T, fid, r, false)
		Tournament.sim_round(T)
		Game.save_tournament()
		show_hub()
	else:
		show_kickoff()
		toast("Full time: %s %d - %d %s" % [Game.team(Game.match_config["home"])["name"], r["hg"], r["ag"], Game.team(Game.match_config["away"])["name"]])


func _process(delta: float) -> void:
	if now_t > 0.0:
		now_t -= delta
		now_box.modulate.a = clampf(now_t, 0.0, 1.0)
	if toast_t > 0.0:
		toast_t -= delta
		if toast_t <= 0.0:
			toast_box.visible = false


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel") and back_cb.is_valid():
		Sound.ui("ui_back")
		back_cb.call()
		get_viewport().set_input_as_handled()


func _on_now_playing(title: String, artist: String) -> void:
	now_lbl.text = "♪  NOW PLAYING   %s  —  %s" % [title, artist]
	now_t = 7.0
	now_box.modulate.a = 1.0


func toast(msg: String) -> void:
	toast_lbl.text = msg
	toast_box.visible = true
	toast_t = 4.0


func _clear(title: String, sub: String, back: Callable) -> void:
	for c in body.get_children():
		c.queue_free()
	title_lbl.text = title
	sub_lbl.text = sub
	back_cb = back


func _two_col(left_w := 440.0) -> Array:
	var h = HBoxContainer.new()
	h.set_anchors_preset(Control.PRESET_FULL_RECT)
	h.add_theme_constant_override("separation", 26)
	body.add_child(h)
	var left = VBoxContainer.new()
	left.custom_minimum_size = Vector2(left_w, 0)
	left.add_theme_constant_override("separation", 7)
	h.add_child(left)
	var right = UI.panel()
	right.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	h.add_child(right)
	return [left, right]


func _preview(panel: Control, img: String, head: String, text: String) -> void:
	for c in panel.get_children():
		c.queue_free()
	var v = VBoxContainer.new()
	v.add_theme_constant_override("separation", 14)
	panel.add_child(v)
	if img != "":
		v.add_child(UI.image(img, Vector2(0, 250)))
	v.add_child(UI.label(head, 30, UI.WHITE, "display"))
	var l = UI.label(text, 17, UI.MUTED, "regular")
	l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	v.add_child(l)


# ================================================================== MAIN
func show_main() -> void:
	screen = "main"
	_clear("MAIN MENU", "KINGS OF THE PITCH · SEASON " + str(Game.db["season"]), Callable())
	var cols = _two_col()
	var left: VBoxContainer = cols[0]
	var right: Control = cols[1]
	var items = [
		["KICK-OFF", "Friendlies - any club or nation", show_kickoff, false,
			"res://assets/art/crests/bgs.png", "Kick-Off", "Pick any of 98 clubs or 43 national teams and play a one-off match. Choose who you control, the kits and the difficulty."],
		["TOURNAMENTS", "Leagues, cups and world competitions", show_tournaments, false,
			"res://assets/art/comps/kgc.png", "Tournaments", "Play the Super Lions League, the Kings Cup, the Association Cup, the World Crown and every other competition. Full or half season - play or simulate any match."],
		["SETTINGS", "Match length, difficulty, camera, controls, audio", show_settings, false,
			"res://assets/art/logo/app_icon.png", "Settings", "Set the match length (4-20 minutes), difficulty, camera, touch controls, graphics quality and volume."],
		["MANAGER MODE", "Full Edition", _locked.bind("Manager Mode"), true,
			"res://assets/art/comps/slL.png", "Manager Mode", "Take charge of a club: transfers, tactics, training and seasons. Unlocks with the Full Edition."],
		["PLAYER MODE", "Full Edition", _locked.bind("Player Mode"), true,
			"res://assets/art/comps/wcr.png", "Player Mode", "Create one player and build a career from the Rhino League to the Golden Nkosi. Unlocks with the Full Edition."],
		["STORY MODE", "Full Edition", _locked.bind("Story Mode"), true,
			"res://assets/art/crests/bgs.png", "Story Mode", "Live the comic: Mandla Khumalo, BG Stars and the Bulawayo derby, narrated by club legend Daniel Kamanga. Unlocks with the Full Edition."],
	]
	if not OS.has_feature("mobile"):
		items.append(["QUIT", "Leave the game", func(): get_tree().quit(), false, "", "Quit", "See you on the pitch."])
	var first: Control = null
	for it in items:
		var t = UI.tile(it[0], it[1], it[2], it[3])
		var img: String = it[4]
		var head: String = it[5]
		var txt: String = it[6]
		t.mouse_entered.connect(func(): _preview(right, img, head, txt))
		t.focus_entered.connect(func(): _preview(right, img, head, txt))
		left.add_child(t)
		if first == null:
			first = t
	_preview(right, items[0][4], items[0][5], items[0][6])
	first.call_deferred("grab_focus")


func _locked(mode: String) -> void:
	toast("%s is part of the Full Edition. It unlocks after the Lite test build is signed off." % mode)


# ================================================================== KICK-OFF
func _cat_teams(cat: int) -> Array:
	var tier: int = CATS[cat][1]
	if tier == 0:
		return Game.all_nation_ids()
	var ids = Game.clubs_in_tier(tier)
	ids.sort_custom(func(a, b): return Game.team_rating(a) > Game.team_rating(b))
	return ids


var _ko_init := false


func show_kickoff() -> void:
	screen = "kickoff"
	if not _ko_init:
		_ko_init = true
		ko_idx = [max(0, _cat_teams(0).find("bgs")), max(0, _cat_teams(0).find("bgu"))]
	_clear("KICK-OFF", "CHOOSE YOUR TEAMS", show_main)
	var root = VBoxContainer.new()
	root.set_anchors_preset(Control.PRESET_FULL_RECT)
	root.add_theme_constant_override("separation", 14)
	body.add_child(root)
	var h = HBoxContainer.new()
	h.add_theme_constant_override("separation", 20)
	h.size_flags_vertical = Control.SIZE_EXPAND_FILL
	root.add_child(h)
	for side in 2:
		h.add_child(_team_card(side))
		if side == 0:
			var mid = VBoxContainer.new()
			mid.custom_minimum_size = Vector2(230, 0)
			mid.alignment = BoxContainer.ALIGNMENT_CENTER
			mid.add_theme_constant_override("separation", 10)
			mid.add_child(UI.label("VS", 54, UI.GOLD, "display", HORIZONTAL_ALIGNMENT_CENTER))
			mid.add_child(UI.label("YOU CONTROL", 14, UI.MUTED, "bold", HORIZONTAL_ALIGNMENT_CENTER))
			var names = ["HOME", "AWAY", "BOTH (1 v 1)", "WATCH"]
			for i in 4:
				var b = UI.button(names[i], func():
					ko_control = i
					show_kickoff(), 16, ko_control == i)
				mid.add_child(b)
			h.add_child(mid)
	var foot = HBoxContainer.new()
	foot.add_theme_constant_override("separation", 14)
	foot.alignment = BoxContainer.ALIGNMENT_END
	root.add_child(foot)
	foot.add_child(UI.label("%d MIN HALVES · %s" % [int(Game.settings["match_minutes"]) / 2, Game.DIFFICULTIES[int(Game.settings["difficulty"])].to_upper()], 16, UI.MUTED, "bold"))
	foot.add_child(UI.button("DIFFICULTY", func():
		Game.settings["difficulty"] = (int(Game.settings["difficulty"]) + 1) % Game.DIFFICULTIES.size()
		Game.save_settings()
		show_kickoff(), 16))
	var play = UI.button("PLAY MATCH  ▶", _start_friendly, 24, true)
	play.custom_minimum_size = Vector2(260, 60)
	foot.add_child(play)
	play.call_deferred("grab_focus")


func _team_card(side: int) -> Control:
	var p = UI.panel()
	p.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	var v = VBoxContainer.new()
	v.add_theme_constant_override("separation", 8)
	p.add_child(v)
	var teams = _cat_teams(ko_cat[side])
	ko_idx[side] = clampi(ko_idx[side], 0, teams.size() - 1)
	var tid: String = teams[ko_idx[side]]
	var t = Game.team(tid)
	v.add_child(UI.label("HOME" if side == 0 else "AWAY", 14, UI.GOLD, "bold", HORIZONTAL_ALIGNMENT_CENTER))
	v.add_child(_arrow_row(CATS[ko_cat[side]][0].to_upper(), func(d):
		ko_cat[side] = posmod(ko_cat[side] + d, CATS.size())
		ko_idx[side] = 0 if side == 0 else 1
		show_kickoff()))
	var crest_c = CenterContainer.new()
	crest_c.add_child(UI.crest(tid, 150))
	v.add_child(crest_c)
	v.add_child(_arrow_row(t["name"].to_upper(), func(d):
		ko_idx[side] = posmod(ko_idx[side] + d, teams.size())
		show_kickoff(), 26))
	v.add_child(UI.label(t["nick"], 15, UI.MUTED, "semibold", HORIZONTAL_ALIGNMENT_CENTER))
	v.add_child(UI.label(UI.stars(Game.team_rating(tid)) + "   %.1f" % Game.team_rating(tid), 20, UI.GOLD, "bold", HORIZONTAL_ALIGNMENT_CENTER))
	var info = "%s\nManager: %s\n%s" % [t["league"], t["manager"]["name"] if t["manager"] is Dictionary else str(t["manager"]), t["stadium"]]
	v.add_child(UI.label(info, 14, UI.WHITE, "regular", HORIZONTAL_ALIGNMENT_CENTER))
	var kit: Array = t[ko_kit[side]]
	var kit_row = HBoxContainer.new()
	kit_row.alignment = BoxContainer.ALIGNMENT_CENTER
	var sw = ColorRect.new()
	sw.color = Color(kit[1])
	sw.custom_minimum_size = Vector2(34, 34)
	var sw2 = ColorRect.new()
	sw2.color = Color(kit[2])
	sw2.custom_minimum_size = Vector2(16, 34)
	kit_row.add_child(sw)
	kit_row.add_child(sw2)
	kit_row.add_child(UI.button("KIT: " + ko_kit[side].to_upper(), func():
		ko_kit[side] = "away" if ko_kit[side] == "home" else "home"
		show_kickoff(), 14))
	v.add_child(kit_row)
	return p


func _arrow_row(text: String, cb: Callable, size := 16) -> HBoxContainer:
	var h = HBoxContainer.new()
	h.alignment = BoxContainer.ALIGNMENT_CENTER
	h.add_theme_constant_override("separation", 8)
	h.add_child(UI.button("◀", func(): cb.call(-1), 16))
	var l = UI.label(text, size, UI.WHITE, "display", HORIZONTAL_ALIGNMENT_CENTER)
	l.custom_minimum_size = Vector2(300, 0)
	l.clip_text = true
	h.add_child(l)
	h.add_child(UI.button("▶", func(): cb.call(1), 16))
	return h


func _start_friendly() -> void:
	var home: String = _cat_teams(ko_cat[0])[ko_idx[0]]
	var away: String = _cat_teams(ko_cat[1])[ko_idx[1]]
	if home == away:
		toast("Pick two different teams.")
		return
	var us = [0, 1, 2, -1][ko_control]
	var cfg = Game.make_match_config(home, away, us, {"comp_name": "Friendly"})
	cfg["home_kit"] = ko_kit[0]
	cfg["away_kit"] = ko_kit[1]
	if Game.color_dist(Color(Game.team(home)[ko_kit[0]][1]), Color(Game.team(away)[ko_kit[1]][1])) < 0.3:
		cfg["away_kit"] = "away" if ko_kit[1] == "home" else "home"
	Game.start_match(cfg, "kickoff")


# ================================================================== TOURNAMENTS
func show_tournaments() -> void:
	screen = "tournaments"
	_clear("TOURNAMENTS", "CHOOSE A COMPETITION", show_main)
	var cols = _two_col(470)
	var left: VBoxContainer = cols[0]
	var right: Control = cols[1]
	if Game.has_saved_tournament() and Game.load_tournament():
		var T = Game.tournament
		var cont = UI.tile("CONTINUE", "%s · %s" % [T["name"], Game.team(T["user_team"])["name"]], func(): show_hub())
		left.add_child(cont)
		cont.call_deferred("grab_focus")
	var scroll = ScrollContainer.new()
	scroll.size_flags_vertical = Control.SIZE_EXPAND_FILL
	scroll.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	left.add_child(scroll)
	var list = VBoxContainer.new()
	list.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	list.add_theme_constant_override("separation", 6)
	scroll.add_child(list)
	var group = ""
	var first: Button = null
	for c in Tournament.catalogue():
		if c[3] != group:
			group = c[3]
			list.add_child(UI.label(group.to_upper(), 13, UI.GOLD, "bold"))
		var id: String = c[0]
		var b = UI.button(c[1], func(): _tournament_setup(id), 18)
		b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		var comp: Dictionary = Game.comps.get(id, {})
		var fmt: String = comp.get("format", "")
		var img = "res://assets/art/comps/%s.png" % id
		var nm: String = c[1]
		b.focus_entered.connect(func(): _preview(right, img, nm, fmt))
		b.mouse_entered.connect(func(): _preview(right, img, nm, fmt))
		list.add_child(b)
		if first == null:
			first = b
	_preview(right, "res://assets/art/comps/slL.png", "Super Lions League", Game.comps["slL"]["format"])
	if not Game.has_saved_tournament():
		first.call_deferred("grab_focus")


func _tournament_setup(comp_id: String) -> void:
	if tsel_comp != comp_id:
		tsel_comp = comp_id
		tsel_parts = Tournament.participants(comp_id)
		tsel_parts.sort_custom(func(a, b): return Game.team_rating(a) > Game.team_rating(b))
		tsel_team = max(0, tsel_parts.find("bgs"))
		if tsel_parts.has("N:ZIM"):
			tsel_team = tsel_parts.find("N:ZIM")
	var comp: Dictionary = Game.comps.get(comp_id, {"name": comp_id, "format": ""})
	_clear(comp["name"].to_upper(), "CHOOSE YOUR TEAM", show_tournaments)
	var cols = _two_col(470)
	var left: VBoxContainer = cols[0]
	var right: Control = cols[1]
	left.add_child(UI.image("res://assets/art/comps/%s.png" % comp_id, Vector2(0, 220)))
	var f = UI.label(comp.get("format", ""), 14, UI.MUTED, "regular")
	f.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	left.add_child(f)
	left.add_child(UI.label("SEASON LENGTH", 13, UI.GOLD, "bold"))
	var mh = HBoxContainer.new()
	mh.add_child(UI.button("FULL (home & away)", func():
		tsel_mode = "full"
		_tournament_setup(comp_id), 15, tsel_mode == "full"))
	mh.add_child(UI.button("HALF (single legs)", func():
		tsel_mode = "half"
		_tournament_setup(comp_id), 15, tsel_mode == "half"))
	left.add_child(mh)
	var start = UI.button("START TOURNAMENT  ▶", func(): _start_tournament(comp_id), 22, true)
	left.add_child(start)
	# team picker grid
	var v = VBoxContainer.new()
	right.add_child(v)
	var tid: String = tsel_parts[tsel_team]
	var t = Game.team(tid)
	var top = HBoxContainer.new()
	top.add_theme_constant_override("separation", 18)
	top.add_child(UI.crest(tid, 120))
	var tv = VBoxContainer.new()
	tv.add_child(UI.label(t["name"].to_upper(), 30, UI.WHITE, "display"))
	tv.add_child(UI.label("%s · %s" % [t["nick"], t["league"]], 15, UI.MUTED, "semibold"))
	tv.add_child(UI.label(UI.stars(Game.team_rating(tid)) + "  %.1f" % Game.team_rating(tid), 18, UI.GOLD, "bold"))
	top.add_child(tv)
	v.add_child(top)
	v.add_child(UI.label("%d TEAMS TAKE PART - PICK YOURS" % tsel_parts.size(), 13, UI.GOLD, "bold"))
	var sc = ScrollContainer.new()
	sc.size_flags_vertical = Control.SIZE_EXPAND_FILL
	sc.custom_minimum_size = Vector2(0, 330)
	v.add_child(sc)
	var grid = GridContainer.new()
	grid.columns = 3
	grid.add_theme_constant_override("h_separation", 6)
	grid.add_theme_constant_override("v_separation", 6)
	sc.add_child(grid)
	for i in tsel_parts.size():
		var id: String = tsel_parts[i]
		var b = UI.button(Game.team(id)["name"], func():
			tsel_team = i
			_tournament_setup(comp_id), 13, i == tsel_team)
		b.custom_minimum_size = Vector2(230, 36)
		b.clip_text = true
		grid.add_child(b)
	start.call_deferred("grab_focus")


func _start_tournament(comp_id: String) -> void:
	Game.tournament = Tournament.build(comp_id, tsel_mode, tsel_parts[tsel_team], tsel_parts)
	Game.save_tournament()
	hub_view = "table"
	show_hub()


# ================================================================== HUB
func show_hub() -> void:
	screen = "hub"
	var T = Game.tournament
	if T.is_empty():
		show_tournaments()
		return
	var user: String = T["user_team"]
	_clear(str(T["name"]).to_upper(), (Tournament.round_title(T) if not T["finished"] else "TOURNAMENT COMPLETE").to_upper(), show_tournaments)
	var cols = _two_col(430)
	var left: VBoxContainer = cols[0]
	var right: Control = cols[1]
	if T["finished"]:
		_hub_finished(left, T)
	else:
		var f = Tournament.next_user_fixture(T)
		var card = UI.panel(Color(0.08, 0.13, 0.3, 0.92))
		var cv = VBoxContainer.new()
		cv.add_theme_constant_override("separation", 6)
		card.add_child(cv)
		left.add_child(card)
		if not f.is_empty():
			cv.add_child(UI.label("NEXT MATCH", 13, UI.GOLD, "bold", HORIZONTAL_ALIGNMENT_CENTER))
			var row = HBoxContainer.new()
			row.alignment = BoxContainer.ALIGNMENT_CENTER
			row.add_theme_constant_override("separation", 16)
			row.add_child(UI.crest(f["home"], 84))
			row.add_child(UI.label("VS", 28, UI.GOLD, "display"))
			row.add_child(UI.crest(f["away"], 84))
			cv.add_child(row)
			cv.add_child(UI.label("%s  v  %s" % [Game.team(f["home"])["name"], Game.team(f["away"])["name"]], 17, UI.WHITE, "bold", HORIZONTAL_ALIGNMENT_CENTER))
			var venue: String = f.get("venue", "")
			cv.add_child(UI.label(venue if venue != "" else Game.team(f["home"])["stadium"], 13, UI.MUTED, "semibold", HORIZONTAL_ALIGNMENT_CENTER))
			var fl = Tournament.first_leg_for(T, f)
			if fl.size() == 2:
				cv.add_child(UI.label("First leg: %s %d - %d %s" % [Game.team(f["away"])["short"], fl[1], fl[0], Game.team(f["home"])["short"]], 13, UI.GOLD, "semibold", HORIZONTAL_ALIGNMENT_CENTER))
			var play = UI.button("PLAY MATCH  ▶", func(): _play_fixture(f), 22, true)
			left.add_child(play)
			play.call_deferred("grab_focus")
			left.add_child(UI.button("SIMULATE MATCH", func():
				Tournament.sim_round(T)
				Game.save_tournament()
				show_hub(), 18))
		else:
			var msg = "%s are not playing this round." % Game.team(user)["name"]
			if not Tournament.user_alive(T):
				msg = "%s are out (%s). You can watch the rest unfold." % [Game.team(user)["name"], T["elim"].get(user, "")]
			var ml = UI.label(msg, 16, UI.WHITE, "semibold", HORIZONTAL_ALIGNMENT_CENTER)
			ml.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
			cv.add_child(ml)
			var sr = UI.button("SIMULATE ROUND  ▶", func():
				Tournament.sim_round(T)
				Game.save_tournament()
				show_hub(), 20, true)
			left.add_child(sr)
			sr.call_deferred("grab_focus")
		left.add_child(UI.button("SIMULATE TO THE END", func():
			Tournament.sim_to_end(T)
			Game.save_tournament()
			show_hub(), 16))
	var views = HBoxContainer.new()
	for vw in [["table", "TABLES"], ["fixtures", "FIXTURES"], ["scorers", "SCORERS"]]:
		var key: String = vw[0]
		views.add_child(UI.button(vw[1], func():
			hub_view = key
			show_hub(), 14, hub_view == key))
	left.add_child(views)
	left.add_child(UI.button("SAVE & EXIT", show_main, 15))
	left.add_child(UI.button("ABANDON TOURNAMENT", func():
		Game.tournament = {}
		Game.save_tournament()
		show_tournaments(), 13))
	_hub_view(right, T)


func _play_fixture(f: Dictionary) -> void:
	var T = Game.tournament
	var user: String = T["user_team"]
	var venue: String = f.get("venue", "")
	var cfg = Game.make_match_config(f["home"], f["away"], 0 if f["home"] == user else 1, {
		"comp_name": T["name"], "comp_id": T["id"], "fixture_id": f["id"],
		"knockout": Tournament.is_knockout_decider(T, f), "first_leg": Tournament.first_leg_for(T, f),
		"stadium": venue if venue not in ["", "Neutral ground"] else Game.team(f["home"])["stadium"]})
	Game.start_match(cfg, "hub")


func _hub_view(panel: Control, T: Dictionary) -> void:
	var sc = ScrollContainer.new()
	sc.horizontal_scroll_mode = ScrollContainer.SCROLL_MODE_DISABLED
	panel.add_child(sc)
	var v = VBoxContainer.new()
	v.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	v.add_theme_constant_override("separation", 6)
	sc.add_child(v)
	var st = Tournament.current_stage(T)
	match hub_view:
		"table":
			var shown = false
			for stg in T["stages"]:
				if stg["type"] in ["league", "groups", "swiss"]:
					for gi in (stg["groups"] as Array).size():
						v.add_child(UI.label(str(stg["group_names"][gi]).to_upper(), 16, UI.GOLD, "bold"))
						v.add_child(_table(Tournament.standings(stg, gi), T["user_team"]))
						shown = true
				elif stg["type"] == "ko":
					v.add_child(UI.label(str(stg["name"]).to_upper(), 16, UI.GOLD, "bold"))
					_ko_list(v, stg, T)
					shown = true
			if not shown:
				v.add_child(UI.label("No table yet.", 16, UI.MUTED))
		"fixtures":
			var r = Tournament.current_round(T)
			var rounds = {}
			for f in st["fixtures"]:
				rounds[int(f["round"])] = true
			var keys = rounds.keys()
			keys.sort()
			for rk in keys:
				if r >= 0 and (rk < r - 1 or rk > r + 1):
					continue
				v.add_child(UI.label(("THIS ROUND" if rk == r else ("PREVIOUS ROUND" if rk < r else "NEXT ROUND")), 14, UI.GOLD, "bold"))
				for f in st["fixtures"]:
					if int(f["round"]) == rk:
						v.add_child(_fixture_row(f, T["user_team"]))
			if r < 0:
				for f in st["fixtures"].slice(max(0, st["fixtures"].size() - 12)):
					v.add_child(_fixture_row(f, T["user_team"]))
		"scorers":
			v.add_child(UI.label("TOP SCORERS", 16, UI.GOLD, "bold"))
			var S: Dictionary = T["stats"]
			for pid in Tournament.top_scorers(T, 15):
				var p = Game.player(pid)
				v.add_child(UI.label("%2d   %s  (%s)   %d assists" % [S[pid]["g"], p["n"], Game.team(S[pid]["team"])["short"], S[pid]["a"]], 15, UI.WHITE, "semibold"))
			if Tournament.top_scorers(T, 1).is_empty():
				v.add_child(UI.label("No goals yet.", 15, UI.MUTED))


func _table(rows: Array, user: String) -> GridContainer:
	var g = GridContainer.new()
	g.columns = 9
	g.add_theme_constant_override("h_separation", 14)
	for h in ["#", "TEAM", "P", "W", "D", "L", "GF", "GA", "PTS"]:
		g.add_child(UI.label(h, 12, UI.MUTED, "bold"))
	for i in rows.size():
		var r: Dictionary = rows[i]
		var col = UI.GOLD if r["team"] == user else UI.WHITE
		g.add_child(UI.label(str(i + 1), 14, col, "bold"))
		var nm = UI.label(Game.team(r["team"])["name"], 14, col, "semibold")
		nm.custom_minimum_size = Vector2(230, 0)
		nm.clip_text = true
		g.add_child(nm)
		for k in ["p", "w", "d", "l", "gf", "ga", "pts"]:
			g.add_child(UI.label(str(r[k]), 14, col, "bold" if k == "pts" else "regular"))
	return g


func _ko_list(v: VBoxContainer, stg: Dictionary, T: Dictionary) -> void:
	var by_round = {}
	for tid in stg["ties"].keys():
		var tie: Dictionary = stg["ties"][tid]
		var r = int(tie["round"])
		if not by_round.has(r):
			by_round[r] = []
		by_round[r].append(tie)
	var ks = by_round.keys()
	ks.sort()
	for r in ks:
		v.add_child(UI.label(str(stg["round_names"].get(str(r), "")), 13, UI.MUTED, "bold"))
		for tie in by_round[r]:
			var w: String = tie["winner"]
			var txt = "%s  v  %s" % [Game.team(tie["a"])["name"], Game.team(tie["b"])["name"]]
			if w != "":
				txt += "   →  " + Game.team(w)["short"]
			var col = UI.GOLD if T["user_team"] in [tie["a"], tie["b"]] else UI.WHITE
			v.add_child(UI.label(txt, 14, col, "semibold"))


func _fixture_row(f: Dictionary, user: String) -> Label:
	var h: String = Game.team(f["home"])["name"]
	var a: String = Game.team(f["away"])["name"]
	var mid = "v"
	if f["played"]:
		mid = "%d - %d" % [f["hg"], f["ag"]]
		if f.get("et", false):
			mid += " aet"
		if not (f["pens"] as Array).is_empty():
			mid += " (%d-%d p)" % [f["pens"][0], f["pens"][1]]
	var col = UI.GOLD if user in [f["home"], f["away"]] else UI.WHITE
	return UI.label("%s   %s   %s" % [h, mid, a], 14, col, "semibold")


func _hub_finished(left: VBoxContainer, T: Dictionary) -> void:
	var card = UI.panel(Color(0.08, 0.13, 0.3, 0.92))
	var cv = VBoxContainer.new()
	card.add_child(cv)
	left.add_child(card)
	var champ: String = T["champion"]
	if champ != "":
		cv.add_child(UI.label("CHAMPIONS", 14, UI.GOLD, "bold", HORIZONTAL_ALIGNMENT_CENTER))
		var c = CenterContainer.new()
		c.add_child(UI.crest(champ, 110))
		cv.add_child(c)
		cv.add_child(UI.label(Game.team(champ)["name"].to_upper(), 26, UI.WHITE, "display", HORIZONTAL_ALIGNMENT_CENTER))
		if champ == T["user_team"]:
			cv.add_child(UI.label("YOU ARE KINGS OF THE PITCH!", 16, UI.GOLD, "bold", HORIZONTAL_ALIGNMENT_CENTER))
	if not (T["qualified"] as Array).is_empty():
		cv.add_child(UI.label("QUALIFIED FOR THE WORLD CROWN", 14, UI.GOLD, "bold", HORIZONTAL_ALIGNMENT_CENTER))
		var names = []
		for q in T["qualified"]:
			names.append(Game.team(q)["name"])
		var ql = UI.label(", ".join(names), 15, UI.WHITE, "semibold", HORIZONTAL_ALIGNMENT_CENTER)
		ql.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		cv.add_child(ql)
	var aw: Dictionary = T["awards"]
	var lines = []
	var lab = {"player": "Player of the Tournament", "scorer": "Top Scorer", "assist": "Playmaker Award (assists)", "glove": "Golden Glove"}
	var S: Dictionary = T["stats"]
	for k in ["player", "scorer", "assist", "glove"]:
		if aw.has(k):
			var pid: String = aw[k]
			var extra = ""
			if k == "scorer":
				extra = " - %d goals" % S[pid]["g"]
			elif k == "assist":
				extra = " - %d assists" % S[pid]["a"]
			elif k == "glove":
				extra = " - %d clean sheets" % S[pid]["cs"]
			lines.append("%s: %s (%s)%s" % [lab[k], Game.player(pid)["n"], Game.team(S[pid]["team"])["short"], extra])
	if aw.has("manager"):
		var m = aw["manager"]
		lines.append("Manager of the Tournament: %s" % (m["name"] if m is Dictionary else str(m)))
	if aw.has("team"):
		var xi = []
		for pid in aw["team"]:
			xi.append(Game.player(pid)["s"])
		lines.append("Team of the Tournament: " + ", ".join(xi))
	var al = UI.label("\n".join(lines), 14, UI.WHITE, "regular")
	al.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	cv.add_child(al)
	left.add_child(UI.button("NEW TOURNAMENT", func():
		Game.tournament = {}
		Game.save_tournament()
		show_tournaments(), 18, true))


# ================================================================== SETTINGS
func show_settings() -> void:
	screen = "settings"
	_clear("SETTINGS", "GAME · CONTROLS · AUDIO", show_main)
	var sc = ScrollContainer.new()
	sc.set_anchors_preset(Control.PRESET_FULL_RECT)
	body.add_child(sc)
	var g = GridContainer.new()
	g.columns = 2
	g.add_theme_constant_override("h_separation", 30)
	g.add_theme_constant_override("v_separation", 10)
	sc.add_child(g)
	var s = Game.settings
	_opt(g, "Match length", "%d minutes" % int(s["match_minutes"]), func(d): s["match_minutes"] = clampi(int(s["match_minutes"]) + d, 4, 20))
	_opt(g, "Difficulty", Game.DIFFICULTIES[int(s["difficulty"])], func(d): s["difficulty"] = posmod(int(s["difficulty"]) + d, 5))
	_opt(g, "Camera", "Broadcast" if s["camera"] == "broadcast" else "Top-down", func(_d): s["camera"] = "topdown" if s["camera"] == "broadcast" else "broadcast")
	_opt(g, "Touch controls", "Buttons" if s["controls"] == "buttons" else "Gestures", func(_d): s["controls"] = "gestures" if s["controls"] == "buttons" else "buttons")
	_opt(g, "Graphics quality", Game.QUALITY[int(s["quality"])], func(d): s["quality"] = posmod(int(s["quality"]) + d, 3))
	_opt(g, "Radar", "On" if s["radar"] else "Off", func(_d): s["radar"] = not s["radar"])
	_opt(g, "Player names", "On" if s["player_names"] else "Off", func(_d): s["player_names"] = not s["player_names"])
	_opt(g, "Vibration", "On" if s["vibration"] else "Off", func(_d): s["vibration"] = not s["vibration"])
	_opt(g, "Touch controls on PC", "On" if s["touch_on_desktop"] else "Off", func(_d): s["touch_on_desktop"] = not s["touch_on_desktop"])
	_opt(g, "Music volume", "%d%%" % int(round(float(s["music_vol"]) * 100)), func(d): s["music_vol"] = clampf(float(s["music_vol"]) + d * 0.1, 0.0, 1.0))
	_opt(g, "Effects volume", "%d%%" % int(round(float(s["sfx_vol"]) * 100)), func(d): s["sfx_vol"] = clampf(float(s["sfx_vol"]) + d * 0.1, 0.0, 1.0))
	_opt(g, "Crowd volume", "%d%%" % int(round(float(s["crowd_vol"]) * 100)), func(d): s["crowd_vol"] = clampf(float(s["crowd_vol"]) + d * 0.1, 0.0, 1.0))
	g.add_child(UI.label("Next music track", 18, UI.WHITE, "semibold"))
	g.add_child(UI.button("SKIP  ▶▶", func(): Sound.next_track(), 16))
	var help = UI.label("PC: WASD move · J pass · L through ball · K shoot (hold for power) · Shift sprint · Space switch / tackle.\nGamepad: A pass · Y through · B shoot · RT sprint · LB / X switch.  Player 2: arrow keys + , . / + Ctrl.", 13, UI.MUTED, "regular")
	help.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	help.custom_minimum_size = Vector2(560, 0)
	g.add_child(help)


func _opt(g: GridContainer, name: String, value: String, change: Callable) -> void:
	g.add_child(UI.label(name, 18, UI.WHITE, "semibold"))
	var h = HBoxContainer.new()
	h.add_theme_constant_override("separation", 8)
	h.add_child(UI.button("◀", func():
		change.call(-1)
		Game.save_settings()
		show_settings(), 16))
	var l = UI.label(value, 18, UI.GOLD, "bold", HORIZONTAL_ALIGNMENT_CENTER)
	l.custom_minimum_size = Vector2(220, 0)
	h.add_child(l)
	h.add_child(UI.button("▶", func():
		change.call(1)
		Game.save_settings()
		show_settings(), 16))
	g.add_child(h)
