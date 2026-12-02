extends Node
## Music playlist with a "Now Playing" signal, pooled sound effects and the stadium crowd.

signal now_playing(title: String, artist: String)

const TRACKS := [
	{"file": "res://assets/audio/music_bulawayo_sunrise.ogg", "title": "Bulawayo Sunrise", "artist": "Kings of the Pitch Original Score"},
	{"file": "res://assets/audio/music_constellation.ogg", "title": "Constellation", "artist": "Kings of the Pitch Original Score"},
	{"file": "res://assets/audio/music_matobo_nights.ogg", "title": "Matobo Nights", "artist": "Kings of the Pitch Original Score"},
]
const SFX := {
	"kick": "res://assets/audio/kick.ogg", "kick_soft": "res://assets/audio/kick_soft.ogg",
	"whistle": "res://assets/audio/whistle_short.ogg", "whistle_long": "res://assets/audio/whistle_long.ogg",
	"whistle_end": "res://assets/audio/whistle_end.ogg", "net": "res://assets/audio/net.ogg",
	"cheer": "res://assets/audio/crowd_cheer.ogg", "ooh": "res://assets/audio/crowd_ooh.ogg",
	"groan": "res://assets/audio/crowd_groan.ogg", "ui_move": "res://assets/audio/ui_move.ogg",
	"ui_select": "res://assets/audio/ui_select.ogg", "ui_back": "res://assets/audio/ui_back.ogg",
}

var music: AudioStreamPlayer
var crowd: AudioStreamPlayer
var pool: Array[AudioStreamPlayer] = []
var streams := {}
var track_index := -1
var current_title := ""
var current_artist := ""


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	music = AudioStreamPlayer.new()
	add_child(music)
	music.finished.connect(next_track)
	crowd = AudioStreamPlayer.new()
	add_child(crowd)
	for i in 10:
		var p := AudioStreamPlayer.new()
		add_child(p)
		pool.append(p)
	for k in SFX.keys():
		streams[k] = load(SFX[k])
	var cb: AudioStream = load("res://assets/audio/crowd_bed.ogg")
	if cb is AudioStreamOggVorbis:
		cb.loop = true
	crowd.stream = cb
	track_index = randi() % TRACKS.size()
	apply_volumes()


func _db(v: float) -> float:
	return linear_to_db(clampf(v, 0.0001, 1.0))


func apply_volumes() -> void:
	if music == null:
		return
	music.volume_db = _db(Game.settings["music_vol"]) - 4.0
	crowd.volume_db = _db(Game.settings["crowd_vol"]) - 3.0


func play_music() -> void:
	if music.playing:
		return
	_start_track()


func next_track() -> void:
	track_index = (track_index + 1) % TRACKS.size()
	_start_track()


func _start_track() -> void:
	var t: Dictionary = TRACKS[track_index]
	music.stream = load(t["file"])
	music.play()
	current_title = t["title"]
	current_artist = t["artist"]
	now_playing.emit(current_title, current_artist)


func stop_music() -> void:
	music.stop()


func crowd_on(on: bool) -> void:
	if on and not crowd.playing:
		crowd.play()
	elif not on:
		crowd.stop()


func crowd_intensity(v: float) -> void:
	crowd.volume_db = _db(Game.settings["crowd_vol"]) - 3.0 + lerpf(-8.0, 3.0, clampf(v, 0.0, 1.0))


func play(name: String, gain_db := 0.0, pitch := 1.0) -> void:
	if not streams.has(name):
		return
	var crowdish := name in ["cheer", "ooh", "groan"]
	var vol: float = Game.settings["crowd_vol"] if crowdish else Game.settings["sfx_vol"]
	for p in pool:
		if not p.playing:
			p.stream = streams[name]
			p.volume_db = _db(vol) + gain_db
			p.pitch_scale = pitch
			p.play()
			return


func ui(kind := "ui_move") -> void:
	play(kind, -6.0)
