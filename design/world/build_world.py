# -*- coding: utf-8 -*-
"""
Builds the complete Kings of the Pitch world database.

    python3 design/world/build_world.py

Outputs
    game/data/world.json                      - database used by the game
    design/world/out/world_full.json          - full database (bios, looks) for the PDF
    docs/Kings_of_the_Pitch_Register.xlsx     - Excel register

The generator is deterministic (fixed seed): the same data always produces
the same players. Change SEED only if you want a completely new register.
"""
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)

from clubs import CLUBS  # noqa: E402
from nations import N as NATIONS, CONTINENTS, ORDER as NAT_ORDER  # noqa: E402
from names import G, NAT_GROUPS, SKIN, BLOCKLIST  # noqa: E402
from characters import PLAYERS as HAND, STAFF as HAND_STAFF, LEGENDS, STORY_NOTE  # noqa: E402
import competitions as CP  # noqa: E402

SEED = 1908
rng = random.Random(SEED)

TEMPLATE = [("GK", 3), ("CB", 5), ("LB", 2), ("RB", 2), ("CDM", 3), ("CM", 4), ("CAM", 2),
            ("LM", 1), ("RM", 1), ("LW", 2), ("RW", 2), ("ST", 3)]
POS_ORDER = [p for p, _ in TEMPLATE]
POS_LINE = {"GK": "GK", "CB": "DEF", "LB": "DEF", "RB": "DEF", "CDM": "MID", "CM": "MID",
            "CAM": "MID", "LM": "MID", "RM": "MID", "LW": "FWD", "RW": "FWD", "ST": "FWD"}
POS_NAME = {"GK": "Goalkeeper", "CB": "Centre-back", "LB": "Left-back", "RB": "Right-back",
            "CDM": "Defensive midfielder", "CM": "Central midfielder", "CAM": "Attacking midfielder",
            "LM": "Left midfielder", "RM": "Right midfielder", "LW": "Left winger",
            "RW": "Right winger", "ST": "Striker"}
PROFILE = {  # pac sho pas dri def phy
    "CB": (-8, -25, -10, -15, 5, 4), "LB": (3, -18, -3, -3, 0, -2), "RB": (3, -18, -3, -3, 0, -2),
    "CDM": (-6, -12, 0, -5, 3, 3), "CM": (-3, -4, 3, 0, -6, 0), "CAM": (0, 0, 4, 4, -25, -8),
    "LM": (5, -4, 1, 2, -20, -6), "RM": (5, -4, 1, 2, -20, -6), "LW": (6, -1, -1, 4, -28, -8),
    "RW": (6, -1, -1, 4, -28, -8), "ST": (2, 4, -8, 0, -30, 2),
}
TIER_BASE = {1: 77, 2: 71, 3: 66, 4: 61, 5: 56}
HAIR_HEX = {"black": "#141110", "dark brown": "#3B2416", "brown": "#5A3A22", "light brown": "#8A6240",
            "blonde": "#D9B76A", "dirty blonde": "#B89A5E", "red": "#A8431E", "ginger": "#C0561F",
            "grey": "#9A9A9A", "bleached": "#E8D9A0"}
CONT_OF = {k: v[1] for k, v in NATIONS.items()}
TIER_NAMES = {1: "Super Lions League", 2: "Elephants League", 3: "Eagles League",
              4: "Buffalo League", 5: "Rhino League"}

used_names = set()


def wchoice(pairs):
    tot = sum(w for _, w in pairs)
    r = rng.uniform(0, tot)
    for v, w in pairs:
        r -= w
        if r <= 0:
            return v
    return pairs[-1][0]


def clamp(v, a, b):
    return max(a, min(b, v))


def make_name(nat):
    for _ in range(200):
        g = wchoice(NAT_GROUPS[nat])
        grp = G[g]
        f = rng.choice(grp["first"])
        last = rng.choice(grp["last"])
        if g == "rsa_coloured" and last == "Moyo-Johnson":
            continue  # reserved for the twins
        full = f"{f} {last}"
        plain = full.replace("é", "e").replace("á", "a").replace("ú", "u").replace("í", "i")
        if full in used_names or plain in BLOCKLIST or full in BLOCKLIST:
            continue
        used_names.add(full)
        return full, f, last, g
    raise RuntimeError("name pool exhausted for " + nat)


HAIR_STYLES_AFR = ["short crop", "buzz cut", "shaved head", "twists", "dreadlocks", "braids",
                   "high-top fade", "low fade", "small afro", "cornrows", "bleached twists"]
HAIR_STYLES_GEN = ["short crop", "buzz cut", "side part", "slicked back", "messy fringe",
                   "curly top", "man-bun", "long hair tied back", "fade with quiff", "shaved head",
                   "crew cut", "undercut"]
FACIAL = ["clean-shaven", "clean-shaven", "light stubble", "goatee", "full beard", "moustache",
          "trimmed beard"]
BUILDS = ["slim", "athletic", "athletic", "wiry", "stocky", "powerful", "lean"]
FEATURES = ["sleeve tattoo on the right arm", "headband", "scar above the left eye",
            "gold tooth", "wears long sleeves in all weather", "socks pulled over the knees",
            "neck tattoo", "always plays with taped wrists", "gap-toothed smile",
            "bright coloured boots", "freckles", "broken nose", "ear studs"]


def appearance(group, pos, age, skin=None, hair=None):
    grp = G[group]
    skin = skin or wchoice(grp["skin"])
    african = skin in ("deep brown", "dark brown", "medium brown")
    hc = hair or (rng.choice(grp["hair"]) if grp["hair"] else "black")
    if age >= 35 and rng.random() < 0.4:
        hc = "grey"
    style = rng.choice(HAIR_STYLES_AFR if african else HAIR_STYLES_GEN)
    if age > 33 and rng.random() < 0.25:
        style = "receding, cropped short"
    h = {"GK": (185, 198), "CB": (182, 196), "ST": (174, 193)}.get(pos, (166, 188))
    height = rng.randint(*h)
    eyes = rng.choice(grp["eyes"])
    look = f"{rng.choice(BUILDS).capitalize()} build, {skin} skin, {hc} hair ({style}), " \
           f"{rng.choice(FACIAL)}, {eyes} eyes"
    if rng.random() < 0.3:
        look += ", " + rng.choice(FEATURES)
    return dict(skin=skin, hair=hc, style=style, height=height, look=look)


def attrs(pos, ovr, pace=None):
    if pos == "GK":
        a = dict(pac=clamp(ovr - 15 + rng.randint(-5, 5), 30, 95),
                 sho=clamp(ovr - 40 + rng.randint(-5, 5), 15, 70),
                 pas=clamp(ovr - 18 + rng.randint(-6, 6), 30, 90),
                 dri=clamp(ovr - 25 + rng.randint(-6, 6), 25, 85),
                 dfn=clamp(ovr + rng.randint(-2, 3), 30, 99),   # shot stopping
                 phy=clamp(ovr - 5 + rng.randint(-5, 5), 30, 95))
    else:
        pr = PROFILE[pos]
        keys = ["pac", "sho", "pas", "dri", "dfn", "phy"]
        a = {k: clamp(ovr + pr[i] + rng.randint(-5, 5), 25, 99) for i, k in enumerate(keys)}
    if pace:
        a["pac"] = pace
    return a


def foreign_nat(club_nat):
    cont = CONT_OF[club_nat]
    if rng.random() < 0.55:
        pool = [n for n in NAT_ORDER if CONT_OF[n] == cont and n != club_nat]
    else:
        pool = [n for n in NAT_ORDER if n != club_nat]
    weights = [(n, 2.5 if CONT_OF[n] == "AFR" else 1.0) for n in pool]
    return wchoice(weights)


players = []
pid = [0]


def new_pid():
    pid[0] += 1
    return f"p{pid[0]:04d}"


def potential(age, ovr):
    if age <= 21:
        return clamp(ovr + rng.randint(6, 16), ovr, 95)
    if age <= 24:
        return clamp(ovr + rng.randint(2, 8), ovr, 94)
    return ovr


def add_hand(hp):
    nat = hp["nat"]
    grp_key = NAT_GROUPS[nat][0][0]
    for g, _ in NAT_GROUPS[nat]:
        if hp["name"].split()[-1] in G[g]["last"]:
            grp_key = g
    ap = appearance(grp_key, hp["pos"], hp["age"], hp.get("skin"), hp.get("hair"))
    ap["height"] = hp.get("h", ap["height"])
    ap["look"] = hp.get("look", ap["look"])
    used_names.add(hp["name"])
    pl = dict(id=new_pid(), name=hp["name"], short=short_name(hp["name"]), club=hp["club"], nat=nat,
              pos=hp["pos"], no=hp["no"], age=hp["age"], ovr=hp["ovr"],
              pot=max(hp["ovr"], potential(hp["age"], hp["ovr"])),
              foot=hp.get("foot", "Right" if rng.random() < 0.75 else "Left"),
              attrs=attrs(hp["pos"], hp["ovr"], hp.get("pace")), story=True,
              bio=hp.get("bio", ""), born=hp.get("born", ""), **ap)
    if hp["name"] == "Mandla Khumalo":
        pl["pot"] = 96
    if hp["name"] == "Dwight Moyo-Johnson":
        pl["attrs"].update(sho=98, pac=93, dri=94, phy=88)
    return pl


def short_name(full):
    if "'" in full:
        return full.split("'")[1]
    parts = full.split()
    if len(parts) >= 3 and parts[-2].lower() in ("van", "der", "de", "du", "el", "al"):
        return " ".join(parts[-3:]) if parts[-3].lower() in ("van",) else " ".join(parts[-2:])
    return parts[-1]


# ------------------------------------------------------------------ clubs
club_bias = {c["id"]: rng.uniform(-2.0, 2.0) for c in CLUBS}
club_bias["bgs"] = 2.5
club_bias["bgu"] = 3.0
club_bias["dkx"] = 3.0

for c in CLUBS:
    nat = c["country"]
    squad = [add_hand(hp) for hp in HAND if hp["club"] == c["id"]]
    base = TIER_BASE[c["tier"]] + club_bias[c["id"]]
    if CONT_OF[nat] == "AFR":
        base += 2
    dom_p = 0.68
    if c["id"] == "dkx":
        dom_p = 0.30
    elif c["tier"] == 1 and CONT_OF[nat] in ("EUR", "ASI", "NAM"):
        dom_p = 0.58
    elif c["tier"] >= 4:
        dom_p = 0.80
    for pos, n in TEMPLATE:
        have = [p for p in squad if p["pos"] == pos]
        for i in range(len(have), n):
            idx = i  # rank within position
            role = "starter" if idx == 0 or (pos in ("CB", "CM") and idx == 1) else \
                   ("rotation" if idx <= 2 else "bench")
            if pos == "GK":
                role = ["starter", "rotation", "youth"][min(idx, 2)]
            if role == "bench" and rng.random() < 0.4:
                role = "youth"
            if role == "starter":
                ovr = base + rng.uniform(3, 8); age = rng.randint(22, 32)
            elif role == "rotation":
                ovr = base + rng.uniform(-1, 4); age = rng.randint(20, 34)
            elif role == "bench":
                ovr = base + rng.uniform(-5, 1); age = rng.randint(19, 35)
            else:
                ovr = base + rng.uniform(-9, -3); age = rng.randint(18, 21)
            if pos == "GK" and role != "youth":
                age = clamp(age + rng.randint(0, 4), 18, 40)
            if role == "bench" and rng.random() < 0.03:
                age = rng.randint(37, 42)
            ovr = int(round(clamp(ovr, 45, 91)))
            pnat = nat if (pos == "GK" and idx < 2) or rng.random() < dom_p else foreign_nat(nat)
            full, f, last, g = make_name(pnat)
            ap = appearance(g, pos, age)
            squad.append(dict(id=new_pid(), name=full, short=short_name(full), club=c["id"],
                              nat=pnat, pos=pos, no=0, age=age, ovr=ovr, pot=potential(age, ovr),
                              foot="Left" if (pos in ("LB", "LM", "LW") and rng.random() < 0.7)
                              or rng.random() < 0.2 else "Right",
                              attrs=attrs(pos, ovr), story=False, bio="", born="", **ap))
    # shirt numbers
    taken = {p["no"] for p in squad if p["no"]}
    pref = {"GK": [1, 13, 31], "RB": [2, 22], "LB": [3, 23], "CB": [4, 5, 15, 16, 24],
            "CDM": [6, 14, 26], "CM": [8, 18, 20, 21], "CAM": [10, 19], "LM": [11, 17],
            "RM": [7, 27], "LW": [11, 17, 77], "RW": [7, 27, 70], "ST": [9, 29, 99]}
    for p_ in sorted(squad, key=lambda x: -x["ovr"]):
        if p_["no"]:
            continue
        for n in pref[p_["pos"]] + list(range(12, 60)):
            if n not in taken:
                p_["no"] = n
                taken.add(n)
                break
    squad.sort(key=lambda x: (POS_ORDER.index(x["pos"]), -x["ovr"]))
    players.extend(squad)


# ------------------------------------------------------------------ staff
FORMER = ["former centre-back", "former midfielder", "former winger", "former striker",
          "former full-back", "former goalkeeper", "never played professionally - a former "
          "teacher and analyst", "former youth-team coach"]
COACH_TRAITS = ["demanding and meticulous", "a calm motivator", "an emotional touchline "
                "presence", "a tactical innovator", "a pragmatic results man",
                "a famous developer of young players", "old-school and strict",
                "obsessed with set pieces"]


def gen_staff(nat, role, club_name, form, style=""):
    staff_nat = nat if rng.random() < 0.8 else foreign_nat(nat)
    full, f, last, g = make_name(staff_nat)
    age = rng.randint(40, 70) if role == "Manager" else rng.randint(33, 64)
    ap = appearance(g, "CM", age)
    look = ap["look"].replace(" build", " build").split(", ")
    look = ", ".join(look[:4]) + ", " + rng.choice(["tailored suit on match days",
                                                    "tracksuit on the touchline", "club scarf",
                                                    "flat cap", "rimless glasses",
                                                    "rolled-up sleeves", "puffer jacket"])
    bio = f"{rng.choice(FORMER).capitalize()}; {rng.choice(COACH_TRAITS)}."
    if role == "Manager":
        bio += f" Sets {club_name} up in a {form}."
    return dict(name=full, nat=staff_nat, age=age, role=role, look=look, bio=bio)


staff = {}
for c in CLUBS:
    hs = HAND_STAFF.get(c["id"])
    if hs:
        staff[c["id"]] = dict(manager=dict(hs["manager"], role="Manager"),
                              assistant=dict(hs["assistant"], role="Assistant coach"))
        used_names.add(hs["manager"]["name"]); used_names.add(hs["assistant"]["name"])
    else:
        staff[c["id"]] = dict(manager=gen_staff(c["country"], "Manager", c["name"], c["form"]),
                              assistant=gen_staff(c["country"], "Assistant coach", c["name"], c["form"]))

# ------------------------------------------------------------------ nations
QUOTA = {"GK": 3, "DEF": 9, "MID": 8, "FWD": 6}
NAT_FORMS = ["4-3-3", "4-2-3-1", "4-4-2", "3-5-2", "4-1-4-1", "4-4-2 (diamond)", "3-4-3"]
nations = []
for code in NAT_ORDER:
    name, cont, nick, home, away, stad, cap, bias = NATIONS[code]
    pool = sorted([p for p in players if p["nat"] == code], key=lambda x: -x["ovr"])
    squad = []
    for line, q in QUOTA.items():
        squad += [p["id"] for p in pool if POS_LINE[p["pos"]] == line][:q]
    if len(squad) < 26:
        squad += [p["id"] for p in pool if p["id"] not in squad][:26 - len(squad)]
    form = "4-4-2 (diamond)" if code == "ZIM" else rng.choice(NAT_FORMS)
    mgr = gen_staff(code, "Manager", name, form)
    mgr["nat"] = code if rng.random() < 0.85 else mgr["nat"]
    ast = gen_staff(code, "Assistant coach", name, form)
    if code == "ZIM":
        mgr = dict(name="Sithembiso 'Coach Sthe' Nyathi", nat="ZIM", age=62, role="Manager",
                   look="Stocky, bald, white goatee, always in the green national tracksuit.",
                   bio="Former Stone Kings captain. Picks Siyabonga up front and builds around "
                       "Mandla - but is he brave enough to trust a teenager?")
    if code == "RSA":
        mgr = dict(name="Johan Kruger", nat="RSA", age=57, role="Manager",
                   look="Tall, sun-weathered, silver hair swept back, khaki shorts in all weather.",
                   bio="Lured Dwight Moyo-Johnson to Amabutho as a teenager - the most "
                       "controversial call-up in African football.")
    fa = f"{name} Football Board"
    nations.append(dict(code=code, name=name, cont=cont, cont_name=CONTINENTS[cont], nick=nick,
                        home=home, away=away, stadium=stad, cap=cap, form=form, fa=fa,
                        manager=mgr, assistant=ast, squad=squad))

pmap = {p["id"]: p for p in players}


def strength(ids):
    top = sorted((pmap[i]["ovr"] for i in ids), reverse=True)[:11]
    return round(sum(top) / max(1, len(top)), 1)


for n in nations:
    n["rating"] = strength(n["squad"])
    for i in n["squad"]:
        pmap[i]["intl"] = True
club_list = []
for c in CLUBS:
    ids = [p["id"] for p in players if p["club"] == c["id"]]
    cc = dict(c)
    cc["nick"] = list(c["nick"])
    cc["continent"] = CONT_OF[c["country"]]
    cc["country_name"] = NATIONS[c["country"]][0]
    cc["league"] = TIER_NAMES[c["tier"]]
    cc["rating"] = strength(ids)
    cc["squad"] = ids
    cc["manager"] = staff[c["id"]]["manager"]
    cc["assistant"] = staff[c["id"]]["assistant"]
    cc["rival_name"] = next(x["name"] for x in CLUBS if x["id"] == c["rival"])
    club_list.append(cc)

# ------------------------------------------------------------------ colour names
CNAMES = {"white": "#FFFFFF", "off-white": "#F2F2F2", "black": "#111111", "charcoal": "#36454F",
          "slate grey": "#455A64", "grey": "#9E9E9E", "silver": "#A7A9AC", "red": "#D7141A",
          "scarlet": "#E31B23", "crimson": "#B5121B", "maroon": "#7B1F2B", "burgundy": "#7B1E3A",
          "orange": "#F28C28", "burnt orange": "#E04E1B", "amber": "#F2A900", "gold": "#D4A017",
          "yellow": "#FFD200", "lemon": "#FDEF42", "sand": "#C2A878", "tan": "#C0A060", "brown": "#8B5A2B",
          "chocolate": "#5D4037", "terracotta": "#B5432A", "bronze": "#A0522D", "olive": "#556B2F",
          "green": "#008751", "emerald": "#0B7A3B", "forest green": "#1B4D2E", "bottle green": "#1B5E20",
          "lime": "#97BC62", "teal": "#00A3AD", "turquoise": "#00A6D6", "sky blue": "#4FB3E8",
          "light blue": "#75AADB", "blue": "#0067B1", "royal blue": "#1C3F94", "navy": "#0B1F3A",
          "midnight blue": "#1D2B53", "purple": "#5B2A86", "violet": "#7F6A93", "pink": "#F48FB1",
          "magenta": "#E6007E", "cream": "#F2E8CF"}


def cname(hexc):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    best = min(CNAMES.items(), key=lambda kv: sum((a - b_) ** 2 for a, b_ in zip(
        (r, g, b), (int(kv[1][1:][i:i + 2], 16) for i in (0, 2, 4)))))
    return best[0]


PAT_TXT = {"plain": "plain {b} shirt with {t} trim", "band": "{b} shirt with a {t} chest band",
           "stripes": "{b} and {t} vertical stripes", "hoops": "{b} and {t} hoops",
           "sash": "{b} shirt with a {t} diagonal sash", "halves": "{b} and {t} halves",
           "pinstripe": "{b} shirt with {t} pinstripes", "chevron": "{b} shirt with a {t} chevron",
           "quarters": "{b} and {t} quarters"}


def kit_desc(k):
    return PAT_TXT[k[0]].format(b=cname(k[1]), t=cname(k[2])) + f", {cname(k[3])} shorts"


for c in club_list:
    c["home_desc"], c["away_desc"] = kit_desc(c["home"]), kit_desc(c["away"])
    c["colors_desc"] = ", ".join(dict.fromkeys(cname(x) for x in c["colors"]))
for n in nations:
    n["home_desc"], n["away_desc"] = kit_desc(n["home"]), kit_desc(n["away"])

# ------------------------------------------------------------------ write
full = dict(season=CP.SEASON, story_year=CP.STORY_YEAR, story_note=STORY_NOTE, legends=LEGENDS,
            continents=CONTINENTS, clubs=club_list, nations=nations, players=players,
            orgs=CP.ORGS, comps=CP.COMPS, calendar=CP.CALENDAR, rank_club=CP.RANK_CLUB,
            rank_nat=CP.RANK_NAT, kc_example=CP.KINGS_CUP_EXAMPLE, awards=CP.AWARDS,
            wc_alloc=CP.WC_ALLOCATION, host_rule=CP.HOST_RULE, tier_names=TIER_NAMES)
os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
with open(os.path.join(HERE, "out", "world_full.json"), "w", encoding="utf-8") as fh:
    json.dump(full, fh, ensure_ascii=False, indent=1)

# compact game database
game = dict(
    season=CP.SEASON,
    clubs=[dict(id=c["id"], name=c["name"], short=c["short"], country=c["country"],
                city=c["city"], tier=c["tier"], region=c.get("region", ""), cont=c["continent"],
                colors=c["colors"], home=c["home"], away=c["away"], stadium=c["stadium"],
                cap=c["cap"], form=c["form"], rival=c["rival"], rating=c["rating"],
                nick=c["nick"][0], manager=c["manager"]["name"], squad=c["squad"])
           for c in club_list],
    nations=[dict(code=n["code"], name=n["name"], cont=n["cont"], nick=n["nick"], home=n["home"],
                  away=n["away"], stadium=n["stadium"], form=n["form"], rating=n["rating"],
                  manager=n["manager"]["name"], squad=n["squad"]) for n in nations],
    players={p["id"]: dict(n=p["name"], s=p["short"], c=p["club"], nat=p["nat"], pos=p["pos"],
                           no=p["no"], age=p["age"], ovr=p["ovr"], a=[p["attrs"][k] for k in
                           ("pac", "sho", "pas", "dri", "dfn", "phy")], skin=SKIN[p["skin"]],
                           hair=HAIR_HEX.get(p["hair"], "#141110"), h=p["height"],
                           f=p["foot"][0]) for p in players},
    comps=[dict(id=c["id"], name=c["name"], kind=c["kind"], scope=c["scope"], teams=c["teams"],
                colors=c["colors"], tier=c.get("tier", 0), format=c["format"], body=c["body"],
                trophy=c["trophy"], ball=c["ball"][0]) for c in CP.COMPS],
)
gpath = os.path.join(ROOT, "game", "data")
os.makedirs(gpath, exist_ok=True)
with open(os.path.join(gpath, "world.json"), "w", encoding="utf-8") as fh:
    json.dump(game, fh, ensure_ascii=False, separators=(",", ":"))

print(f"clubs {len(club_list)}  nations {len(nations)}  players {len(players)}")
ages = [p["age"] for p in players]
print("age range", min(ages), max(ages), " top ratings:",
      sorted(((p["ovr"], p["name"]) for p in players), reverse=True)[:8])
short = [n["code"] for n in nations if len(n["squad"]) < 26]
print("nations with <26 players:", short)
