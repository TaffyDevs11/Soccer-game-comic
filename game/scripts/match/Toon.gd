class_name Toon
extends RefCounted
## Comic-ink materials: flat two-tone cel shading with halftone dots in the shadow
## band and an inverted-hull black outline. Works on the GL Compatibility renderer.

const TOON_SHADER := """
shader_type spatial;
render_mode unshaded, cull_back;
uniform vec4 albedo : source_color = vec4(1.0);
uniform sampler2D tex : source_color, filter_linear_mipmap, repeat_enable;
uniform bool use_tex = false;
uniform vec2 uv_scale = vec2(1.0, 1.0);
uniform vec3 light_dir = vec3(-0.45, -1.0, -0.35);
uniform float shade = 0.64;
uniform bool halftone = true;
void fragment() {
	vec4 c = albedo;
	if (use_tex) { c *= texture(tex, UV * uv_scale); }
	vec3 l = normalize((VIEW_MATRIX * vec4(-light_dir, 0.0)).xyz);
	float ndl = dot(NORMAL, l);
	float lit = ndl > 0.12 ? 1.0 : shade;
	if (halftone && ndl <= 0.12) {
		vec2 g = mod(FRAGCOORD.xy, 5.0) - 2.5;
		if (length(g) < 1.15) { lit *= 0.82; }
	}
	ALBEDO = c.rgb * lit;
}
"""

const OUTLINE_SHADER := """
shader_type spatial;
render_mode unshaded, cull_front;
uniform float width = 0.022;
uniform vec4 color : source_color = vec4(0.04, 0.04, 0.06, 1.0);
void vertex() { VERTEX += NORMAL * width; }
void fragment() { ALBEDO = color.rgb; }
"""

const FLAT_SHADER := """
shader_type spatial;
render_mode unshaded, cull_disabled;
uniform vec4 albedo : source_color = vec4(1.0);
uniform sampler2D tex : source_color, filter_linear_mipmap, repeat_enable;
uniform bool use_tex = false;
uniform vec2 uv_scale = vec2(1.0, 1.0);
void fragment() {
	vec4 c = albedo;
	if (use_tex) { c *= texture(tex, UV * uv_scale); }
	ALBEDO = c.rgb;
	ALPHA = c.a;
}
"""

static var _toon: Shader
static var _outline: Shader
static var _flat: Shader
static var _cache := {}
static var outlines_enabled := true


static func _init_shaders() -> void:
	if _toon == null:
		_toon = Shader.new()
		_toon.code = TOON_SHADER
		_outline = Shader.new()
		_outline.code = OUTLINE_SHADER
		_flat = Shader.new()
		_flat.code = FLAT_SHADER


static func mat(color: Color, outline := true, width := 0.022) -> ShaderMaterial:
	_init_shaders()
	var key := "%s|%s|%.3f" % [color.to_html(), outline and outlines_enabled, width]
	if _cache.has(key):
		return _cache[key]
	var m := ShaderMaterial.new()
	m.shader = _toon
	m.set_shader_parameter("albedo", color)
	if outline and outlines_enabled:
		var o := ShaderMaterial.new()
		o.shader = _outline
		o.set_shader_parameter("width", width)
		m.next_pass = o
	_cache[key] = m
	return m


static func tex_mat(t: Texture2D, color := Color.WHITE, outline := false, uv := Vector2.ONE, halftone := true) -> ShaderMaterial:
	_init_shaders()
	var m := ShaderMaterial.new()
	m.shader = _toon
	m.set_shader_parameter("albedo", color)
	m.set_shader_parameter("tex", t)
	m.set_shader_parameter("use_tex", true)
	m.set_shader_parameter("uv_scale", uv)
	m.set_shader_parameter("halftone", halftone)
	if outline and outlines_enabled:
		var o := ShaderMaterial.new()
		o.shader = _outline
		m.next_pass = o
	return m


static func flat(color: Color, t: Texture2D = null, uv := Vector2.ONE) -> ShaderMaterial:
	_init_shaders()
	var m := ShaderMaterial.new()
	m.shader = _flat
	m.set_shader_parameter("albedo", color)
	if t:
		m.set_shader_parameter("tex", t)
		m.set_shader_parameter("use_tex", true)
		m.set_shader_parameter("uv_scale", uv)
	if color.a < 1.0 or t != null:
		m.render_priority = 1
	return m


## Shirt texture for a kit: [pattern, base, trim, shorts]. Capsule UVs wrap u around the body.
static func kit_texture(kit: Array) -> ImageTexture:
	var key := "kit|" + str(kit)
	if _cache.has(key):
		return _cache[key]
	var W := 64
	var H := 64
	var img := Image.create(W, H, false, Image.FORMAT_RGB8)
	var base := Color(kit[1])
	var trim := Color(kit[2])
	var pat: String = kit[0]
	for y in H:
		for x in W:
			var c := base
			var u := float(x) / W
			var v := float(y) / H
			match pat:
				"stripes":
					if int(u * 12.0) % 2 == 1: c = trim
				"pinstripe":
					if fmod(u * 16.0, 1.0) < 0.12: c = trim
				"hoops":
					if int(v * 10.0) % 2 == 1 and v > 0.2 and v < 0.85: c = trim
				"band":
					if v > 0.36 and v < 0.48: c = trim
				"halves":
					if u > 0.25 and u < 0.75: c = trim
				"sash":
					if abs(fmod(u * 2.0 + v * 1.2, 1.0) - 0.5) < 0.09 and v > 0.18 and v < 0.85: c = trim
				"chevron":
					var dv: float = v - 0.35 - abs(fmod(u * 2.0, 1.0) - 0.5) * 0.35
					if dv > 0.0 and dv < 0.08: c = trim
				"quarters":
					if (u > 0.5) != (v > 0.5): c = trim
			if v < 0.12 or v > 0.9:
				c = c.lerp(trim, 0.0 if pat == "plain" and v > 0.9 else 0.0)
			img.set_pixel(x, y, c)
	# collar band
	for x in W:
		for y in range(0, 4):
			img.set_pixel(x, y, trim)
	var t := ImageTexture.create_from_image(img)
	_cache[key] = t
	return t
