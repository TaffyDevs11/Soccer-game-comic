# Kings of the Pitch

An Afrocentric football (soccer) game and comic-book universe, set in 2041, after the
world's economic balance has flipped. The story follows **BG Stars** of Bulawayo.

This repository contains:

| Folder | What it is |
|---|---|
| `docs/Kings_of_the_Pitch_Bible.pdf` | The world bible (311 pages): game design, world, governing bodies, every competition (logo, ball, trophy, format), rankings, awards, 98 clubs and 43 national teams with staff and full squads |
| `docs/Kings_of_the_Pitch_Register.xlsx` | The same register as a sortable spreadsheet (clubs, 2,940 players, national squads, staff, competitions, bodies, ranking points, awards, calendar) |
| `docs/PLAYTEST_CHECKLIST.md` | What to test in the Lite test build before you sign it off |
| `design/world/` | **Source of truth** for the universe: `clubs.py`, `nations.py`, `characters.py`, `competitions.py`, `names.py` |
| `design/branding/` | Vector branding generator (game logo, crests, tournament logos, balls, kits, trophies) and game textures |
| `design/audio/` | Synthesiser for all sound effects and the original placeholder music |
| `game/` | The Godot 4.3 project (Lite edition: Kick-Off, Tournaments, Settings) |

## Rebuilding everything

```bash
python3 design/world/build_world.py      # database -> game/data/world.json
python3 design/world/build_xlsx.py       # Excel register
python3 design/branding/brand.py         # logos, crests, kits, balls, trophies (needs: pip install cairosvg)
python3 design/branding/textures.py      # pitch, crowd, menu background
python3 design/world/build_pdf.py        # PDF bible (needs reportlab)
python3 design/audio/make_audio.py       # sound + music (needs numpy, ffmpeg)
```

Change a club, player or competition in `design/world/*.py` and re-run the first three
steps. The game, the spreadsheet and the bible then all agree again. The player generator
uses a fixed seed, so the register only changes when the data changes.

## The game (Godot 4.3)

* Open `game/project.godot` in Godot 4.3 (free from godotengine.org).
* Renderer: GL Compatibility, so it runs on budget Android phones (OpenGL ES 3.0, Android 8+).
* Art style: cel-shaded "comic ink" (flat two-tone shading, halftone dots, black outlines).

**Controls**
* Touch: floating joystick (left) plus PASS / THROUGH / SHOOT (hold for power) / SPRINT. When
  defending, the buttons change to SWITCH / PRESS / TACKLE. There is also a gesture mode
  (tap to pass, swipe to shoot, double-tap for a through ball).
* Keyboard: WASD move · J pass · L through ball · K shoot (hold) · Shift sprint · Space switch/tackle.
  Player 2 (local 1 v 1): arrow keys plus `,` `.` `/` and Ctrl.
* Gamepad: A pass · Y through · B shoot · RT sprint · LB/X switch.

**Automated tests** (headless):
```bash
godot --headless --path game res://tests/TestTournaments.tscn   # builds and simulates all 32 competitions x 2 modes
godot --headless --path game res://tests/TestMatch.tscn         # plays full matches at 30x speed
```

**Exporting**: `game/export_presets.cfg` has Android (APK), Windows and Linux presets.
Signing keys are never stored in the repo. Pass them with Godot's
`GODOT_ANDROID_KEYSTORE_RELEASE_*` environment variables.

## Status

* Lite test build: Kick-Off, Tournaments (all 32 competitions, full or half season, play or
  simulate any match, tables, scorers, awards) and Settings. Ads are wired off for testing.
* The Full Edition (Manager Mode, Player Mode, Story Mode) starts once the Lite build passes your
  playtest.

All names, clubs, players and logos are original and fictional. No AI-generated art, text
or voices ship in the game. Fonts: Inter (SIL Open Font Licence, see
`game/assets/fonts/LICENSE-Inter.txt`).
