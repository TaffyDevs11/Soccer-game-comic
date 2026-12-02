extends Control
## On-screen controls for phones and tablets.
##   Buttons mode : floating joystick (left) + PASS / SHOOT / THROUGH / SPRINT / SWITCH buttons (right)
##   Gestures mode: floating joystick (left); right half: tap = pass, swipe = shoot (length = power),
##                  double-tap = through ball, press-and-hold = sprint.

var mode := "buttons"
var joy_id := -1
var joy_origin := Vector2.ZERO
var joy_pos := Vector2.ZERO
var move := Vector2.ZERO
var held := {}                  # button name -> touch index
var buttons := {}               # name -> Rect2 (local)
var gest_id := -1
var gest_start := Vector2.ZERO
var gest_t := 0.0
var last_tap_t := -10.0
var pulse := {}                 # one-frame presses from gestures
var swipe_power := 0.0
var swipe_shot := false
var _t := 0.0

const JOY_R := 90.0


func _ready() -> void:
	mode = Game.settings["controls"]
	set_anchors_preset(Control.PRESET_FULL_RECT)
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	resized.connect(_layout)
	_layout()


func _layout() -> void:
	var s = get_viewport_rect().size
	var r = 64.0
	buttons = {
		"shoot": Rect2(s.x - 170, s.y - 170, r * 2.2, r * 2.2),
		"pass": Rect2(s.x - 320, s.y - 140, r * 1.9, r * 1.9),
		"through": Rect2(s.x - 300, s.y - 290, r * 1.7, r * 1.7),
		"sprint": Rect2(s.x - 160, s.y - 320, r * 1.7, r * 1.7),
	}
	if mode == "gestures":
		buttons = {"sprint": Rect2(s.x - 150, s.y - 330, r * 1.6, r * 1.6)}


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func state() -> Dictionary:
	var d = {"move": move, "pass": held.has("pass") or pulse.has("pass"), "shoot": held.has("shoot") or pulse.has("shoot"),
		"through": held.has("through") or pulse.has("through"), "sprint": held.has("sprint") or gest_t > 0.45 and gest_id >= 0,
		"switch": held.has("switch") or pulse.has("switch"), "swipe_shot": swipe_shot, "swipe_power": swipe_power}
	pulse.clear()
	swipe_shot = false
	return d


func _input(event: InputEvent) -> void:
	var s = get_viewport_rect().size
	if event is InputEventScreenTouch:
		var e = event as InputEventScreenTouch
		if e.pressed:
			for k in buttons.keys():
				if (buttons[k] as Rect2).grow(12).has_point(e.position):
					held[k] = e.index
					if bool(Game.settings["vibration"]):
						Input.vibrate_handheld(15)
					return
			if e.position.x < s.x * 0.45 and joy_id < 0:
				joy_id = e.index
				joy_origin = e.position
				joy_pos = e.position
			elif mode == "gestures" and gest_id < 0:
				gest_id = e.index
				gest_start = e.position
				gest_t = 0.0
		else:
			for k in held.keys():
				if held[k] == e.index:
					held.erase(k)
			if e.index == joy_id:
				joy_id = -1
				move = Vector2.ZERO
			if e.index == gest_id:
				var dv = e.position - gest_start
				if dv.length() > 60.0:
					swipe_shot = true
					swipe_power = clampf(dv.length() / 420.0, 0.35, 1.0)
					move = Vector2(move.x, clampf(dv.normalized().y, -1, 1)) if joy_id < 0 else move
				elif gest_t < 0.35:
					if _t - last_tap_t < 0.3:
						pulse["through"] = true
					else:
						pulse["pass"] = true
						pulse["switch"] = true
					last_tap_t = _t
				gest_id = -1
	elif event is InputEventScreenDrag:
		var d = event as InputEventScreenDrag
		if d.index == joy_id:
			joy_pos = d.position
			var v = joy_pos - joy_origin
			if v.length() > JOY_R:
				joy_origin = joy_pos - v.normalized() * JOY_R
				v = joy_pos - joy_origin
			move = v / JOY_R
			if move.length() < 0.15:
				move = Vector2.ZERO


func _physics_process(delta: float) -> void:
	if gest_id >= 0:
		gest_t += delta


func _draw() -> void:
	var f = UI.font("displayxb")
	if joy_id >= 0:
		draw_circle(joy_origin, JOY_R, Color(1, 1, 1, 0.12))
		draw_arc(joy_origin, JOY_R, 0, TAU, 40, Color(1, 1, 1, 0.4), 3.0)
		draw_circle(joy_origin + move * JOY_R, 38, Color(1, 1, 1, 0.45))
	else:
		var s = get_viewport_rect().size
		draw_arc(Vector2(170, s.y - 170), JOY_R, 0, TAU, 40, Color(1, 1, 1, 0.15), 2.0)
	var defending = _defending()
	var labels = {"shoot": "TACKLE" if defending else "SHOOT", "pass": "SWITCH" if defending else "PASS",
		"through": "PRESS" if defending else "THROUGH", "sprint": "SPRINT", "switch": "SWITCH"}
	for k in buttons.keys():
		var r: Rect2 = buttons[k]
		var c = r.get_center()
		var rad = r.size.x / 2
		var col = Color(0.91, 0.73, 0.14, 0.75) if k == "shoot" else Color(1, 1, 1, 0.22)
		if held.has(k):
			col = col.lightened(0.3)
			col.a = 0.9
		draw_circle(c, rad, col)
		draw_arc(c, rad, 0, TAU, 40, Color(0, 0, 0, 0.35), 2.0)
		var txt: String = labels[k]
		draw_string(f, c + Vector2(-rad, 7), txt, HORIZONTAL_ALIGNMENT_CENTER, rad * 2, 18 if txt.length() < 7 else 15, Color(0.03, 0.05, 0.13) if k == "shoot" else Color.WHITE)
	if mode == "gestures":
		var s2 = get_viewport_rect().size
		draw_string(UI.font("semibold"), Vector2(s2.x * 0.55, s2.y - 30), "tap = pass · swipe = shoot · double-tap = through", HORIZONTAL_ALIGNMENT_LEFT, -1, 14, Color(1, 1, 1, 0.55))


func _defending() -> bool:
	var m = get_parent().get("match_node") as Node
	if m == null or m.humans.is_empty():
		return false
	var c: Footballer = m.ball.owner_p
	return c == null or c.team != m.humans[0]["side"]
