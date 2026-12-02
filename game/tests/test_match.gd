extends Node
## Plays full AI-vs-AI matches at high speed:  godot --headless --path game res://tests/TestMatch.tscn

var m: Node
var games := [["bgs", "bgu", false, 0], ["dkx", "kad", true, -1], ["N:ZIM", "N:RSA", true, 1], ["tgl", "dsw", false, 2], ["gra", "fir", false, -1], ["egr", "crh", false, -1]]
var gi := 0
var t0 := 0.0

func _ready() -> void:
	_next()

func _next() -> void:
	if gi >= games.size():
		print("ALL MATCHES DONE")
		get_tree().quit(0)
		return
	var g: Array = games[gi]
	Game.match_config = Game.make_match_config(g[0], g[1], g[3], {"test": true, "time_scale": 30.0, "minutes": 4, "knockout": g[2], "bot_input": true})
	m = load("res://scenes/Match.tscn").instantiate()
	add_child(m)
	t0 = Time.get_ticks_msec()

func _process(_d: float) -> void:
	if m == null:
		return
	if m.state == m.St.FULLTIME:
		var r: Dictionary = m.result()
		var st: Dictionary = m.stats
		var scorers := []
		for e in r["events"]:
			scorers.append("%s %d'" % [e.get("name", "?"), e["minute"]])
		print("%s %d-%d %s  et=%s pens=%s  shots=%s on=%s corners=%s fouls=%s offs=%s cards=%s/%s poss=%.0f/%.0f  [%s]  %.1fs restarts=%s" % [
			games[gi][0], r["hg"], r["ag"], games[gi][1], r["et"], r["pens"], st["shots"], st["on_target"], st["corners"], st["fouls"], st["offsides"], st["yellow"], st["red"], st["poss"][0], st["poss"][1], ", ".join(scorers), (Time.get_ticks_msec() - t0) / 1000.0, st.get("restarts", {})])
		m.queue_free()
		m = null
		gi += 1
		call_deferred("_next")
	elif Time.get_ticks_msec() - t0 > 240000:
		print("TIMEOUT state=", m.state, " clock=", m.clock)
		get_tree().quit(1)
