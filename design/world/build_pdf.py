# -*- coding: utf-8 -*-
"""Builds docs/Kings_of_the_Pitch_Bible.pdf - the game + comic world bible."""
import json
import os

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, Image, KeepTogether, NextPageTemplate,
                                PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle)
from reportlab.platypus.tableofcontents import TableOfContents

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
FONTS = os.path.join(ROOT, "design", "fonts")
ART = os.path.join(ROOT, "design", "branding", "out")
D = json.load(open(os.path.join(HERE, "out", "world_full.json"), encoding="utf-8"))

for name, f in [("Inter", "Inter-Regular"), ("Inter-SB", "Inter-SemiBold"), ("Inter-B", "Inter-Bold"),
                ("Inter-I", "Inter-Italic"), ("Display", "InterDisplay-Black"),
                ("Display-XB", "InterDisplay-ExtraBold")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONTS, f + ".ttf")))
pdfmetrics.registerFontFamily("Inter", normal="Inter", bold="Inter-B", italic="Inter-I",
                              boldItalic="Inter-B")

NAVY = colors.HexColor("#0E1A3D")
GOLD = colors.HexColor("#E8B923")
GREEN = colors.HexColor("#1F7A3A")
LIGHT = colors.HexColor("#F3F4F8")
GREY = colors.HexColor("#6B7280")

ST = {
    "body": ParagraphStyle("body", fontName="Inter", fontSize=9.2, leading=13.2, spaceAfter=5),
    "small": ParagraphStyle("small", fontName="Inter", fontSize=7.6, leading=10),
    "tiny": ParagraphStyle("tiny", fontName="Inter", fontSize=6.6, leading=8.2),
    "h1": ParagraphStyle("h1", fontName="Display", fontSize=26, leading=30, textColor=NAVY,
                         spaceAfter=10),
    "h2": ParagraphStyle("h2", fontName="Display-XB", fontSize=15, leading=19, textColor=NAVY,
                         spaceBefore=8, spaceAfter=5),
    "h3": ParagraphStyle("h3", fontName="Inter-B", fontSize=10.5, leading=14, textColor=GREEN,
                         spaceBefore=6, spaceAfter=3),
    "label": ParagraphStyle("label", fontName="Inter-B", fontSize=7.6, leading=10, textColor=GREY),
    "cell": ParagraphStyle("cell", fontName="Inter", fontSize=8, leading=10.4),
    "cellb": ParagraphStyle("cellb", fontName="Inter-B", fontSize=8, leading=10.4),
    "quote": ParagraphStyle("quote", fontName="Inter-I", fontSize=9.5, leading=14, textColor=NAVY,
                            leftIndent=10, borderPadding=6, spaceAfter=8),
    "cover": ParagraphStyle("cover", fontName="Display", fontSize=40, leading=44,
                            textColor=colors.white, alignment=TA_CENTER),
    "coversub": ParagraphStyle("coversub", fontName="Inter-SB", fontSize=13, leading=18,
                               textColor=GOLD, alignment=TA_CENTER),
}
clubs = {c["id"]: c for c in D["clubs"]}
nats = {n["code"]: n for n in D["nations"]}
pmap = {p["id"]: p for p in D["players"]}


def P(t, s="body"):
    return Paragraph(t, ST[s])


def img(path, w, h=None):
    if not os.path.exists(path):
        return Spacer(w, h or w)
    from reportlab.lib.utils import ImageReader
    iw, ih = ImageReader(path).getSize()
    if h is None:
        h = w * ih / iw
    else:
        r = min(w / iw, h / ih)
        w, h = iw * r, ih * r
    return Image(path, w, h)


class Doc(BaseDocTemplate):
    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name in ("h1", "h2"):
            lvl = 0 if f.style.name == "h1" else 1
            if lvl == 1 and getattr(f, "_notoc", False):
                return
            key = "h%d" % id(f)
            self.canv.bookmarkPage(key)
            self.notify("TOCEntry", (lvl, f.getPlainText(), self.page, key))
            self.canv.addOutlineEntry(f.getPlainText(), key, level=lvl, closed=lvl > 0)


def deco(c, d):
    c.saveState()
    w, h = A4
    c.setFillColor(NAVY)
    c.rect(0, h - 14 * mm, w, 14 * mm, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.rect(0, h - 15 * mm, w, 1 * mm, fill=1, stroke=0)
    c.setFont("Display-XB", 10)
    c.setFillColor(colors.white)
    c.drawString(15 * mm, h - 9 * mm, "KINGS OF THE PITCH")
    c.setFont("Inter", 8)
    c.drawRightString(w - 15 * mm, h - 9 * mm, f"World Bible  ·  Season {D['season']}")
    c.setFillColor(GREY)
    c.drawRightString(w - 15 * mm, 9 * mm, str(d.page))
    c.drawString(15 * mm, 9 * mm, "Confidential - original IP. All names, clubs and characters are fictional.")
    c.restoreState()


def cover(c, d):
    c.saveState()
    w, h = A4
    c.setFillColor(colors.HexColor("#070D22"))
    c.rect(0, 0, w, h, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.rect(0, 30 * mm, w, 1.2 * mm, fill=1, stroke=0)
    c.restoreState()


def kv_table(rows, widths=(38 * mm, 132 * mm)):
    data = [[P(k, "label"), P(v, "cell")] for k, v in rows]
    t = Table(data, colWidths=widths)
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LINEBELOW", (0, 0), (-1, -1), 0.3, colors.HexColor("#E5E7EB")),
                           ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]))
    return t


def grid(data, widths, head=True, font=7.2, zebra=True):
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    st = [("FONT", (0, 0), (-1, -1), "Inter", font), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
          ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6),
          ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3)]
    if head:
        st += [("BACKGROUND", (0, 0), (-1, 0), NAVY), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
               ("FONT", (0, 0), (-1, 0), "Inter-B", font)]
    if zebra:
        for i in range(1 if head else 0, len(data)):
            if i % 2 == 0:
                st.append(("BACKGROUND", (0, i), (-1, i), LIGHT))
    t.setStyle(TableStyle(st))
    return t


def h2(text, toc=True):
    p = P(text, "h2")
    if not toc:
        p._notoc = True
    return p


story = []
# ------------------------------------------------------------------ cover
story += [Spacer(1, 30 * mm), img(os.path.join(ART, "logo", "kings_of_the_pitch_dark.png"), 160 * mm),
          Spacer(1, 12 * mm), P("WORLD BIBLE", "cover"), Spacer(1, 4 * mm),
          P(f"Game design, world, competitions, clubs, nations &amp; players<br/>Season {D['season']}  ·  "
            f"Version 1.0", "coversub"),
          NextPageTemplate("main"), PageBreak()]

toc = TableOfContents()
toc.levelStyles = [ParagraphStyle("t0", fontName="Inter-B", fontSize=10, leading=14, textColor=NAVY),
                   ParagraphStyle("t1", fontName="Inter", fontSize=8.4, leading=11, leftIndent=12)]
story += [P("Contents", "h1"), toc, PageBreak()]

# ------------------------------------------------------------------ PART 1 - the game
story.append(P("1. The Game", "h1"))
story.append(kv_table([
    ("Title", "<b>KINGS OF THE PITCH</b>"),
    ("Genre", "Football (soccer) simulation-arcade with a story universe. Normal football rules: 11 v 11, "
              "fouls, offside, cards, substitutions, extra time and penalties."),
    ("Theme", "An Afrocentric football world set in the near future (2041), after the global economic "
              "balance has flipped. Africa is the centre of the game, its clubs are the richest and its "
              "leagues the strongest. The story follows BG Stars of Bulawayo."),
    ("Platforms", "Android first (Google Play), then PC (Steam, itch.io and Microsoft Store)."),
    ("Engine", "Godot 4 (free, no royalties, a single project exports to Android and PC)."),
    ("Art direction", "3D cel-shaded 'comic ink' look: flat colour bands, bold black outlines and "
                      "halftone accents, so the game and the comic share one visual language. Built to run "
                      "on 3 GB Android 8+ phones."),
    ("Camera", "Player's choice: TV broadcast (side-on) or top-down. Switchable in Settings and in-match."),
    ("Controls", "Player's choice: virtual stick + buttons (Pass, Through, Shoot, Sprint, Skill/Tackle), "
                 "or gesture mode (tap to pass, swipe to shoot). Full gamepad and keyboard support on PC."),
    ("Match length", "Selectable 4-20 minutes (default 6)."),
    ("Difficulty", "Sunday League, Academy, Pro, Elite, King (renamed so they are our own)."),
]))
story.append(P("Editions", "h2"))
story.append(grid([
    ["", "LITE (free, with ads)", "FULL EDITION (one-time purchase)"],
    ["Kick-Off (friendlies)", "Yes - any club or nation", "Yes"],
    ["Tournaments", "Yes - every league and cup; full or half season; sim any match", "Yes"],
    ["Settings", "Yes", "Yes"],
    ["Local 1 v 1 (same device)", "Yes", "Yes"],
    ["Manager Mode", "No", "Yes"],
    ["Player Mode (one player career)", "No", "Yes"],
    ["Story Mode (the comic)", "No", "Yes"],
    ["Commentary", "Crowd, chants and stadium announcer", "Recorded human commentary team"],
    ["Ads", "Between matches only (disabled in the test build)", "None"],
    ["Mods", "No", "No"],
], (55 * mm, 60 * mm, 55 * mm), font=8))
story.append(Spacer(1, 4))
story.append(P("Development order: the free test build of the Lite edition comes first (Kick-Off, Tournaments, "
               "Settings, no ads). Once it passes your playtest, it becomes the official Lite version. Work on "
               "the Full Edition starts only after that sign-off."))

story.append(P("Menu, UI and sound direction", "h2"))
story.append(P("The menus aim for the classic late-2000s football-game feel: big confident menu tiles on the "
               "left, a live preview panel on the right, team crests and kits front and centre, smooth slide "
               "transitions, and a music track that plays across every menu. Every element is our own work: "
               "the layout, icons, typography (Inter, open licence), colours and sounds."))
story.append(P("<b>No-AI rule.</b> No generated text, art or voices ship in the game or the comic. All logos and "
               "kits in this bible are hand-built vector constructions, and every voice will be recorded by real "
               "people. The computer-controlled opponents are ordinary game AI, which is fine."))
story.append(P("<b>Music.</b> Original or royalty-free tracks with an in-game 'Now Playing' banner, styled on "
               "southern African jit, sungura, amapiano and afro-house. The test build includes original "
               "placeholder loops composed for the game."))
story.append(P("<b>Crowd.</b> Layered crowd beds that react to the match (attacks, near misses, goals, fouls, "
               "the final whistle). Chants will be recorded in isiNdebele, chiShona, isiZulu, Arabic, Spanish and "
               "English by real supporters' groups."))

story.append(P("Brand guidelines", "h2"))
story.append(grid([["Colour", "Hex", "Use"],
                   ["Royal Navy", "#0E1A3D", "Backgrounds, headers, menus"],
                   ["Crown Gold", "#E8B923", "Highlights, selected items, trophies"],
                   ["Pitch Green", "#1F7A3A", "Accents, pitch lines, success states"],
                   ["Chalk White", "#FFFFFF", "Text on dark, lines"],
                   ["Card Red", "#C8102E", "Alerts, red cards, live indicators"]],
                  (40 * mm, 30 * mm, 100 * mm), font=8))
story.append(Spacer(1, 4))
story.append(P("Typeface: <b>Inter Display Black</b> for titles and <b>Inter</b> for body text (SIL Open "
               "Font Licence). The logo is a gold five-point crown resting on a classic ball inside a "
               "centre-circle, above the KINGS wordmark."))
story.append(Table([[img(os.path.join(ART, "logo", "kings_of_the_pitch_dark.png"), 80 * mm),
                     img(os.path.join(ART, "logo", "kings_of_the_pitch_light.png"), 60 * mm),
                     img(os.path.join(ART, "logo", "app_icon.png"), 28 * mm)]],
                   colWidths=(85 * mm, 62 * mm, 30 * mm)))
story.append(PageBreak())

# ------------------------------------------------------------------ PART 2 - the world
story.append(P("2. The World", "h1"))
story.append(P("The premise", "h2"))
story.append(P("It is 2041. Over two decades the money moved: Africa's young population, its mineral, energy "
               "and technology booms, and the collapse of the old European media markets turned the "
               "football world upside down. Bulawayo, Harare, Johannesburg, Lagos, Cairo and Kumasi are now the "
               "game's financial capitals. The best players in the world dream of the Super Lions League, and "
               "the World Football Assembly - founded in Addis Ababa by newly independent African nations - "
               "runs the global game."))
story.append(P("Twelve of the 43 member nations are African, and they hold the most seats and the most power. "
               "Club ratings and national ratings reflect that: African sides are, on average, the strongest "
               "in the world."))
story.append(P("Main character &amp; narrator", "h2"))
story.append(P(D["story_note"]))
for L in D["legends"]:
    story.append(KeepTogether([P(f"{L['name']} - <font color='#6B7280'>{L['role']}</font>", "h3"),
                               P(f"<b>Appearance:</b> {L['look']}"), P(L["bio"])]))
story.append(P("Story characters", "h2"))
for p in [x for x in D["players"] if x["story"]]:
    c = clubs[p["club"]]
    story.append(KeepTogether([
        P(f"{p['name']}  <font color='#6B7280' size='8'>#{p['no']} · {p['pos']} · {c['name']} · "
          f"{nats[p['nat']]['name']} · age {p['age']} · OVR {p['ovr']} · {p['height']} cm</font>", "h3"),
        P(f"<b>Appearance:</b> {p['look']}"), P(p["bio"])]))
for cid in ("bgs", "bgu", "dkx"):
    c = clubs[cid]
    for k in ("manager", "assistant"):
        s = c[k]
        story.append(KeepTogether([
            P(f"{s['name']}  <font color='#6B7280' size='8'>{s['role']} · {c['name']} · {s['nat']} · "
              f"age {s['age']}</font>", "h3"), P(f"<b>Appearance:</b> {s['look']}"), P(s["bio"])]))
story.append(PageBreak())

# ------------------------------------------------------------------ PART 3 - bodies
story.append(P("3. Governing Bodies", "h1"))
for o in D["orgs"]:
    story.append(KeepTogether([P(f"{o['name']} ({o['abbr']})", "h2"),
                               kv_table([("Level", o["level"]), ("Headquarters", o["hq"]),
                                         ("Founded", str(o["founded"]))]),
                               Spacer(1, 3), P(o["about"])]))
story.append(PageBreak())


# ------------------------------------------------------------------ PART 4/5 - competitions
def comp_block(c):
    logo = img(os.path.join(ART, "comps", c["id"] + ".png"), 38 * mm)
    ball = img(os.path.join(ART, "balls", c["id"] + ".png"), 26 * mm)
    tro = img(os.path.join(ART, "trophies", c["id"] + ".png"), 22 * mm)
    info = [P(c["name"], "h2"),
            kv_table([("Governing body", c["body"]), ("Teams", str(c["teams"])), ("Format", c["format"]),
                      ("Trophy", c["trophy"]), ("Match ball", f"<b>{c['ball'][0]}</b> - {c['ball'][1]}"),
                      ("Brand colours", " · ".join(c["colors"]))], (28 * mm, 98 * mm))]
    right = Table([[logo], [Table([[ball, tro]], colWidths=(27 * mm, 23 * mm))]],
                  colWidths=(52 * mm,))
    right.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER")]))
    t = Table([[info, right]], colWidths=(128 * mm, 52 * mm))
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return KeepTogether([t, Spacer(1, 6)])


story.append(P("4. Club Competitions", "h1"))
story.append(P("The World League pyramid", "h2"))
rows = [["Tier", "League", "Clubs", "Promotion", "Relegation", "Tier cup"]]
info = {1: ("-", "Bottom 3", "Pride Cup"), 2: ("Top 3", "Bottom 3", "Tusk Trophy"),
        3: ("Top 3", "Bottom 4", "Talon Cup"), 4: ("Top 2 per group (4)", "13th of each group + "
                                                   "play-off loser (3)", "Horn Cup"),
        5: ("Top 3", "None (open tier)", "Charge Cup")}
for t in range(1, 6):
    n = len([c for c in D["clubs"] if c["tier"] == t])
    rows.append([str(t), D["tier_names"][str(t)], str(n)] + list(info[t]))
story.append(grid(rows, (12 * mm, 38 * mm, 14 * mm, 34 * mm, 44 * mm, 28 * mm), font=8))
story.append(Spacer(1, 4))
story.append(P("<b>Note on the Rhino League (tier 5).</b> You chose to add a fifth tier, so the bottom tier needs "
               "clubs below it. The Rhino League holds 12 new 'third clubs' from football's biggest nations. "
               "Each continent's club cup still takes two clubs per nation: the nation's two highest-placed "
               "clubs in the pyramid. Rising from the Rhino League to the Kings Cup is a natural story arc."))
story.append(P("<b>How clubs qualify for the Kings Cup (34):</b> Africa 8, Europe 8, Asia 8, South America 4, "
               "North America 4, Oceania 2. <b>Every final</b> except the continental qualifiers is played at "
               "<b>The Sphere</b>, a glass-domed neutral stadium whose roof is built from pentagon and hexagon "
               "panels like a ball."))
for c in D["comps"]:
    if c["scope"] == "club":
        story.append(comp_block(c))
story.append(PageBreak())
story.append(P("5. National-Team Competitions", "h1"))
story.append(P("World Crown places (24)", "h2"))
story.append(grid([["Zone", "Places", "How"]] + [[a, str(b), c] for a, b, c in D["wc_alloc"]],
                  (40 * mm, 20 * mm, 110 * mm), font=8))
story.append(Spacer(1, 3))
story.append(P(D["host_rule"]))
story.append(P("Calendar", "h2"))
story.append(grid([["When", "What"]] + [list(x) for x in D["calendar"]], (40 * mm, 130 * mm), font=8))
for c in D["comps"]:
    if c["scope"] == "national":
        story.append(comp_block(c))
story.append(PageBreak())

# ------------------------------------------------------------------ PART 6 rankings & awards
story.append(P("6. Rankings &amp; Awards", "h1"))
story.append(P("Club ranking", "h2"))
story.append(grid([["Competition", "Points"]] + [[P(k, "cellb"), P(v, "cell")] for k, v in D["rank_club"].items()],
                  (55 * mm, 115 * mm), font=8))
story.append(Spacer(1, 4))
story.append(P(f"<b>Kings Cup worked example.</b> {D['kc_example']}"))
story.append(P("National ranking", "h2"))
story.append(grid([["Competition", "Points"]] + [[P(k, "cellb"), P(v, "cell")] for k, v in D["rank_nat"].items()],
                  (55 * mm, 115 * mm), font=8))
a = D["awards"]
story.append(P(f"Awards - {a['gala']}", "h2"))
story.append(P(a["gala_about"]))
story.append(grid([["Award", "For"]] + [list(x) for x in a["individual"]], (55 * mm, 115 * mm), font=8))
story.append(Spacer(1, 4))
story.append(P("<b>Tournament awards</b> (" + a["tournament_note"] + "): " + ", ".join(a["tournament"]) + "."))
story.append(P("<b>Fair judging.</b> " + a["judging"]))
story.append(PageBreak())

# ------------------------------------------------------------------ PART 7 clubs
story.append(P("7. Clubs", "h1"))
story.append(P("98 clubs, ordered by tier. Each club has a manager, an assistant coach and a squad of 30. Ratings "
               "are out of 99 (OVR = current, POT = potential). Attributes: PAC, SHO, PAS, DRI, DEF (shot-stopping "
               "for goalkeepers), PHY."))
summary = [["Club", "Nation", "League", "Stadium", "Rating"]]
for c in sorted(D["clubs"], key=lambda x: (x["tier"], -x["rating"])):
    summary.append([c["name"], c["country_name"], c["league"], c["stadium"], f"{c['rating']}"])
story.append(grid(summary, (46 * mm, 26 * mm, 32 * mm, 52 * mm, 14 * mm), font=7))
story.append(PageBreak())


def squad_table(ids, show_club=False):
    head = ["No", "Name", "Pos", "Age", "Nat" if not show_club else "Club", "OVR", "POT", "PAC", "SHO",
            "PAS", "DRI", "DEF", "PHY", "Ht", "Appearance"]
    rows = [head]
    for i in ids:
        p = pmap[i]
        rows.append([str(p["no"]), Paragraph(("★ " if p["story"] else "") + p["name"], ST["tiny"]), p["pos"],
                     str(p["age"]), p["nat"] if not show_club else Paragraph(clubs[p["club"]]["name"], ST["tiny"]),
                     str(p["ovr"]), str(p["pot"]), *[str(p["attrs"][k]) for k in
                                                       ("pac", "sho", "pas", "dri", "dfn", "phy")],
                     str(p["height"]), Paragraph(p["look"], ST["tiny"])])
    w = [7 * mm, 30 * mm, 8 * mm, 7 * mm, 10 * mm if not show_club else 24 * mm, 7 * mm, 7 * mm] + \
        [6.5 * mm] * 6 + [7 * mm]
    w.append(180 * mm - sum(w))
    return grid(rows, w, font=6.4)


for c in sorted(D["clubs"], key=lambda x: (x["tier"], x["country"], x["name"])):
    crest = img(os.path.join(ART, "crests", c["id"] + ".png"), 30 * mm, 34 * mm)
    kh = img(os.path.join(ART, "kits", c["id"] + "_home.png"), 20 * mm)
    ka = img(os.path.join(ART, "kits", c["id"] + "_away.png"), 20 * mm)
    head = Table([[crest, [P(c["name"], "h2"),
                           P(f"<b>{' · '.join(c['nick'])}</b><br/>{c['city']}, {c['country_name']} · "
                             f"{D['continents'][c['continent']]} · {c['league']}"
                             + (f" ({c['region']})" if c.get("region") else "") +
                             f" · Founded {c['founded']} · Team rating {c['rating']}", "small")],
                   Table([[kh, ka], [P("Home", "tiny"), P("Away", "tiny")]], colWidths=(21 * mm, 21 * mm))]],
                 colWidths=(34 * mm, 102 * mm, 44 * mm))
    head.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    m, a_ = c["manager"], c["assistant"]
    block = [head, Spacer(1, 3), kv_table([
        ("History", c["hist"]),
        ("Stadium", f"<b>{c['stadium']}</b> ({c['cap']:,}) - {c['stad']}"),
        ("Main rival", c["rival_name"]),
        ("Formation / style", f"{c['form']} - {c['style']}"),
        ("Club colours", c["colors_desc"].title()),
        ("Kits", f"<b>Home:</b> {c['home_desc']}. <b>Away:</b> {c['away_desc']}."),
        ("Manager", f"<b>{m['name']}</b> ({nats[m['nat']]['name']}, {m['age']}) - {m['look']}. {m['bio']}"),
        ("Assistant coach", f"<b>{a_['name']}</b> ({nats[a_['nat']]['name']}, {a_['age']}) - {a_['look']}. "
                            f"{a_['bio']}"),
    ], (30 * mm, 150 * mm)), Spacer(1, 4)]
    story.append(KeepTogether(block))
    story.append(squad_table(c["squad"]))
    story.append(PageBreak())

# ------------------------------------------------------------------ PART 8 nations
story.append(P("8. National Teams", "h1"))
summary = [["Nation", "Continent", "Nickname", "Governing FA", "Rating"]]
for n in sorted(D["nations"], key=lambda x: -x["rating"]):
    summary.append([n["name"], n["cont_name"], n["nick"], n["fa"], str(n["rating"])])
story.append(grid(summary, (32 * mm, 30 * mm, 42 * mm, 52 * mm, 14 * mm), font=7.5))
story.append(PageBreak())
for n in D["nations"]:
    kh = img(os.path.join(ART, "kits", n["code"] + "_home.png"), 20 * mm)
    ka = img(os.path.join(ART, "kits", n["code"] + "_away.png"), 20 * mm)
    m, a_ = n["manager"], n["assistant"]
    head = Table([[[P(f"{n['name']} - {n['nick']}", "h2"),
                    P(f"{n['cont_name']} · {n['fa']} · Formation {n['form']} · Team rating {n['rating']}", "small")],
                   Table([[kh, ka], [P("Home", "tiny"), P("Away", "tiny")]], colWidths=(21 * mm, 21 * mm))]],
                 colWidths=(136 * mm, 44 * mm))
    head.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story.append(KeepTogether([head, kv_table([
        ("National stadium", f"{n['stadium']} ({n['cap']:,})"),
        ("Kits", f"<b>Home:</b> {n['home_desc']}. <b>Away:</b> {n['away_desc']}."),
        ("Manager", f"<b>{m['name']}</b> ({nats.get(m['nat'], {'name': m['nat']})['name']}, {m['age']}) - "
                    f"{m['look']}. {m['bio']}"),
        ("Assistant coach", f"<b>{a_['name']}</b> ({nats.get(a_['nat'], {'name': a_['nat']})['name']}, "
                            f"{a_['age']}) - {a_['look']}. {a_['bio']}"),
    ], (30 * mm, 150 * mm)), Spacer(1, 4)]))
    story.append(squad_table(n["squad"], show_club=True))
    story.append(PageBreak())

story.append(P("Appendix - Open questions for the author", "h1"))
for q in [
    "James Ebuka's back-story: the brief says his parents moved to South Africa after civil war in Nigeria. "
    "Nigeria's real civil war ended in 1970, so in a 2041 setting this would have to be his grandparents, or a "
    "fictional later conflict. The register currently says his 'family was displaced by civil war'. Please "
    "choose which version you want.",
    "Rhino League (tier 5): 12 third clubs were added because you chose a fifth tier. Confirm the clubs and "
    "nations, or name your own.",
    "The Sphere: kept as you asked. Before the commercial launch, have its name cleared by a trademark search "
    "in your sales markets (a well-known Las Vegas venue uses the name).",
    "Generated squad players are random combinations of common names for each nationality. Famous real players "
    "are blocked, but run a final check before the commercial release.",
]:
    story.append(P("• " + q))

# ------------------------------------------------------------------ build
out = os.path.join(ROOT, "docs", "Kings_of_the_Pitch_Bible.pdf")
doc = Doc(out, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=20 * mm,
          bottomMargin=16 * mm, title="Kings of the Pitch - World Bible", author="Kings of the Pitch")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")
doc.addPageTemplates([PageTemplate("cover", [frame], onPage=cover),
                      PageTemplate("main", [frame], onPage=deco)])
doc.multiBuild(story)
print("wrote", out)
