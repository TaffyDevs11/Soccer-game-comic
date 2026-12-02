# -*- coding: utf-8 -*-
"""Governing bodies, competitions, ranking rules, awards and calendar."""

SEASON = "2041/42"   # opening season of the story / game
STORY_YEAR = 2041

ORGS = [
    dict(id="wfa", name="World Football Assembly", abbr="WFA", level="Global - national teams",
         hq="Unity House, Addis Ababa, Ethiopia", founded=1959,
         about="Governs international (national-team) football. Founded in Addis Ababa in 1959 "
               "by newly independent African nations who were refused fair voting rights in the old "
               "world bodies. By the 2030s, African economic growth and the collapse of the old "
               "European media markets made the WFA the single global authority. Runs the World "
               "Crown and the Summit Cup."),
    dict(id="icfc", name="International Club Football Council", abbr="ICFC", level="Global - clubs",
         hq="Kigali Convention Spire, Kigali, Rwanda", founded=1971,
         about="Governs club football worldwide: the five-tier World League pyramid (Super Lions, "
               "Elephants, Eagles, Buffalo and Rhino leagues), the Association Cup, the Super Cup, the "
               "Kings Cup and the Winners Cup. Its club ranking table decides seeding for every draw."),
    dict(id="pafa", name="Pan-African Football Assembly", abbr="PAFA", level="Continental - Africa",
         hq="Johannesburg, South Africa", founded=1957,
         about="Africa's confederation and the most powerful continental body in the game. Runs the "
               "Ubuntu Cup, the African zone of World Crown qualifying and the Africa Club Cup."),
    dict(id="efa", name="European Football Alliance", abbr="EFA", level="Continental - Europe",
         hq="Lyon, France", founded=1954,
         about="Runs the Charlemagne Cup, the European zone of World Crown qualifying and the "
               "European Club Cup. Once the richest body in football, now rebuilding."),
    dict(id="apff", name="Asia-Pacific Football Federation", abbr="APFF",
         level="Continental - Asia (with Oceania for the Monsoon Cup)", hq="Kuala Lumpur, Malaysia",
         founded=1954,
         about="Runs the Monsoon Cup (with Australia and New Zealand as guests), Asian World Crown "
               "qualifying and the Asian Club Cup."),
    dict(id="ofa", name="Oceania Football Alliance", abbr="OFA", level="Continental - Oceania",
         hq="Wellington, New Zealand", founded=1966,
         about="Runs Oceania World Crown qualifying and the Oceania Club Cup. Its national teams play "
               "the Monsoon Cup through an agreement with the APFF."),
    dict(id="pafc", name="Pan-American Football Council", abbr="PAFC",
         level="Continental - North & South America", hq="Panama City, Panama", founded=1961,
         about="One council with two zones (North and South). Runs the Condor Cup, both American "
               "World Crown qualifying zones, the North American Club Cup and the South American "
               "Club Cup."),
]

# Brand colours: (primary, secondary, accent). ball = (name, description).
COMPS = [
 # ------------------------------------------------------------ CLUB
 dict(id="slL", name="Super Lions League", kind="league", scope="club", body="ICFC", tier=1, teams=18,
      colors=("#0B0B0B", "#F2B705", "#FFFFFF"), mark="lion",
      format="18 clubs, double round-robin (34 matchdays). 3 pts win / 1 draw. Bottom 3 relegated "
             "to the Elephants League.",
      trophy="The Pride Shield - a gold pentagon of crystal on a black marble block with a "
             "lion's head etched through it.",
      ball=("Pride", "White with black-gold mane-shaped swirls radiating from a pentagon.")),
 dict(id="slC", name="Pride Cup", kind="cup", scope="club", body="ICFC", tier=1, teams=18,
      colors=("#0B0B0B", "#F2B705", "#B22222"), mark="claw",
      format="Straight knockout for the 18 Super Lions clubs (2 preliminary ties, then last 16). "
             "Single match, extra time and penalties. Final at The Sphere.",
      trophy="A gold lion's claw gripping a silver ball.",
      ball=("Claw", "Black ball with three gold claw slashes.")),
 dict(id="elL", name="Elephants League", kind="league", scope="club", body="ICFC", tier=2, teams=22,
      colors=("#4A4A4A", "#C0A060", "#FFFFFF"), mark="elephant",
      format="22 clubs, double round-robin (42 matchdays). Top 3 promoted, bottom 3 relegated.",
      trophy="The Tusk - two curved ivory-white (resin) tusks crossing over a bronze globe.",
      ball=("Herd", "Grey and sand panels with a bronze stripe.")),
 dict(id="elC", name="Tusk Trophy", kind="cup", scope="club", body="ICFC", tier=2, teams=22,
      colors=("#4A4A4A", "#C0A060", "#2E7D32"), mark="tusk",
      format="Straight knockout for the 22 Elephants League clubs (6 preliminary ties, then last 16).",
      trophy="A single bronze tusk on a stone base.",
      ball=("Tusk", "White with sand-coloured curved panels.")),
 dict(id="eaL", name="Eagles League", kind="league", scope="club", body="ICFC", tier=3, teams=20,
      colors=("#1B3A6B", "#E0A100", "#FFFFFF"), mark="eagle",
      format="20 clubs, double round-robin (38 matchdays). Top 3 promoted, bottom 4 relegated.",
      trophy="The Eyrie - a silver eagle with spread wings above a nest of woven steel.",
      ball=("Eyrie", "Navy and gold feather-pattern panels.")),
 dict(id="eaC", name="Talon Cup", kind="cup", scope="club", body="ICFC", tier=3, teams=20,
      colors=("#1B3A6B", "#E0A100", "#C62828"), mark="talon",
      format="Straight knockout for the 20 Eagles League clubs (4 preliminary ties, then last 16).",
      trophy="A steel talon clutching a gold ball.",
      ball=("Talon", "White with navy talon marks.")),
 dict(id="buL", name="Buffalo League", kind="league", scope="club", body="ICFC", tier=4, teams=26,
      colors=("#5D4037", "#D7CCC8", "#FFFFFF"), mark="buffalo",
      format="26 clubs in two regional groups of 13 (West and East), double round-robin (24 "
             "matchdays). Top 2 of each group promoted (4). The 13th of each group is relegated; "
             "the two 12th-placed clubs meet in a play-off and the loser is also relegated (3).",
      trophy="The Horn - a pair of curved bronze buffalo horns forming a cup.",
      ball=("Stampede", "Brown and cream ball with hoof-print dots.")),
 dict(id="buC", name="Horn Cup", kind="cup", scope="club", body="ICFC", tier=4, teams=26,
      colors=("#5D4037", "#D7CCC8", "#FF8F00"), mark="horns",
      format="Straight knockout for the 26 Buffalo League clubs.",
      trophy="A bronze horn on a dark wooden plinth.",
      ball=("Horn", "Cream with brown curved horn panels.")),
 dict(id="rhL", name="Rhino League", kind="league", scope="club", body="ICFC", tier=5, teams=12,
      colors=("#455A64", "#B0BEC5", "#FFFFFF"), mark="rhino",
      format="12 clubs, double round-robin (22 matchdays). Top 3 promoted to the Buffalo League. "
             "As the open tier there is no relegation; the bottom club must win re-election at the "
             "ICFC congress (a story event).",
      trophy="The Charge - a stone rhino head on a steel base.",
      ball=("Armour", "Slate-grey plated panels.")),
 dict(id="rhC", name="Charge Cup", kind="cup", scope="club", body="ICFC", tier=5, teams=12,
      colors=("#455A64", "#B0BEC5", "#E53935"), mark="horn1",
      format="Straight knockout for the 12 Rhino League clubs.",
      trophy="A single steel rhino horn.",
      ball=("Charge", "White with a slate-grey arrow pattern.")),
 dict(id="asc", name="The Association Cup", kind="cup", scope="club", body="ICFC", teams=98,
      colors=("#C8102E", "#FFFFFF", "#9E9E9E"), mark="rings",
      format="Every club in the world. Single matches, no replays (extra time and penalties). Clubs "
             "from the same continent are kept apart until the round of 32. Semi-finals are played at "
             "neutral grounds; the final is at The Sphere. Oldest club competition in the game "
             "(first played 1913).",
      trophy="A silver trophy with a red-and-white glass ball held between two swept wings.",
      ball=("Heritage", "White with red concentric swirls - the cup's rings.")),
 dict(id="spc", name="Super Cup", kind="cup", scope="club", body="ICFC", teams=98,
      colors=("#0D47A1", "#FFFFFF", "#FFC107"), mark="bolt",
      format="Every club in the world in a complete open-draw knockout (no continental "
             "separation, unlike the Association Cup). Single matches; final at The Sphere.",
      trophy="A tall silver lightning bolt rising out of a globe.",
      ball=("Surge", "Blue and white with a yellow lightning flash.")),
 dict(id="kgc", name="Kings Cup", kind="cup", scope="club", body="ICFC", teams=34,
      colors=("#0F2C8C", "#E8B923", "#FFFFFF"), mark="crown",
      format="The most prestigious club competition. 34 qualified clubs in one league phase; each "
             "plays 8 matches (4 home, 4 away) and never meets a club from its own continent. "
             "1st-8th go straight to the last 16; 9th-24th play two-legged qualifying ties for the "
             "other 8 places (same-continent ties avoided where possible); 25th-34th are eliminated. "
             "Last 16, quarter-finals and semi-finals are two-legged; the final is one match at "
             "The Sphere.",
      trophy="The Crown - a silver cup whose rim is a gold crown, set on a black marble base. "
             "Winners wear miniature gold crowns on the podium.",
      ball=("Crown Jewel", "White with royal-blue star panels and a gold crown on each face.")),
 dict(id="afcc", name="Africa Club Cup", kind="cup", scope="club", body="PAFA", teams=24,
      colors=("#1B5E20", "#FFC107", "#B71C1C"), mark="africa",
      format="24 clubs in 6 groups of 4 (no two clubs from the same nation in a group). Top 2 and the "
             "4 best third-placed clubs reach the last 16. The 8 quarter-finalists qualify for the "
             "Kings Cup. All matches home and away.",
      trophy="A carved African blackwood trophy shaped like the continent, crowned with gold.",
      ball=("Sankofa", "Green, gold and red kente-weave pattern.")),
 dict(id="eucc", name="European Club Cup", kind="cup", scope="club", body="EFA", teams=20,
      colors=("#283593", "#FFFFFF", "#FFD54F"), mark="stars",
      format="20 clubs in 4 groups of 5 (no two clubs from the same nation in a group). Top 2 of each "
             "group reach the knockout rounds and qualify for the Kings Cup.",
      trophy="A silver laurel wreath around a sphere.",
      ball=("Laurel", "White with a navy laurel motif.")),
 dict(id="ascc", name="Asian Club Cup", kind="cup", scope="club", body="APFF", teams=20,
      colors=("#B71C1C", "#FFD600", "#FFFFFF"), mark="sun",
      format="20 clubs in 4 groups of 5 (no two clubs from the same nation in a group). Top 2 of each "
             "group reach the knockout rounds and qualify for the Kings Cup.",
      trophy="A gold sunburst on a jade base.",
      ball=("Sunrise", "Red rays on white.")),
 dict(id="sacc", name="South American Club Cup", kind="cup", scope="club", body="PAFC", teams=10,
      colors=("#004D40", "#FFC400", "#FFFFFF"), mark="condor",
      format="10 clubs in a league (home and away). Top 4 reach the semi-finals and qualify for the "
             "Kings Cup. Clubs from the same nation cannot both reach the last 4 (the lower one is "
             "replaced by the next eligible club).",
      trophy="A silver condor on an Andean stone peak.",
      ball=("Andes", "White with green mountain zig-zags.")),
 dict(id="nacc", name="North American Club Cup", kind="cup", scope="club", body="PAFC", teams=8,
      colors=("#0D47A1", "#E53935", "#FFFFFF"), mark="star",
      format="8 clubs in 2 groups of 4. Top 2 reach the last 4 and qualify for the Kings Cup. Clubs "
             "from the same nation cannot both reach the last 4.",
      trophy="A steel star on a granite column.",
      ball=("Meridian", "Blue and red meridian lines.")),
 dict(id="occc", name="Oceania Club Cup", kind="cup", scope="club", body="OFA", teams=4,
      colors=("#006064", "#80DEEA", "#FFFFFF"), mark="wave",
      format="4 clubs, straight knockout. Both finalists qualify for the Kings Cup. Clubs from the "
             "same nation are kept apart in the semi-finals.",
      trophy="A greenstone (pounamu) wave on a silver base.",
      ball=("Swell", "Teal wave pattern.")),
 dict(id="wnc", name="Winners Cup", kind="cup", scope="club", body="ICFC", teams=8,
      colors=("#212121", "#FFD700", "#C0C0C0"), mark="laurel",
      format="Pre-season showpiece: the 6 continental club champions + the Kings Cup winner + 1 host "
             "club. Straight knockout from the quarter-finals; final at The Sphere.",
      trophy="A gold-plated globe resting on eight silver pillars - one for each finalist.",
      ball=("Gilt", "Black with gold panels.")),
 # ------------------------------------------------------------ NATIONAL
 dict(id="wcr", name="World Crown", kind="cup", scope="national", body="WFA", teams=24,
      colors=("#4A148C", "#FFD700", "#FFFFFF"), mark="crown3",
      format="24 nations (23 qualifiers + host). 6 groups of 4; top 2 and the 4 best third-placed "
             "teams reach the last 16; then straight knockout. Final at The Sphere.",
      trophy="The Crown of Nations - a gold crown of 43 points, one for every member nation, "
             "resting on a lapis-blue globe.",
      ball=("Sovereign", "White with purple and gold crown points and a ring of 43 stars.")),
 dict(id="smt", name="Summit Cup", kind="cup", scope="national", body="WFA", teams=6,
      colors=("#263238", "#FF6F00", "#FFFFFF"), mark="peak",
      format="The 4 continental champions + the World Crown holder + 1 host nation. 2 groups of 3; "
             "top 2 reach the semi-finals, then knockout. If the World Crown holder is also a "
             "continental champion, the best losing semi-finalist of that continental cup takes the "
             "spot. Final at The Sphere.",
      trophy="A silver mountain peak with a gold flag at the summit.",
      ball=("Summit", "White with charcoal mountain peaks and an orange sun.")),
 dict(id="ubc", name="Ubuntu Cup", kind="cup", scope="national", body="PAFA", teams=12,
      colors=("#000000", "#FFC107", "#2E7D32"), mark="ubuntu",
      format="All 12 African nations. 2 groups of 6; top 4 reach the quarter-finals, then knockout. "
             "Winner qualifies for the Summit Cup and the World Crown.",
      trophy="Two hands clasped around a gold ball, carved in ebony and gold.",
      ball=("Ubuntu", "Black, gold and green interlocking-hands pattern.")),
 dict(id="chc", name="Charlemagne Cup", kind="cup", scope="national", body="EFA", teams=10,
      colors=("#1A237E", "#FFD54F", "#FFFFFF"), mark="shield",
      format="All 10 European nations. 2 groups of 5; top 4 reach the quarter-finals, then knockout. "
             "Winner qualifies for the Summit Cup and the World Crown.",
      trophy="A silver orb topped with a cross-hatched gold crown, after the legend of Charlemagne.",
      ball=("Orb", "Navy and gold heraldic panels.")),
 dict(id="msn", name="Monsoon Cup", kind="cup", scope="national", body="APFF", teams=12,
      colors=("#00695C", "#FFB300", "#FFFFFF"), mark="cloud",
      format="10 Asian nations + Australia and New Zealand. 2 groups of 6; top 4 reach the "
             "quarter-finals, then knockout. Winner qualifies for the Summit Cup and the World Crown.",
      trophy="A jade and gold rain-cloud trophy with silver raindrops.",
      ball=("Monsoon", "Teal and amber raindrop pattern.")),
 dict(id="cnd", name="Condor Cup", kind="cup", scope="national", body="PAFC", teams=9,
      colors=("#B71C1C", "#FFFFFF", "#1565C0"), mark="condor",
      format="5 South American + 4 North American nations. 3 groups of 3; top 2 + the 2 best "
             "third-placed teams reach the quarter-finals, then knockout. Winner qualifies for the "
             "Summit Cup and the World Crown.",
      trophy="A silver condor with wings spread over a ball.",
      ball=("Condor", "White with red feather panels.")),
 dict(id="wq_afr", name="World Crown Qualifying - Africa", kind="qual", scope="national", body="PAFA",
      teams=12, colors=("#4A148C", "#FFC107", "#FFFFFF"), mark="crown3",
      format="12 nations in 3 groups of 4. The top 5 (group winners, then best runners-up) join the "
             "Ubuntu Cup winner - 6 places. If the Ubuntu Cup winner finishes in a qualifying place, "
             "the next team qualifies.", trophy="-", ball=("Sovereign", "Qualifying edition.")),
 dict(id="wq_eur", name="World Crown Qualifying - Europe", kind="qual", scope="national", body="EFA",
      teams=9, colors=("#4A148C", "#FFC107", "#FFFFFF"), mark="crown3",
      format="The Charlemagne Cup winner is exempt. 9 nations in 3 groups of 3; the 3 group winners "
             "and the 2 best runners-up qualify - 6 places with the Charlemagne winner.",
      trophy="-", ball=("Sovereign", "Qualifying edition.")),
 dict(id="wq_asi", name="World Crown Qualifying - Asia", kind="qual", scope="national", body="APFF",
      teams=9, colors=("#4A148C", "#FFC107", "#FFFFFF"), mark="crown3",
      format="3 groups of 3 (the Monsoon Cup winner is exempt if Asian; if the winner was from "
             "Oceania, the lowest-ranked Asian nation sits out). Group winners qualify (3); the three "
             "runners-up play a one-day mini-league and the top one qualifies - 5 places with the "
             "Monsoon Cup winner.", trophy="-", ball=("Sovereign", "Qualifying edition.")),
 dict(id="wq_oce", name="World Crown Qualifying - Oceania", kind="qual", scope="national", body="OFA",
      teams=2, colors=("#4A148C", "#FFC107", "#FFFFFF"), mark="crown3",
      format="Australia v New Zealand, two legs. The winner qualifies.", trophy="-",
      ball=("Sovereign", "Qualifying edition.")),
 dict(id="wq_nam", name="World Crown Qualifying - North America", kind="qual", scope="national",
      body="PAFC", teams=4, colors=("#4A148C", "#FFC107", "#FFFFFF"), mark="crown3",
      format="League of 4, home and away. Top 2 qualify. If the Condor Cup winner is North "
             "American, the zone gains an extra place.", trophy="-",
      ball=("Sovereign", "Qualifying edition.")),
 dict(id="wq_sam", name="World Crown Qualifying - South America", kind="qual", scope="national",
      body="PAFC", teams=5, colors=("#4A148C", "#FFC107", "#FFFFFF"), mark="crown3",
      format="League of 5, home and away. Top 2 qualify and join the Condor Cup winner (Americas total "
             "5 places).", trophy="-", ball=("Sovereign", "Qualifying edition.")),
]

WC_ALLOCATION = [("Africa", 6, "Ubuntu Cup winner + 5"), ("Europe", 6, "Charlemagne Cup winner + 5"),
                 ("Asia", 5, "Monsoon Cup winner + 4"), ("Oceania", 1, "Play-off winner"),
                 ("Americas", 5, "Condor Cup winner + 2 North + 2 South"), ("Host", 1, "Host nation")]

HOST_RULE = ("If the host nation has already qualified, its place passes to the best-placed "
             "non-qualified team from the host's continent.")

CALENDAR = [
    ("Year 1 (2041)", "Continental national cups: Ubuntu Cup, Charlemagne Cup, Monsoon Cup, Condor Cup"),
    ("Year 2 (2042)", "World Crown qualifying in every zone"),
    ("Year 3 (2043)", "Summit Cup"),
    ("Year 4 (2044)", "World Crown"),
    ("Year 5 (2045)", "Rest year - no international tournament. Cycle restarts in 2046."),
    ("Every year (club)", "Aug-May: league seasons, tier cups, Association Cup, Super Cup, continental "
     "club cups (autumn) then Kings Cup (winter-spring). July: Winners Cup."),
]

# ---------------------------------------------------------------- RANKINGS
RANK_CLUB = {
    "Every match (all competitions)": "Win 3 - Draw 1 - Loss 0. The table resets to 0 every season.",
    "Kings Cup": "Winner +25, runner-up +18, losing semi-finalists +11, and +10 for every round "
                 "stage progressed (reaching the last 16 counts for the top 8; the 9th-24th qualifying ties do not count). "
                 "Match points (3/1/0) are added as normal.",
    "Continental club cups": "Winner +10, 2nd +8, 3rd +6, 4th +4.",
    "Super Lions League (final position)": "1st +23, 2nd +17, 3rd +15, 4th +13, 5th +10, 6th +8, "
                                            "7th +5, 8th +3, 9th +2, others 0.",
    "Elephants / Eagles / Buffalo / Rhino League": "1st +15, 2nd +13, 3rd +12, 4th +10, 5th +9, "
                                                  "6th +7, 7th +3, 8th +2, others 0.",
    "Super Cup": "Winner +20, runner-up +15, losing semi-finalists +10, losing quarter-finalists +8, "
                 "plus +5 for every round passed.",
    "Association Cup (added)": "Winner +15, runner-up +10, losing semi-finalists +7, losing "
                               "quarter-finalists +5, plus +2 for every round passed.",
    "Tier cups - Pride, Tusk, Talon, Horn, Charge (added)": "Winner +10, runner-up +7, losing "
                                                            "semi-finalists +5, plus +1 per round passed.",
    "Winners Cup (added)": "Winner +12, runner-up +8, losing semi-finalists +5, losing "
                           "quarter-finalists +3.",
}
KINGS_CUP_EXAMPLE = (
    "Unbeaten champion who finished in the top 8 (two-legged knockout): league phase 8 wins x 3 = 24; "
    "knockout 7 wins x 3 = 21 (last 16, QF and SF over two legs, plus the final); stages progressed "
    "x 10 = 50 (reaching the last 16, QF, SF and final, and winning it); winner bonus 25. "
    "Total 120 points. A club that came through the 9th-24th play-off also gets 3 points for each "
    "play-off win (2 wins = 6) but no +10 for reaching the last 16 that way: 24 + 6 + 21 + 40 + 25 = 116. "
    "(Your original example of 114 assumed single-match knockout ties.)")

RANK_NAT = {
    "Every match": "Win 3 - Draw 1 - Loss 0. Resets every season.",
    "World Crown": "Winner 30, 2nd 25, 3rd 23, 4th 20, quarter-final losers 15, last-16 losers 10, "
                   "group-stage exits 5, plus 8 for every round passed.",
    "Continental cups": "Winner 25, 2nd 20, 3rd 18, 4th 16, quarter-final losers 13, group-stage "
                        "exits 5 (added).",
    "Summit Cup": "Winner 20, 2nd 15, 3rd 10, 4th 5.",
}

# ---------------------------------------------------------------- AWARDS
AWARDS = dict(
    gala="NKOSI NIGHT",
    gala_about=("Held every January at The Sphere. 'Nkosi' means king in isiNdebele and isiZulu - "
                "in the world of Kings of the Pitch, the greatest player is crowned, not just "
                "awarded. The trophy is the Golden Nkosi: a hand-cast gold crown resting on a "
                "Matobo granite block, made each year by Bulawayo goldsmiths."),
    individual=[
        ("The Golden Nkosi", "Best player in the world"),
        ("The Nkosi Gloves", "Best goalkeeper"),
        ("The Nkosi Shield", "Best defender"),
        ("The Nkosi Baton", "Best midfielder"),
        ("The Nkosi Spear", "Best forward"),
        ("The Imbewu Award", "Best player aged 21 or under ('imbewu' = seed)"),
        ("The Induna Award", "Manager of the year ('induna' = commander / trusted adviser)"),
        ("The Induna Assistant", "Assistant coach of the year"),
        ("The Constellation XI", "World team of the year"),
    ],
    tournament=[
        "Player of the Tournament", "Top Scorer (Golden Boot)", "Top Assister (Playmaker Award)",
        "Golden Glove (most clean sheets)", "Team of the Tournament", "Manager of the Tournament",
    ],
    tournament_note="Given for every competition except World Crown qualifying.",
    judging=(
        "Every award is decided by the same published formula so the comic and the game always "
        "agree.  SCORE = 40% average match rating (0-10, from in-game performance) + 25% output "
        "(goals x 1.0, assists x 0.75, key chances created x 0.2; for defenders and keepers: clean "
        "sheets x 1.0, saves / tackles / interceptions per 90) + 20% team trophies (league title 10, "
        "Kings Cup 12, World Crown 12, continental cup 6, domestic cup 4, other 2) + 15% big-game "
        "impact (contributions in knockout matches and finals).  Minimum 50% of possible minutes "
        "played.  Managers: 40% points per game, 30% trophies, 20% over-performance against the "
        "squad's pre-season rating, 10% player development (minutes given to under-21s)."),
)
