class_name UI
extends RefCounted
## Shared look: colours, fonts, panels and menu buttons.

const NAVY := Color("#0E1A3D")
const NAVY_D := Color("#070D22")
const GOLD := Color("#E8B923")
const GREEN := Color("#1F7A3A")
const RED := Color("#C8102E")
const WHITE := Color("#FFFFFF")
const MUTED := Color("#9AA6C4")
const PANEL := Color(0.05, 0.09, 0.2, 0.86)

static var _fonts := {}


static func font(kind := "regular") -> Font:
	if _fonts.has(kind):
		return _fonts[kind]
	var file: String = {"regular": "Inter-Regular", "semibold": "Inter-SemiBold", "bold": "Inter-Bold",
		"display": "InterDisplay-Black", "displayxb": "InterDisplay-ExtraBold"}[kind]
	var f: FontFile = load("res://assets/fonts/%s.ttf" % file)
	_fonts[kind] = f
	return f


static func label(text: String, size := 18, color := WHITE, kind := "semibold", align := HORIZONTAL_ALIGNMENT_LEFT) -> Label:
	var l = Label.new()
	l.text = text
	l.add_theme_font_override("font", font(kind))
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", color)
	l.horizontal_alignment = align
	l.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	return l


static func box(bg: Color, radius := 10, border := Color(0, 0, 0, 0), bw := 0, pad := 12) -> StyleBoxFlat:
	var s = StyleBoxFlat.new()
	s.bg_color = bg
	s.set_corner_radius_all(radius)
	s.border_color = border
	s.set_border_width_all(bw)
	s.content_margin_left = pad
	s.content_margin_right = pad
	s.content_margin_top = pad * 0.6
	s.content_margin_bottom = pad * 0.6
	return s


static func panel(bg := PANEL, radius := 14) -> PanelContainer:
	var p = PanelContainer.new()
	p.add_theme_stylebox_override("panel", box(bg, radius, Color(1, 1, 1, 0.08), 1, 16))
	return p


static func style_button(b: Button, size := 20, primary := false) -> void:
	b.add_theme_font_override("font", font("displayxb"))
	b.add_theme_font_size_override("font_size", size)
	var base = Color(0.1, 0.16, 0.34, 0.92) if not primary else GOLD
	var txt = WHITE if not primary else NAVY_D
	b.add_theme_stylebox_override("normal", box(base, 8, Color(1, 1, 1, 0.08), 1, 18))
	b.add_theme_stylebox_override("hover", box(base.lightened(0.12), 8, GOLD, 2, 18))
	b.add_theme_stylebox_override("focus", box(base.lightened(0.12), 8, GOLD, 2, 18))
	b.add_theme_stylebox_override("pressed", box(GOLD.darkened(0.1), 8, GOLD, 2, 18))
	b.add_theme_stylebox_override("disabled", box(Color(0.1, 0.12, 0.2, 0.6), 8, Color(1, 1, 1, 0.04), 1, 18))
	b.add_theme_color_override("font_color", txt)
	b.add_theme_color_override("font_hover_color", txt)
	b.add_theme_color_override("font_focus_color", txt)
	b.add_theme_color_override("font_pressed_color", NAVY_D)
	b.add_theme_color_override("font_disabled_color", Color(1, 1, 1, 0.35))


static func button(text: String, cb: Callable, size := 20, primary := false) -> Button:
	var b = Button.new()
	b.text = text
	style_button(b, size, primary)
	b.focus_mode = Control.FOCUS_ALL
	b.pressed.connect(func():
		Sound.ui("ui_select")
		cb.call())
	b.mouse_entered.connect(func(): Sound.ui("ui_move"))
	return b


## The big left-hand menu tile (late-2000s football-game style).
static func tile(title: String, sub: String, cb: Callable, locked := false) -> Button:
	var b = Button.new()
	b.custom_minimum_size = Vector2(420, 62)
	b.alignment = HORIZONTAL_ALIGNMENT_LEFT
	b.text = ""
	var normal = box(Color(0.08, 0.13, 0.3, 0.88), 6, Color(1, 1, 1, 0.06), 1, 22)
	normal.border_width_left = 6
	normal.border_color = Color(1, 1, 1, 0.06)
	var hover = box(Color(0.12, 0.2, 0.42, 0.95), 6, GOLD, 0, 22)
	hover.border_width_left = 10
	hover.border_color = GOLD
	b.add_theme_stylebox_override("normal", normal)
	b.add_theme_stylebox_override("hover", hover)
	b.add_theme_stylebox_override("focus", hover)
	b.add_theme_stylebox_override("pressed", hover)
	b.add_theme_stylebox_override("disabled", normal)
	var v = VBoxContainer.new()
	v.mouse_filter = Control.MOUSE_FILTER_IGNORE
	v.set_anchors_preset(Control.PRESET_FULL_RECT)
	v.offset_left = 26
	v.offset_top = 4
	v.add_theme_constant_override("separation", 0)
	var t = label(title + ("   · LOCKED" if locked else ""), 24, WHITE if not locked else Color(1, 1, 1, 0.45), "display")
	t.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var s = label(sub, 14, MUTED if not locked else Color(1, 1, 1, 0.3), "semibold")
	s.mouse_filter = Control.MOUSE_FILTER_IGNORE
	v.add_child(t)
	v.add_child(s)
	b.add_child(v)
	b.pressed.connect(func():
		Sound.ui("ui_select" if not locked else "ui_back")
		cb.call())
	b.mouse_entered.connect(func(): Sound.ui("ui_move"))
	b.focus_entered.connect(func(): Sound.ui("ui_move"))
	return b


static func tex(path: String) -> Texture2D:
	if path == "" or not ResourceLoader.exists(path):
		return null
	return load(path)


static func image(path: String, size: Vector2) -> TextureRect:
	var r = TextureRect.new()
	r.texture = tex(path)
	r.custom_minimum_size = size
	r.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	r.stretch_mode = TextureRect.STRETCH_KEEP_ASPECT_CENTERED
	r.mouse_filter = Control.MOUSE_FILTER_IGNORE
	return r


## Crest for a club, or a flag-style swatch for a nation.
static func crest(team_id: String, size := 96.0) -> Control:
	var t = Game.team(team_id)
	if t["crest"] != "":
		return image(t["crest"], Vector2(size, size))
	var c = Control.new()
	c.custom_minimum_size = Vector2(size, size)
	c.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var home: Array = t["home"]
	c.draw.connect(func():
		var r = Rect2(Vector2(size * 0.1, size * 0.18), Vector2(size * 0.8, size * 0.64))
		c.draw_rect(r, Color(home[1]))
		c.draw_rect(Rect2(r.position + Vector2(0, r.size.y * 0.66), Vector2(r.size.x, r.size.y * 0.34)), Color(home[2]))
		c.draw_rect(r, Color(0, 0, 0, 0.6), false, 3.0)
		c.draw_string(font("display"), r.position + Vector2(0, r.size.y * 0.55), t["short"], HORIZONTAL_ALIGNMENT_CENTER, r.size.x, int(size * 0.22), Color(home[3]) if Color(home[3]) != Color(home[1]) else Color.BLACK))
	return c


static func stars(rating: float) -> String:
	var n = clampi(int(round((rating - 60.0) / 6.0)), 1, 5)
	return "★".repeat(n) + "☆".repeat(5 - n)
