extends Node
## xvfb-run godot --path game res://tests/MenuShots.tscn  (SHOT_DIR env)
var main: Node
var steps := ["main", "kickoff", "tournaments", "setup", "hub", "hub_fix", "settings"]
var t := 0.0
var out := ""

func _ready() -> void:
	out = OS.get_environment("SHOT_DIR")
	main = load("res://scenes/Main.tscn").instantiate()
	add_child(main)

func _process(d: float) -> void:
	t += d
	if t < 1.2:
		return
	t = 0.0
	if steps.is_empty():
		get_tree().quit()
		return
	var s: String = steps.pop_front()
	match s:
		"main": main.show_main()
		"kickoff": main.show_kickoff()
		"tournaments": main.show_tournaments()
		"setup": main._tournament_setup("kgc")
		"hub":
			main._start_tournament("kgc")
			Tournament.sim_round(Game.tournament)
			Tournament.sim_round(Game.tournament)
			main.show_hub()
		"hub_fix":
			main.hub_view = "fixtures"
			main.show_hub()
		"settings": main.show_settings()
	await get_tree().process_frame
	await get_tree().process_frame
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png(out + "/menu_" + s + ".png")
	print("saved ", s)
