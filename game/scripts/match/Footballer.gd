class_name Footballer
extends Node3D
## One player on the pitch: data, movement and the procedural cel-shaded body.

var pid := ""
var pname := ""
var number := 0
var role := "CM"
var pos_code := "CM"
var team := 0
var is_gk := false
var base := Vector2.ZERO          # formation slot (x 0..1 forward, y -1..1 across)
var pac := 70.0
var sho := 60.0
var pas := 60.0
var dri := 60.0
var dfn := 60.0
var phy := 60.0
var ovr := 60

var vel := Vector3.ZERO
var facing := Vector3(1, 0, 0)
var stamina := 1.0
var yellow := 0
var sent_off := false
var human := -1                   # -1 AI, 0 = player 1, 1 = player 2
var stun := 0.0                   # can't act (after losing a tackle)
var kick_cd := 0.0                # can't touch the ball right after kicking it
var tackle_cd := 0.0
var decide_t := 0.0
var expect_ball := false
var run_target := Vector3.ZERO
var has_run := false
var dive := 0.0                   # keeper dive timer
var dive_side := 0.0
var celebrate := 0.0
var speed_mul := 1.0
var minutes_played := 0.0

# visuals
var rig: Node3D
var leg_l: Node3D
var leg_r: Node3D
var arm_l: Node3D
var arm_r: Node3D
var marker: Label3D
var name_tag: Label3D
var phase := 0.0
var kick_anim := 0.0
var _shadow: MeshInstance3D

static var shadow_tex: Texture2D


func setup(p_pid: String, data: Dictionary, p_team: int, kit: Array, gk_kit: Array, slot: Dictionary) -> void:
	pid = p_pid
	pname = data["s"]
	number = int(data["no"])
	pos_code = data["pos"]
	role = slot["role"]
	is_gk = role == "GK"
	team = p_team
	base = Vector2(float(slot["x"]), float(slot["y"]))
	var a: Array = data["a"]
	pac = a[0]; sho = a[1]; pas = a[2]; dri = a[3]; dfn = a[4]; phy = a[5]
	ovr = int(data["ovr"])
	_build_body(data, gk_kit if is_gk else kit)


func max_speed(sprint: bool) -> float:
	var s = 4.6 + pac / 100.0 * 2.9
	if sprint:
		s *= 1.28
	s *= lerpf(0.82, 1.0, stamina)
	return s * speed_mul


func steer(target_vel: Vector3, dt: float) -> void:
	target_vel.y = 0
	var accel = 14.0 + phy * 0.06
	vel = vel.move_toward(target_vel, accel * dt)
	position += vel * dt
	position.y = 0.0
	var spd = vel.length()
	if spd > 0.4:
		_turn_to(vel, dt * 10.0)
	stamina = clampf(stamina - (0.0009 * spd * dt if spd > 6.0 else -0.0006 * dt), 0.35, 1.0)


func face(dir: Vector3, dt: float) -> void:
	dir.y = 0
	if dir.length() > 0.01:
		_turn_to(dir, dt * 8.0)


func _turn_to(d: Vector3, k: float) -> void:
	var cur := atan2(facing.z, facing.x)
	var tgt := atan2(d.z, d.x)
	var a := lerp_angle(cur, tgt, clampf(k, 0.0, 1.0))
	facing = Vector3(cos(a), 0.0, sin(a))


func animate(dt: float) -> void:
	if rig == null:
		return
	rotation.y = atan2(-facing.x, -facing.z)
	var spd = Vector2(vel.x, vel.z).length()
	phase += dt * (4.0 + spd * 1.6)
	var amp = clampf(spd / 6.0, 0.0, 1.0) * 0.75
	var sw = sin(phase) * amp
	leg_l.rotation.x = sw
	leg_r.rotation.x = -sw
	arm_l.rotation.x = -sw * 0.8
	arm_r.rotation.x = sw * 0.8
	arm_l.rotation.z = 0.15
	arm_r.rotation.z = -0.15
	if kick_anim > 0.0:
		kick_anim -= dt
		leg_r.rotation.x = 1.3 * sin(clampf(kick_anim / 0.3, 0.0, 1.0) * PI)
	rig.position.y = abs(sin(phase)) * 0.04 * amp
	if dive > 0.0:
		rig.rotation.z = lerpf(rig.rotation.z, dive_side * 1.25, clampf(dt * 12.0, 0.0, 1.0))
		rig.position.y = 0.35
		arm_l.rotation.z = 2.6
		arm_r.rotation.z = -2.6
	else:
		rig.rotation.z = lerpf(rig.rotation.z, 0.0, clampf(dt * 8.0, 0.0, 1.0))
	if celebrate > 0.0:
		celebrate -= dt
		arm_l.rotation.z = 2.7
		arm_r.rotation.z = -2.7
		arm_l.rotation.x = 0
		arm_r.rotation.x = 0
	if stun > 0.0:
		rig.rotation.x = lerpf(rig.rotation.x, 0.35, dt * 8.0)
	else:
		rig.rotation.x = lerpf(rig.rotation.x, 0.0, dt * 8.0)


func set_human(h: int) -> void:
	human = h
	if marker:
		marker.visible = h >= 0
		marker.modulate = Color("#FFD200") if h == 0 else Color("#39C7FF")
	if name_tag:
		name_tag.visible = h >= 0 and bool(Game.settings["player_names"])


# ------------------------------------------------------------------ body
func _mi(mesh: Mesh, m: Material, parent: Node3D, p := Vector3.ZERO) -> MeshInstance3D:
	var mi = MeshInstance3D.new()
	mi.mesh = mesh
	mi.material_override = m
	mi.position = p
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	parent.add_child(mi)
	return mi


func _build_body(data: Dictionary, kit: Array) -> void:
	var hq: int = int(Game.settings["quality"])
	var skin = Color(data["skin"])
	var hair = Color(data["hair"])
	var shirt = Color(kit[1])
	var trim = Color(kit[2])
	var shorts_c = Color(kit[3])
	var sock = shirt if kit[0] != "halves" else shorts_c
	var scale_h = float(data["h"]) / 180.0
	rig = Node3D.new()
	rig.scale = Vector3(1.0, scale_h, 1.0)
	add_child(rig)
	var shirt_m = Toon.tex_mat(Toon.kit_texture(kit), Color.WHITE, hq >= 1)
	var torso = CapsuleMesh.new()
	torso.radius = 0.21
	torso.height = 0.72
	torso.radial_segments = 10 if hq < 2 else 14
	torso.rings = 4
	_mi(torso, shirt_m, rig, Vector3(0, 1.22, 0)).scale = Vector3(1.0, 1.0, 0.72)
	var sh = CylinderMesh.new()
	sh.top_radius = 0.2
	sh.bottom_radius = 0.22
	sh.height = 0.26
	sh.radial_segments = 10
	_mi(sh, Toon.mat(shorts_c, hq >= 1), rig, Vector3(0, 0.86, 0)).scale = Vector3(1.0, 1.0, 0.75)
	var leg = CapsuleMesh.new()
	leg.radius = 0.075
	leg.height = 0.84
	leg.radial_segments = 8
	leg.rings = 2
	var boot = BoxMesh.new()
	boot.size = Vector3(0.12, 0.07, 0.24)
	var sock_m = Toon.mat(sock, hq >= 2)
	var boot_m = Toon.mat(Color("#151515"), false)
	leg_l = Node3D.new()
	leg_l.position = Vector3(0.1, 0.86, 0)
	rig.add_child(leg_l)
	leg_r = Node3D.new()
	leg_r.position = Vector3(-0.1, 0.86, 0)
	rig.add_child(leg_r)
	for lg in [leg_l, leg_r]:
		_mi(leg, sock_m, lg, Vector3(0, -0.42, 0))
		_mi(boot, boot_m, lg, Vector3(0, -0.82, -0.05))
	var arm = CapsuleMesh.new()
	arm.radius = 0.058
	arm.height = 0.62
	arm.radial_segments = 8
	arm.rings = 2
	var sleeve = CylinderMesh.new()
	sleeve.top_radius = 0.075
	sleeve.bottom_radius = 0.07
	sleeve.height = 0.2
	sleeve.radial_segments = 8
	var skin_m = Toon.mat(skin, hq >= 2)
	arm_l = Node3D.new()
	arm_l.position = Vector3(0.27, 1.48, 0)
	rig.add_child(arm_l)
	arm_r = Node3D.new()
	arm_r.position = Vector3(-0.27, 1.48, 0)
	rig.add_child(arm_r)
	for ar in [arm_l, arm_r]:
		_mi(arm, skin_m, ar, Vector3(0, -0.29, 0))
		_mi(sleeve, Toon.mat(trim if kit[0] == "plain" else shirt, false), ar, Vector3(0, -0.08, 0))
	var head = SphereMesh.new()
	head.radius = 0.125
	head.height = 0.27
	head.radial_segments = 10
	head.rings = 6
	_mi(head, Toon.mat(skin, hq >= 1), rig, Vector3(0, 1.74, 0))
	var hm = SphereMesh.new()
	hm.radius = 0.13
	hm.height = 0.18
	hm.radial_segments = 10
	hm.rings = 4
	hm.is_hemisphere = true
	_mi(hm, Toon.mat(hair, false), rig, Vector3(0, 1.78, 0.012))
	# shirt number on the back
	var lab = Label3D.new()
	lab.text = str(number)
	lab.font_size = 72
	lab.pixel_size = 0.0032
	lab.outline_size = 10
	lab.modulate = trim if Game.color_dist(trim, shirt) > 0.3 else (Color.BLACK if shirt.get_luminance() > 0.5 else Color.WHITE)
	lab.outline_modulate = Color(0, 0, 0, 0.6)
	lab.position = Vector3(0, 1.26, 0.165)
	lab.rotation.y = 0
	rig.add_child(lab)
	# shadow
	if shadow_tex == null:
		shadow_tex = load("res://assets/tex/shadow.png")
	var q = QuadMesh.new()
	q.size = Vector2(1.1, 1.1)
	_shadow = _mi(q, Toon.flat(Color(1, 1, 1, 1), shadow_tex), self, Vector3(0, 0.02, 0))
	_shadow.rotation.x = -PI / 2
	# human marker + name
	marker = Label3D.new()
	marker.text = "▼"
	marker.font_size = 96
	marker.pixel_size = 0.004
	marker.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	marker.no_depth_test = true
	marker.outline_size = 12
	marker.position = Vector3(0, 2.45, 0)
	marker.visible = false
	add_child(marker)
	name_tag = Label3D.new()
	name_tag.text = pname.to_upper()
	name_tag.font_size = 48
	name_tag.pixel_size = 0.0045
	name_tag.billboard = BaseMaterial3D.BILLBOARD_ENABLED
	name_tag.no_depth_test = true
	name_tag.outline_size = 10
	name_tag.position = Vector3(0, 2.85, 0)
	name_tag.visible = false
	add_child(name_tag)
