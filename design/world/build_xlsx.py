# -*- coding: utf-8 -*-
"""Writes docs/Kings_of_the_Pitch_Register.xlsx from design/world/out/world_full.json."""
import json
import os

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
D = json.load(open(os.path.join(HERE, "out", "world_full.json"), encoding="utf-8"))

NAVY = "0E1A3D"
GOLD = "E8B923"
HFONT = Font(bold=True, color="FFFFFF", name="Calibri", size=11)
HFILL = PatternFill("solid", fgColor=NAVY)

wb = Workbook()
POSN = {"GK": "Goalkeeper", "CB": "Centre-back", "LB": "Left-back", "RB": "Right-back", "CDM": "Defensive midfielder", "CM": "Central midfielder", "CAM": "Attacking midfielder", "LM": "Left midfielder", "RM": "Right midfielder", "LW": "Left winger", "RW": "Right winger", "ST": "Striker"}
clubs = {c["id"]: c for c in D["clubs"]}
nats = {n["code"]: n for n in D["nations"]}
pmap = {p["id"]: p for p in D["players"]}


def sheet(title, header, rows, widths=None):
    ws = wb.create_sheet(title)
    ws.append(header)
    for c in ws[1]:
        c.font = HFONT
        c.fill = HFILL
        c.alignment = Alignment(vertical="center", wrap_text=True)
    for r in rows:
        ws.append(r)
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    for i, h in enumerate(header, 1):
        w = (widths or {}).get(h, max(10, min(60, len(h) + 4)))
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(vertical="top", wrap_text=isinstance(c.value, str)
                                    and len(c.value) > 40)
    return ws


wb.remove(wb.active)
ws = wb.create_sheet("Read me")
ws["A1"] = "KINGS OF THE PITCH - World Register"
ws["A1"].font = Font(bold=True, size=18, color=NAVY)
ws["A2"] = f"Season {D['season']}  |  {len(D['clubs'])} clubs  |  {len(D['nations'])} national teams  " \
           f"|  {len(D['players'])} players"
lines = [
    "", "This workbook is the master register for the game and the comic book.",
    "It is generated from design/world/*.py - edit those files and re-run the build so the "
    "game, the PDF bible and this sheet stay identical.",
    "", "Sheets:",
    "  Clubs - every club with nicknames, history, stadium, kits, rivals and staff",
    "  Players - all players (club squads of 30). National team squads are flagged.",
    "  National Teams - the 43 nations, kits, stadiums and staff",
    "  National Squads - the 26-player squad for each nation",
    "  Staff - every manager and assistant coach (club and national)",
    "  Competitions - every tournament with format, trophy and ball",
    "  Governing Bodies, Ranking Points, Awards, Calendar",
    "", "Ratings: OVR / POT out of 99. Attributes: PAC SHO PAS DRI DEF PHY "
        "(for goalkeepers DEF = shot-stopping).",
    "", D["story_note"],
]
for i, l in enumerate(lines, 3):
    ws.cell(row=i, column=1, value=l)
ws.column_dimensions["A"].width = 120

sheet("Clubs",
      ["ID", "Club", "Short", "Nicknames", "City", "Country", "Continent", "League", "Region",
       "Founded", "Club colours", "Home kit", "Away kit", "Stadium", "Capacity",
       "Stadium appearance", "Main rival", "Formation", "Playing style", "History",
       "Manager", "Manager nat.", "Manager age", "Manager appearance", "Assistant",
       "Assistant nat.", "Assistant age", "Assistant appearance", "Team rating"],
      [[c["id"], c["name"], c["short"], ", ".join(c["nick"]), c["city"], c["country_name"],
        D["continents"][c["continent"]], c["league"], c.get("region", ""), c["founded"],
        c["colors_desc"], c["home_desc"], c["away_desc"], c["stadium"],
        c["cap"], c["stad"], c["rival_name"], c["form"], c["style"], c["hist"],
        c["manager"]["name"], c["manager"]["nat"], c["manager"]["age"], c["manager"]["look"],
        c["assistant"]["name"], c["assistant"]["nat"], c["assistant"]["age"],
        c["assistant"]["look"], c["rating"]] for c in D["clubs"]],
      {"History": 70, "Stadium appearance": 60, "Club": 24, "Manager appearance": 50,
       "Assistant appearance": 50, "Nicknames": 30, "Home kit": 34, "Away kit": 34,
       "Playing style": 40, "Stadium": 26})

sheet("Players",
      ["ID", "Full name", "Known as", "Club", "League", "Nationality", "Position", "Pos. name",
       "No.", "Age", "OVR", "POT", "PAC", "SHO", "PAS", "DRI", "DEF", "PHY", "Foot",
       "Height (cm)", "Skin", "Hair", "Appearance", "National squad", "Story character", "Bio"],
      [[p["id"], p["name"], p["short"], clubs[p["club"]]["name"], clubs[p["club"]]["league"],
        nats[p["nat"]]["name"], p["pos"], POSN[p["pos"]], p["no"], p["age"], p["ovr"], p["pot"],
        p["attrs"]["pac"], p["attrs"]["sho"], p["attrs"]["pas"], p["attrs"]["dri"],
        p["attrs"]["dfn"], p["attrs"]["phy"], p["foot"], p["height"], p["skin"], p["hair"],
        p["look"], "Yes" if p.get("intl") else "", "Yes" if p["story"] else "", p["bio"]]
       for p in D["players"]],
      {"Full name": 28, "Club": 24, "Appearance": 70, "Bio": 70, "League": 18})

sheet("National Teams",
      ["Code", "Nation", "Continent", "Nickname", "Governing FA", "Home kit", "Away kit",
       "National stadium", "Capacity", "Formation", "Manager", "Manager nat.", "Manager age",
       "Manager appearance", "Assistant", "Assistant nat.", "Assistant age",
       "Assistant appearance", "Team rating"],
      [[n["code"], n["name"], n["cont_name"], n["nick"], n["fa"],
        n["home_desc"], n["away_desc"],
        n["stadium"], n["cap"], n["form"], n["manager"]["name"], n["manager"]["nat"],
        n["manager"]["age"], n["manager"]["look"], n["assistant"]["name"], n["assistant"]["nat"],
        n["assistant"]["age"], n["assistant"]["look"], n["rating"]] for n in D["nations"]],
      {"Manager appearance": 50, "Assistant appearance": 50, "National stadium": 30})

rows = []
for n in D["nations"]:
    for pid in n["squad"]:
        p = pmap[pid]
        rows.append([n["name"], p["name"], p["pos"], p["age"], p["ovr"], clubs[p["club"]]["name"]])
sheet("National Squads", ["Nation", "Player", "Position", "Age", "OVR", "Club"], rows,
      {"Player": 28, "Club": 26})

rows = []
for c in D["clubs"]:
    for k in ("manager", "assistant"):
        s = c[k]
        rows.append([c["name"], "Club", s["role"], s["name"], s["nat"], s["age"], s["look"], s["bio"]])
for n in D["nations"]:
    for k in ("manager", "assistant"):
        s = n[k]
        rows.append([n["name"], "National", s["role"], s["name"], s["nat"], s["age"], s["look"], s["bio"]])
sheet("Staff", ["Team", "Type", "Role", "Full name", "Nationality", "Age", "Appearance", "Profile"],
      rows, {"Appearance": 60, "Profile": 60, "Full name": 28, "Team": 24})

sheet("Competitions",
      ["ID", "Name", "Club / National", "Governing body", "Teams", "Format", "Trophy", "Ball",
       "Ball design", "Brand colours"],
      [[c["id"], c["name"], c["scope"], c["body"], c["teams"], c["format"], c["trophy"],
        c["ball"][0], c["ball"][1], " / ".join(c["colors"])] for c in D["comps"]],
      {"Format": 80, "Trophy": 50, "Name": 30, "Ball design": 40})

sheet("Governing Bodies", ["Abbr.", "Name", "Level", "Headquarters", "Founded", "About"],
      [[o["abbr"], o["name"], o["level"], o["hq"], o["founded"], o["about"]] for o in D["orgs"]],
      {"About": 90, "Name": 36, "Level": 30, "Headquarters": 34})

rows = [["Club", k, v] for k, v in D["rank_club"].items()] + \
       [["National", k, v] for k, v in D["rank_nat"].items()] + \
       [["Club", "Kings Cup worked example", D["kc_example"]]]
sheet("Ranking Points", ["Ranking", "Competition", "Points"], rows, {"Competition": 40, "Points": 100})

a = D["awards"]
rows = [[a["gala"], n, d] for n, d in a["individual"]] + \
       [["Every tournament", t, a["tournament_note"]] for t in a["tournament"]] + \
       [["Judging", "Formula", a["judging"]]]
sheet("Awards", ["Event", "Award", "Description"], rows, {"Award": 34, "Description": 110})

sheet("Calendar", ["When", "What"], [list(x) for x in D["calendar"]], {"When": 22, "What": 110})

out = os.path.join(ROOT, "docs", "Kings_of_the_Pitch_Register.xlsx")
os.makedirs(os.path.dirname(out), exist_ok=True)
wb.save(out)
print("wrote", out)
