extends Node
var m: Node
var t := 0.0
var n := 0
var out := ""
func _ready() -> void:
	out = OS.get_environment("SHOT_DIR")
	Game.settings["camera"] = "topdown"
	Game.match_config = Game.make_match_config("bgs", "bgu", -1, {"minutes": 6})
	m = load("res://scenes/Match.tscn").instantiate()
	add_child(m)
func _process(d: float) -> void:
	t += d
	if t > 4.0 + n * 0.6 and n < 16:
		n += 1
		await RenderingServer.frame_post_draw
		var img := get_viewport().get_texture().get_image()
		img.resize(640, 360)
		img.save_png(out + "/burst_%02d.png" % n)
	if n >= 16:
		get_tree().quit()
