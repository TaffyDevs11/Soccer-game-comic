class_name MatchBall
extends Node3D
## Lightweight ball physics: gravity, bounce, rolling friction and air drag.

const R := 0.11
const G := 9.81

var vel := Vector3.ZERO
var owner_p: Footballer = null
var last_touch: Footballer = null
var last_kick_type := ""          # "pass", "through", "cross", "shot", "clear", "throw"
var mesh: MeshInstance3D
var _shadow: MeshInstance3D


func _ready() -> void:
	var s = SphereMesh.new()
	s.radius = R
	s.height = R * 2
	s.radial_segments = 12
	s.rings = 8
	mesh = MeshInstance3D.new()
	mesh.mesh = s
	mesh.material_override = Toon.tex_mat(load("res://assets/tex/ball.png"), Color.WHITE, true)
	add_child(mesh)
	var q = QuadMesh.new()
	q.size = Vector2(0.4, 0.4)
	_shadow = MeshInstance3D.new()
	_shadow.mesh = q
	_shadow.material_override = Toon.flat(Color(1, 1, 1, 0.9), load("res://assets/tex/shadow.png"))
	_shadow.rotation.x = -PI / 2
	add_child(_shadow)


func kick(v: Vector3, by: Footballer, kind: String) -> void:
	owner_p = null
	vel = v
	last_touch = by
	last_kick_type = kind
	if by:
		by.kick_cd = 0.28
		by.kick_anim = 0.3


func step(dt: float) -> void:
	if owner_p:
		var o = owner_p
		var target = o.position + o.facing * (0.55 + clampf(o.vel.length() * 0.04, 0.0, 0.35))
		position = position.lerp(Vector3(target.x, R, target.z), clampf(dt * 18.0, 0.0, 1.0))
		vel = o.vel
	else:
		vel.y -= G * dt
		var drag = 0.012 if position.y > R + 0.02 else 0.0
		vel -= vel * drag * dt * vel.length() * 0.1
		position += vel * dt
		if position.y < R:
			position.y = R
			if vel.y < -1.2:
				vel.y = -vel.y * 0.52
				vel.x *= 0.88
				vel.z *= 0.88
			else:
				vel.y = 0
				var h = Vector2(vel.x, vel.z)
				var sp = h.length()
				var dec = 2.6 + sp * 0.12
				sp = max(0.0, sp - dec * dt)
				h = h.normalized() * sp if sp > 0.0 else Vector2.ZERO
				vel.x = h.x
				vel.z = h.y
	# spin the mesh in the direction of travel
	var hv = Vector3(vel.x, 0, vel.z)
	if hv.length() > 0.05:
		var axis = hv.normalized().cross(Vector3.UP)
		mesh.rotate(axis.normalized(), -hv.length() * dt / R)
	_shadow.global_position = Vector3(position.x, 0.015, position.z)
	var hs = clampf(1.0 - (position.y - R) * 0.15, 0.4, 1.0)
	_shadow.scale = Vector3(hs, hs, hs)


func speed() -> float:
	return vel.length()


func predict(t: float) -> Vector3:
	## rough future ground position (ignores bounces)
	if owner_p:
		return owner_p.position + owner_p.vel * t
	var p = position + Vector3(vel.x, 0, vel.z) * t * 0.8
	p.y = 0
	return p
