extends Node
## Visual check: xvfb-run godot --path game res://tests/Shots.tscn  (writes PNGs to user://)

var m: Node
var t := 0.0
var shots := [[2.5, "match_kickoff"], [9.0, "match_play1"], [14.0, "match_play2"], [18.0, "match_topdown"]]
var out_dir := ""

func _ready() -> void:
	out_dir = OS.get_environment("SHOT_DIR")
	var home: String = OS.get_environment("SHOT_HOME") if OS.get_environment("SHOT_HOME") != "" else "bgs"
	var away: String = OS.get_environment("SHOT_AWAY") if OS.get_environment("SHOT_AWAY") != "" else "bgu"
	Game.settings["quality"] = 2
	Game.settings["touch_on_desktop"] = OS.get_environment("SHOT_TOUCH") == "1"
	Game.match_config = Game.make_match_config(home, away, 0, {"minutes": 6, "comp_name": "Super Lions League"})
	m = load("res://scenes/Match.tscn").instantiate()
	add_child(m)

func _process(d: float) -> void:
	t += d
	if shots.is_empty():
		get_tree().quit()
		return
	if t >= shots[0][0]:
		var name: String = shots[0][1]
		shots.pop_front()
		if name == "match_play2":
			m.set_camera_mode("topdown")
		await RenderingServer.frame_post_draw
		get_viewport().get_texture().get_image().save_png(out_dir + "/" + name + ".png")
		print("saved ", name)
