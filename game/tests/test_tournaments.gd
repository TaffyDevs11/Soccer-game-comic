extends Node
## godot --headless --path game res://tests/TestTournaments.tscn

func _ready() -> void:
	var game = Game
	var fails := 0
	for c in Tournament.catalogue():
		var id: String = c[0]
		for mode in ["full", "half"]:
			var parts := Tournament.participants(id)
			var user: String = "bgs" if parts.has("bgs") else ("N:ZIM" if parts.has("N:ZIM") else parts[0])
			var T := Tournament.build(id, mode, user, parts)
			Tournament.sim_to_end(T)
			var nfx := 0
			for st in T["stages"]:
				nfx += st["fixtures"].size()
			var ok: bool = T["finished"] and (T["champion"] != "" or not T["qualified"].is_empty())
			if not ok:
				fails += 1
			var champ: String = game.team(T["champion"])["name"] if T["champion"] != "" else "-"
			var q := []
			for t in T["qualified"]:
				q.append(game.team(t)["short"])
			print("%-6s %-5s teams=%3d fixtures=%4d stages=%d champ=%-22s qual=%s awards=%s %s" % [id, mode, T["teams"].size(), nfx, T["stages"].size(), champ, ",".join(q), T["awards"].keys().size(), "OK" if ok else "FAIL"])
			var js := JSON.stringify(T)
			var back = JSON.parse_string(js)
			if typeof(back) != TYPE_DICTIONARY:
				print("  JSON roundtrip failed")
				fails += 1
	print("FAILS: ", fails)
	get_tree().quit(1 if fails > 0 else 0)
