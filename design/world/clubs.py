# -*- coding: utf-8 -*-
"""
KINGS OF THE PITCH - Club register (source of truth).

Every club in the universe is defined here. The generator (build_world.py)
turns this into the game database (game/data/world.json), the Excel register
and the PDF bible.

Kit tuple: (pattern, base colour, trim/second colour, shorts colour)
patterns: plain, band, stripes, hoops, sash, halves, pinstripe, chevron, quarters
"""

C = []  # list of club dicts


def club(**k):
    C.append(k)


# ============================================================ TIER 1
# SUPER LIONS LEAGUE (18)

club(id="bgs", name="BG Stars", short="BGS", country="ZIM", city="Bulawayo", tier=1,
     founded=1908, nick=["The Stars", "Izinkanyezi", "The Constellation"],
     colors=("#D7141A", "#FFFFFF", "#111111"),
     home=("band", "#FFFFFF", "#D7141A", "#FFFFFF"),
     away=("band", "#111111", "#D7141A", "#111111"),
     stadium="The BG Constellation", cap=62000,
     stad="An angular white-concrete bowl rising out of open savannah 14 km outside Bulawayo. "
          "Eight red steel buttress fins hold up a cantilevered roof; acacia and baobab trees "
          "ring the car parks and the Matobo hills sit on the horizon.",
     rival="bgu", form="4-4-2 (diamond)",
     style="Possession through a midfield diamond; the No.10 is the heartbeat.",
     hist="Founded by railway workers in the Makokoba yards in 1908, BG Stars are the oldest "
          "club in the Super Lions League and the soul of Matabeleland football. The club's "
          "'Constellation' nickname comes from the 1962 side whose eleven players were each "
          "named after a star by a radio commentator. Relegated once (2009), they rebuilt "
          "through their academy and moved to the BG Constellation in 2034.")

club(id="bgu", name="BG United", short="BGU", country="ZIM", city="Harare", tier=1,
     founded=1931, nick=["United", "The Fortress", "Sky Blues"],
     colors=("#4FB3E8", "#FFFFFF", "#111111"),
     home=("band", "#FFFFFF", "#4FB3E8", "#FFFFFF"),
     away=("band", "#111111", "#4FB3E8", "#111111"),
     stadium="BG Fortress", cap=58000,
     stad="A tight, steep rectangular fortress in Mbare, Harare, built over the old market "
          "terraces. Four corner towers shaped like rook battlements, sky-blue cladding and "
          "a roof that traps noise so well visiting teams call it 'the drum'.",
     rival="bgs", form="4-3-3 (wide)",
     style="Wing-based, attack-minded; full-backs overlap and wingers stay chalk-wide.",
     hist="Formed in 1931 when a group of Bulawayo players moved to Harare and split from BG "
          "Stars after a dispute over wages - the root of the fiercest rivalry in world "
          "football. United were rebuilt with mining money in the 2030s and now attract "
          "stars from across the continent, including the world's best striker.")

club(id="dkx", name="Dubai Kings XI", short="DKX", country="UAE", city="Dubai", tier=1,
     founded=2029, nick=["The Kings", "The XI", "Al-Muluk"],
     colors=("#F5C400", "#111111", "#FFFFFF"),
     home=("stripes", "#F5C400", "#111111", "#111111"),
     away=("stripes", "#1E9E4A", "#FFFFFF", "#111111"),
     stadium="The King Dome", cap=55000,
     stad="A gold-and-black domed arena standing alone in the dunes south of the city. The "
          "retractable roof opens like a crown at dusk; the approach is a 2 km avenue of palms "
          "lit at night.",
     rival="adf", form="4-2-3-1",
     style="Expensive, technical and patient - they buy stars and let them play.",
     hist="The youngest club in the top flight. Founded in 2029 by a consortium of Gulf "
          "investors, Kings XI climbed four tiers in eight seasons by buying the best players "
          "money could reach. Loved by neutrals for their football, distrusted by purists for "
          "their wallet.")

club(id="kad", name="Kumasi Adinkra", short="KAD", country="GHA", city="Kumasi", tier=1,
     founded=1926, nick=["The Symbols", "Sankofa Boys"],
     colors=("#E0A100", "#0B6B3A", "#111111"),
     home=("plain", "#E0A100", "#0B6B3A", "#0B6B3A"),
     away=("sash", "#0B6B3A", "#E0A100", "#0B6B3A"),
     stadium="Sankofa Park", cap=50000,
     stad="A bowl in the heart of Kumasi whose outer wall is cast with giant Adinkra symbols. "
          "The south stand is a single sweeping terrace known as 'the stool'.",
     rival="egr", form="4-3-3",
     style="High-energy pressing with quick vertical passing.",
     hist="Named after the Adinkra symbols of the Asante, each player's shirt carries a symbol "
          "chosen at signing. Five-time African club champions, they carry the motto 'Sankofa' - "
          "go back and fetch what you left behind.")

club(id="egr", name="Egoli Reef", short="EGR", country="RSA", city="Johannesburg", tier=1,
     founded=1936, nick=["The Reef", "Amagolide"],
     colors=("#111111", "#D4A017", "#FFFFFF"),
     home=("plain", "#111111", "#D4A017", "#111111"),
     away=("hoops", "#D4A017", "#111111", "#FFFFFF"),
     stadium="Reef Shaft Stadium", cap=70000,
     stad="Built on a reclaimed gold mine; a black steel headgear tower stands over the north "
          "end and the stands are clad in rust-gold panels.",
     rival="cse", form="4-2-3-1",
     style="Physical, direct, deadly from set pieces.",
     hist="The miners' club of the Witwatersrand. Egoli Reef have the biggest fan base in "
          "southern Africa and a trophy room to match. Their Soweto academy has produced more "
          "internationals than any other in the country.")

club(id="crh", name="Cairo Horus", short="CHO", country="EGY", city="Cairo", tier=1,
     founded=1911, nick=["The Falcons", "Horus"],
     colors=("#1C3F94", "#D4A017", "#FFFFFF"),
     home=("plain", "#1C3F94", "#D4A017", "#FFFFFF"),
     away=("chevron", "#FFFFFF", "#1C3F94", "#1C3F94"),
     stadium="The Eye of Horus", cap=74000,
     stad="An oval arena near Giza with a falcon-wing roof; the floodlights form the outline of "
          "the Eye of Horus when seen from the air.",
     rival="kad", form="4-1-4-1",
     style="Disciplined, compact, lethal on the counter.",
     hist="One of Africa's founding giants, Cairo Horus won the first ever Kings Cup in 1972. "
          "Their crest - the falcon god Horus - is one of the most recognised badges in the game.")

club(id="mhv", name="Manchester Hive", short="MHV", country="ENG", city="Manchester", tier=1,
     founded=1884, nick=["The Bees", "The Hive", "Worker Bees"],
     colors=("#F2B705", "#1A1A1A", "#FFFFFF"),
     home=("hoops", "#F2B705", "#1A1A1A", "#1A1A1A"),
     away=("plain", "#FFFFFF", "#F2B705", "#FFFFFF"),
     stadium="The Comb", cap=61000,
     stad="A red-brick and steel stadium on the site of an old cotton mill; the roof is a "
          "lattice of hexagonal panels.",
     rival="shw", form="4-4-2",
     style="Work-rate first; relentless pressing in banks of four.",
     hist="Founded by cotton-mill workers who took the city's worker-bee symbol as their own. "
          "The last English club still in the Super Lions League, the Hive are proud, stubborn "
          "and always hard to beat at The Comb.")

club(id="gra", name="Granada Alhambra", short="GRA", country="ESP", city="Granada", tier=1,
     founded=1921, nick=["Los Nazaríes", "The Red Fort"],
     colors=("#A3201C", "#E8C77A", "#FFFFFF"),
     home=("plain", "#A3201C", "#E8C77A", "#FFFFFF"),
     away=("halves", "#E8C77A", "#A3201C", "#A3201C"),
     stadium="Estadio Sierra Nevada", cap=48000,
     stad="Terracotta stands with Moorish arches beneath the main stand; the snow-capped "
          "Sierra Nevada fills the view from the east end.",
     rival="hrc", form="4-3-3",
     style="Short passing, positional play, patience.",
     hist="Named after the red fortress of the Nasrid kings, Granada Alhambra rose to "
          "prominence when the old Spanish giants faded financially. Their tiki-taka "
          "academy, 'La Escuela', is copied across the world.")

club(id="rgl", name="Ruhr Glückauf", short="RGL", country="GER", city="Gelsenkirchen", tier=1,
     founded=1904, nick=["Die Kumpel", "The Miners"],
     colors=("#1B5E20", "#FFFFFF", "#111111"),
     home=("plain", "#1B5E20", "#FFFFFF", "#FFFFFF"),
     away=("band", "#FFFFFF", "#1B5E20", "#111111"),
     stadium="Zeche Arena", cap=63000,
     stad="Built inside the shell of a closed coal-mine; the old pithead winding wheel turns "
          "above the main entrance on match days.",
     rival="hhh", form="4-2-3-1",
     style="Gegenpress - win it back within five seconds.",
     hist="Named after the miners' greeting 'Glück auf!' (good luck, come back up). Miners "
          "built the club, the ground and its culture of never giving up.")

club(id="fir", name="Firenze Rinascimento", short="FIR", country="ITA", city="Florence", tier=1,
     founded=1912, nick=["I Gigli", "The Lilies", "Il Rinascimento"],
     colors=("#5B2A86", "#FFFFFF", "#C9A227"),
     home=("plain", "#5B2A86", "#C9A227", "#FFFFFF"),
     away=("pinstripe", "#FFFFFF", "#5B2A86", "#5B2A86"),
     stadium="Stadio del Giglio", cap=46000,
     stad="Renaissance-inspired arcades of pale stone surround the pitch; a copper dome sits "
          "over the main stand.",
     rival="nve", form="3-5-2",
     style="Catenaccio roots with modern wing-backs.",
     hist="The club of the lily, Florence's ancient symbol. Firenze are artists and "
          "defenders in equal measure, famous for producing world-class centre-backs.")

club(id="plu", name="Paris Lutèce", short="PLU", country="FRA", city="Paris", tier=1,
     founded=1897, nick=["Les Lutéciens", "The Island"],
     colors=("#0A2A5E", "#C8102E", "#FFFFFF"),
     home=("band", "#0A2A5E", "#C8102E", "#0A2A5E"),
     away=("plain", "#F2F2F2", "#0A2A5E", "#F2F2F2"),
     stadium="Stade de l'Île", cap=60000,
     stad="A riverside stadium on the Seine with a glass roof and a stand that floats over the "
          "water on piers.",
     rival="bko", form="4-3-3",
     style="Fluid front three; speed and flair.",
     hist="Named after Lutetia, the Roman settlement on the Île de la Cité. The capital's "
          "oldest club survived the European financial collapse by selling its stars to African "
          "giants and rebuilding from its suburbs.")

club(id="trj", name="Tokyo Raijin", short="TRJ", country="JPN", city="Tokyo", tier=1,
     founded=1952, nick=["Thunder Gods", "Raijin"],
     colors=("#1D2B53", "#FFD100", "#FFFFFF"),
     home=("chevron", "#1D2B53", "#FFD100", "#1D2B53"),
     away=("plain", "#FFFFFF", "#1D2B53", "#FFFFFF"),
     stadium="Kaminari Stadium", cap=65000,
     stad="A futuristic white arena on Tokyo Bay; lightning-bolt LED strips run up the roof "
          "supports and flash after every home goal.",
     rival="otg", form="4-2-3-1",
     style="Precise, technical, tireless.",
     hist="Named after the Shinto god of thunder, Raijin are Asia's most successful club. Their "
          "drum-beating supporters are among the loudest in the world.")

club(id="spr", name="Shanghai Pearl", short="SPE", country="CHN", city="Shanghai", tier=1,
     founded=1994, nick=["The Pearl", "Pearl of the Orient"],
     colors=("#B5121B", "#F4F1EA", "#D4A017"),
     home=("plain", "#B5121B", "#D4A017", "#B5121B"),
     away=("plain", "#F4F1EA", "#B5121B", "#F4F1EA"),
     stadium="Huangpu Arena", cap=68000,
     stad="A pearl-white ovoid stadium beside the Huangpu River, its skin glowing pink at night.",
     rival="xtc", form="4-4-2",
     style="Balanced, well-drilled, strong in the air.",
     hist="Shanghai's flagship club, built on the city's port wealth. Their 2038 Kings Cup "
          "semi-final run made them national heroes.")

club(id="atp", name="Atlanta Phoenix", short="ATP", country="USA", city="Atlanta", tier=1,
     founded=1996, nick=["The Phoenix", "The Risers"],
     colors=("#E04E1B", "#1B1B1B", "#FFFFFF"),
     home=("sash", "#1B1B1B", "#E04E1B", "#1B1B1B"),
     away=("plain", "#FFFFFF", "#E04E1B", "#FFFFFF"),
     stadium="Ember Field", cap=71000,
     stad="A black-and-ember stadium with a roof of feather-shaped panels that open like wings.",
     rival="byc", form="4-3-3",
     style="Athletic, transitional, loves a shootout.",
     hist="Named after the city's symbol of rising from the ashes. Built by the African-American "
          "community of Atlanta, the club has strong ties to African football and scouts heavily "
          "in West Africa.")

club(id="tnc", name="Tenochtitlan", short="TEN", country="MEX", city="Mexico City", tier=1,
     founded=1919, nick=["Los Mexicas", "The Lake Eagles"],
     colors=("#006847", "#C8102E", "#FFFFFF"),
     home=("plain", "#006847", "#FFFFFF", "#FFFFFF"),
     away=("chevron", "#FFFFFF", "#C8102E", "#C8102E"),
     stadium="Estadio Templo Mayor", cap=87000,
     stad="A vast stepped bowl modelled on an Aztec pyramid, its stands rising in terraces of "
          "carved stone.",
     rival="mls", form="4-4-2",
     style="Fast wide play and fearless shooting.",
     hist="Named after the island city of the Mexica, founded where an eagle landed on a cactus "
          "devouring a serpent. The biggest club in North America by attendance.")

club(id="pal", name="Palmares", short="PAL", country="BRA", city="Recife", tier=1,
     founded=1915, nick=["Os Quilombolas", "Zumbi's Men"],
     colors=("#000000", "#FFD200", "#0A8F3C"),
     home=("stripes", "#FFD200", "#000000", "#000000"),
     away=("plain", "#0A8F3C", "#FFD200", "#FFFFFF"),
     stadium="Arena Serra da Barriga", cap=55000,
     stad="An open bowl surrounded by palm trees, with a mural of Zumbi dos Palmares across the "
          "outer wall.",
     rival="rgu", form="4-2-2-2",
     style="Joyful, improvised, all-out attack.",
     hist="Named after the Quilombo dos Palmares, the free settlement of escaped enslaved "
          "Africans led by Zumbi. Palmares are the most Afro-Brazilian club in the game and play "
          "with capoeira swagger.")

club(id="rdp", name="Río de la Plata", short="RDP", country="ARG", city="Buenos Aires", tier=1,
     founded=1901, nick=["Los Plateados", "The Silvers"],
     colors=("#A7A9AC", "#0B1F3A", "#FFFFFF"),
     home=("pinstripe", "#E5E7EA", "#0B1F3A", "#0B1F3A"),
     away=("plain", "#0B1F3A", "#A7A9AC", "#0B1F3A"),
     stadium="La Bombonera de Plata", cap=57000,
     stad="A steep, three-sided stadium with a vertical main stand that shakes when the crowd "
          "jumps.",
     rival="ufm", form="4-3-1-2",
     style="Street-football skill and a ruthless edge.",
     hist="Argentina takes its name from 'argentum' - silver - and so did this club, founded by "
          "dockers on the river of silver. Masters of the playmaker and the dark arts.")

club(id="eld", name="El Dorado", short="ELD", country="COL", city="Bogotá", tier=1,
     founded=1938, nick=["Los Dorados", "The Golden Men"],
     colors=("#D4A017", "#002A5C", "#FFFFFF"),
     home=("plain", "#D4A017", "#002A5C", "#002A5C"),
     away=("plain", "#002A5C", "#D4A017", "#002A5C"),
     stadium="Estadio Guatavita", cap=52000,
     stad="A high-altitude stadium named after the sacred lake; a gold-leaf raft sculpture stands "
          "at the entrance.",
     rival="cmh", form="4-2-3-1",
     style="Technical and rhythmic, built around a classic 10.",
     hist="Named after the Muisca legend of the golden chief who covered himself in gold dust "
          "and dived into Lake Guatavita. Bogotá's pride.")

# ============================================================ TIER 2
# ELEPHANTS LEAGUE (22)

club(id="gpu", name="Gaborone Pula", short="GPU", country="BOT", city="Gaborone", tier=2,
     founded=1966, nick=["The Rainmakers", "Pula"],
     colors=("#6CACE4", "#111111", "#FFFFFF"),
     home=("plain", "#6CACE4", "#111111", "#111111"),
     away=("band", "#FFFFFF", "#6CACE4", "#FFFFFF"),
     stadium="Kgotla Grounds", cap=28000, rival="okd", form="4-4-2",
     stad="Low, wide stands under shade sails; the main stand is styled on a traditional kgotla "
          "meeting place.",
     style="Organised, patient, hard to break down.",
     hist="Founded the year Botswana won independence, Pula takes its name from the national "
          "motto - rain - the most precious thing in the Kalahari.")

club(id="nkf", name="Nairobi Kifaru", short="NKF", country="KEN", city="Nairobi", tier=2,
     founded=1948, nick=["Kifaru", "The Rhinos"],
     colors=("#7A1E1E", "#1A1A1A", "#FFFFFF"),
     home=("halves", "#7A1E1E", "#1A1A1A", "#1A1A1A"),
     away=("plain", "#FFFFFF", "#7A1E1E", "#FFFFFF"),
     stadium="Ngong Hills Arena", cap=36000, rival="mpw", form="4-3-3",
     stad="Built on the edge of Nairobi National Park; giraffes are sometimes visible from the "
          "upper tier.",
     style="Powerful, high-tempo running game.",
     hist="Kifaru - Swahili for rhino - charge at opponents for 90 minutes. Their marathon-fit "
          "squads are famous for late goals.")

club(id="kin", name="Kigali Intore", short="KIN", country="RWA", city="Kigali", tier=2,
     founded=1963, nick=["The Chosen", "Intore"],
     colors=("#00A1DE", "#FAD201", "#20603D"),
     home=("plain", "#00A1DE", "#FAD201", "#00A1DE"),
     away=("sash", "#FAD201", "#20603D", "#20603D"),
     stadium="Nyamirambo Stadium", cap=30000, rival="msv", form="4-2-3-1",
     stad="A clean modern stadium on a hillside overlooking Kigali's thousand hills.",
     style="Rhythmic, precise build-up.",
     hist="Named after the Intore - 'the chosen ones' - the royal warrior-dancers of Rwanda. "
          "Players perform a short intore step after big wins.")

club(id="lkd", name="Luanda Kianda", short="LKI", country="ANG", city="Luanda", tier=2,
     founded=1937, nick=["Kianda", "Spirits of the Bay"],
     colors=("#003B6F", "#E31B23", "#FFFFFF"),
     home=("plain", "#003B6F", "#E31B23", "#003B6F"),
     away=("plain", "#E31B23", "#003B6F", "#111111"),
     stadium="Estádio da Ilha", cap=40000, rival="lbr", form="4-4-2",
     stad="On the Ilha de Luanda peninsula; sea spray reaches the front rows on windy nights.",
     style="Flair down the flanks, kizomba rhythm.",
     hist="Named after Kianda, the water spirit of Luanda Bay honoured by fishermen. Their "
          "supporters throw flowers into the bay before cup finals.")

club(id="kmr", name="Kingston Maroons", short="KMA", country="JAM", city="Kingston", tier=2,
     founded=1945, nick=["The Maroons", "Nanny's Army"],
     colors=("#7B1F2B", "#FFB81C", "#000000"),
     home=("plain", "#7B1F2B", "#FFB81C", "#000000"),
     away=("plain", "#FFB81C", "#000000", "#000000"),
     stadium="Blue Mountain Park", cap=27000, rival="mbt", form="4-3-3",
     stad="Compact and loud, with sound-system towers at each corner and the Blue Mountains behind.",
     style="Pace, power and swagger.",
     hist="Named after the Maroons, Africans who escaped slavery and won their freedom in the "
          "mountains under Nanny of the Maroons, Jamaica's national heroine.")

club(id="byc", name="Bayou City", short="BYC", country="USA", city="Houston", tier=2,
     founded=2004, nick=["The Bayou", "Mission Control"],
     colors=("#0B3C5D", "#F26B21", "#FFFFFF"),
     home=("plain", "#0B3C5D", "#F26B21", "#0B3C5D"),
     away=("band", "#FFFFFF", "#F26B21", "#FFFFFF"),
     stadium="Launchpad Stadium", cap=45000, rival="atp", form="4-4-2",
     stad="A modern stadium shaped like a launch gantry, near the space centre.",
     style="Data-driven and direct.",
     hist="Houston's club, closely linked to the space industry. Every home goal is greeted with "
          "a mission-control style countdown from the stadium announcer.")

club(id="cpc", name="Cusco Pachacútec", short="CPA", country="PER", city="Cusco", tier=2,
     founded=1927, nick=["Los Incas", "Sons of the Sun"],
     colors=("#C8102E", "#FFFFFF", "#D4A017"),
     home=("sash", "#FFFFFF", "#C8102E", "#FFFFFF"),
     away=("plain", "#D4A017", "#C8102E", "#C8102E"),
     stadium="Estadio Inti Raymi", cap=42000, rival="nzl", form="4-4-2",
     stad="3,400 m above sea level, with stone walls built in Inca style; visiting teams fear "
          "the altitude.",
     style="Relentless at altitude, controlled on the road.",
     hist="Named after Pachacútec, the emperor who turned Cusco into the heart of an empire. "
          "Nearly unbeatable at home.")

club(id="slt", name="Santiago Lautaro", short="SLA", country="CHI", city="Santiago", tier=2,
     founded=1925, nick=["Los Toquis", "The Strategists"],
     colors=("#002F6C", "#FFFFFF", "#D52B1E"),
     home=("plain", "#FFFFFF", "#002F6C", "#002F6C"),
     away=("plain", "#D52B1E", "#002F6C", "#002F6C"),
     stadium="Estadio Cordillera", cap=47000, rival="vas", form="3-4-3",
     stad="Wide-open bowl with the Andes filling the skyline in every direction.",
     style="Brave, pressing, three at the back.",
     hist="Named after Lautaro, the young Mapuche war leader who learned his enemy's tactics and "
          "turned them against them. A club of tacticians.")

club(id="rgu", name="Rio Guanabara", short="RGU", country="BRA", city="Rio de Janeiro", tier=2,
     founded=1902, nick=["A Baía", "The Bay"],
     colors=("#00539F", "#FFFFFF", "#FFCC29"),
     home=("hoops", "#00539F", "#FFFFFF", "#FFFFFF"),
     away=("plain", "#FFCC29", "#00539F", "#00539F"),
     stadium="Estádio Pão de Açúcar", cap=60000, rival="pal", form="4-3-3",
     stad="On the shore of Guanabara Bay with Sugarloaf Mountain rising behind the north stand.",
     style="Beach-football flair.",
     hist="One of Brazil's oldest clubs, named after the bay the city was built around. Fallen "
          "giants hungry for a return to the top tier.")

club(id="krb", name="Kolkata Royal Bengal", short="KRB", country="IND", city="Kolkata", tier=2,
     founded=1889, nick=["The Tigers", "Royal Bengal"],
     colors=("#F28C28", "#111111", "#FFFFFF"),
     home=("stripes", "#F28C28", "#111111", "#111111"),
     away=("plain", "#FFFFFF", "#F28C28", "#FFFFFF"),
     stadium="Hooghly Ground", cap=68000, rival="kkl", form="4-4-2",
     stad="An enormous old ground on the banks of the Hooghly; the 'tiger stand' is the steepest "
          "in Asia.",
     style="Passionate, physical, crowd-driven.",
     hist="India's oldest club, from the city that has always been the home of Indian football. "
          "Their 1911 barefoot victory over a colonial regiment is part of national folklore.")

club(id="hgt", name="Hanoi Golden Turtle", short="HGT", country="VIE", city="Hanoi", tier=2,
     founded=1956, nick=["The Golden Turtle", "Rùa Vàng"],
     colors=("#DA251D", "#FFCD00", "#FFFFFF"),
     home=("plain", "#DA251D", "#FFCD00", "#DA251D"),
     away=("plain", "#FFCD00", "#DA251D", "#DA251D"),
     stadium="Hoàn Kiếm Stadium", cap=40000, rival="smk", form="4-2-3-1",
     stad="Built beside a lake, with a turtle-shell roof of overlapping red panels.",
     style="Quick, compact, counter-attacking.",
     hist="Named after the legend of the Golden Turtle who took back the magic sword at Hoàn "
          "Kiếm Lake. A club that believes in returning stronger.")

club(id="rnj", name="Riyadh Najd", short="RNJ", country="KSA", city="Riyadh", tier=2,
     founded=1957, nick=["Hawks of Najd", "Al-Saqr"],
     colors=("#006C35", "#FFFFFF", "#D4A017"),
     home=("plain", "#006C35", "#FFFFFF", "#FFFFFF"),
     away=("plain", "#FFFFFF", "#006C35", "#006C35"),
     stadium="Diriyah Arena", cap=62000, rival="jab", form="4-2-3-1",
     stad="Mud-brick-coloured walls inspired by historic Diriyah, with a cooled bowl inside.",
     style="Technical and patient.",
     hist="The club of the Najd plateau, rich, ambitious and desperate to reach the top tier "
          "before their Gulf neighbours.")

club(id="shc", name="Seoul Haechi", short="SHC", country="KOR", city="Seoul", tier=2,
     founded=1983, nick=["Haechi", "The Guardians"],
     colors=("#0047A0", "#CD2E3A", "#FFFFFF"),
     home=("plain", "#0047A0", "#CD2E3A", "#0047A0"),
     away=("plain", "#FFFFFF", "#CD2E3A", "#FFFFFF"),
     stadium="Gwanghwamun Stadium", cap=66000, rival="bic", form="4-4-2",
     stad="A sleek bowl whose gate is guarded by two stone Haechi statues.",
     style="Tireless pressing and quick combinations.",
     hist="Named after the Haechi, the mythical lion-dog guardian of justice and the symbol of "
          "Seoul.")

club(id="kwd", name="Kraków Wawel Dragons", short="KWD", country="POL", city="Kraków", tier=2,
     founded=1906, nick=["Smoki", "The Dragons"],
     colors=("#1E7A3C", "#FFFFFF", "#C8102E"),
     home=("plain", "#1E7A3C", "#C8102E", "#FFFFFF"),
     away=("plain", "#FFFFFF", "#1E7A3C", "#FFFFFF"),
     stadium="Smocza Jama", cap=33000, rival="wsy", form="4-4-2",
     stad="'The Dragon's Den' - a tight stadium below Wawel Hill; the fans light green flares "
          "at kick-off.",
     style="Tough, direct, unforgiving.",
     hist="Named after the Wawel Dragon of Kraków legend, slain by a cobbler's cunning. Their "
          "rivalry with Warsaw Syrenka is the Polish derby.")

club(id="wsy", name="Warszawa Syrenka", short="WSY", country="POL", city="Warsaw", tier=2,
     founded=1911, nick=["Syrenki", "The Mermaids"],
     colors=("#C8102E", "#FFFFFF", "#D4A017"),
     home=("halves", "#C8102E", "#FFFFFF", "#FFFFFF"),
     away=("plain", "#1A1A1A", "#C8102E", "#1A1A1A"),
     stadium="Stadion Wisła", cap=58000, rival="kwd", form="4-2-3-1",
     stad="A huge basket-weave stadium on the Vistula's east bank.",
     style="Disciplined and powerful in the air.",
     hist="Named after the armed mermaid who protects Warsaw. A capital club with a fortress "
          "mentality.")

club(id="mfb", name="Moskva Firebird", short="MFB", country="RUS", city="Moscow", tier=2,
     founded=1923, nick=["Zhar-Ptitsa", "Firebirds"],
     colors=("#D2141E", "#F5A623", "#FFFFFF"),
     home=("plain", "#D2141E", "#F5A623", "#FFFFFF"),
     away=("plain", "#FFFFFF", "#D2141E", "#FFFFFF"),
     stadium="Zhar Arena", cap=64000, rival="nwn", form="4-3-3",
     stad="A heated stadium with a red-and-gold feathered façade lit like flame in winter.",
     style="Robust, organised, dangerous on the break.",
     hist="Named after the Firebird of Russian fairy tales, whose feathers glow in darkness.")

club(id="gcl", name="Glasgow Clydesiders", short="GCL", country="SCO", city="Glasgow", tier=2,
     founded=1879, nick=["The Shipbuilders", "Clydesiders"],
     colors=("#0B2545", "#8DA9C4", "#FFFFFF"),
     home=("hoops", "#0B2545", "#8DA9C4", "#FFFFFF"),
     away=("plain", "#8DA9C4", "#0B2545", "#0B2545"),
     stadium="Slipway Park", cap=52000, rival="ikp", form="4-4-2",
     stad="Built on old shipyard slipways on the River Clyde; giant cranes still stand outside.",
     style="Hard work, wide play, big crosses.",
     hist="Founded by shipyard workers on the Clyde, the club carries the city's industrial "
          "heart and its famous gallows humour.")

club(id="lnv", name="Lisboa Navegadores", short="LNV", country="POR", city="Lisbon", tier=2,
     founded=1906, nick=["Os Navegadores", "The Navigators"],
     colors=("#00573F", "#C8102E", "#FFFFFF"),
     home=("halves", "#00573F", "#C8102E", "#FFFFFF"),
     away=("plain", "#FFFFFF", "#00573F", "#FFFFFF"),
     stadium="Estádio do Tejo", cap=55000, rival="prb", form="4-3-3",
     stad="A white stadium on the Tagus estuary with a roof shaped like a ship's sail.",
     style="Creative midfield and wingers who cut inside.",
     hist="Named after Portugal's age of navigation. Lisboa developed the African and Brazilian "
          "talent pipeline that is now sending stars the other way.")

club(id="ssc", name="Sydney Southern Cross", short="SSC", country="AUS", city="Sydney", tier=2,
     founded=1957, nick=["The Cross", "Southerners"],
     colors=("#002868", "#FFFFFF", "#FFC72C"),
     home=("plain", "#002868", "#FFC72C", "#FFFFFF"),
     away=("plain", "#FFC72C", "#002868", "#002868"),
     stadium="Harbour Stadium", cap=45000, rival="pbs", form="4-4-2",
     stad="On the harbour's edge; ferries bring fans to a dedicated wharf.",
     style="Athletic and direct.",
     hist="Named after the constellation on the Australian flag, the club was founded by migrant "
          "communities who wanted a team for everyone.")

club(id="atn", name="Auckland Taniwha", short="ATN", country="NZL", city="Auckland", tier=2,
     founded=1960, nick=["Taniwha", "Guardians of the Harbour"],
     colors=("#000000", "#FFFFFF", "#00A651"),
     home=("plain", "#000000", "#FFFFFF", "#000000"),
     away=("plain", "#FFFFFF", "#000000", "#FFFFFF"),
     stadium="Waitematā Park", cap=30000, rival="cmo", form="4-3-3",
     stad="A compact stadium near the harbour; the haka is performed by fans before derbies.",
     style="Energetic and fearless.",
     hist="Named after the Taniwha, the powerful guardian beings of Māori tradition who protect "
          "rivers and harbours.")

club(id="shw", name="Sherwood", short="SHW", country="ENG", city="Nottingham", tier=2,
     founded=1878, nick=["The Outlaws", "The Merry Men"],
     colors=("#1B4D2E", "#C9A227", "#FFFFFF"),
     home=("plain", "#1B4D2E", "#C9A227", "#FFFFFF"),
     away=("plain", "#C9A227", "#1B4D2E", "#1B4D2E"),
     stadium="The Major Oak", cap=34000, rival="mhv", form="4-4-2",
     stad="A wood-clad stadium on the edge of the forest; an ancient oak stands behind the "
          "away end.",
     style="Underdog grit; they steal points from the rich.",
     hist="Named after the forest of the Robin Hood legend. A club that loves to rob the rich - "
          "their cup giant-killings are famous.")

club(id="cse", name="Cape Southeasters", short="CSE", country="RSA", city="Cape Town", tier=2,
     founded=1891, nick=["The Doctors", "The Southeasters"],
     colors=("#0C7C59", "#FFFFFF", "#F2C14E"),
     home=("plain", "#FFFFFF", "#0C7C59", "#0C7C59"),
     away=("plain", "#0C7C59", "#F2C14E", "#0C7C59"),
     stadium="Table Bay Stadium", cap=55000, rival="egr", form="4-3-3",
     stad="Below Table Mountain; the famous 'tablecloth' cloud often pours over the north stand.",
     style="Slick passing in any wind.",
     hist="Named after the 'Cape Doctor', the south-easterly wind that cleans the city's air. "
          "The club was one of the first in the country to field mixed-race sides openly.")

# ============================================================ TIER 3
# EAGLES LEAGUE (20)

club(id="ekl", name="Eko Lagoon", short="EKL", country="NGA", city="Lagos", tier=3,
     founded=1933, nick=["The Lagoon", "Eko Boys"],
     colors=("#008751", "#FFFFFF", "#111111"),
     home=("plain", "#008751", "#FFFFFF", "#FFFFFF"),
     away=("plain", "#FFFFFF", "#008751", "#008751"),
     stadium="Lagoon Arena", cap=45000, rival="bbz", form="4-3-3",
     stad="On the lagoon's edge, with fans arriving by boat on match days.",
     style="Explosive, skilful, sometimes chaotic.",
     hist="Lagos's people's club. Eko is the city's original Yoruba name, and the Lagoon play "
          "like the city - loud, fast and never asleep.")

club(id="bbz", name="Benin Bronze", short="BBZ", country="NGA", city="Benin City", tier=3,
     founded=1950, nick=["The Bronzes", "Oba's Men"],
     colors=("#A0522D", "#111111", "#E0B65A"),
     home=("plain", "#A0522D", "#E0B65A", "#111111"),
     away=("plain", "#111111", "#A0522D", "#111111"),
     stadium="Oba Akenzua Stadium", cap=32000, rival="ekl", form="4-4-2",
     stad="Its outer wall is cast in bronze-coloured panels inspired by the Benin plaques.",
     style="Strong, proud, well organised.",
     hist="Named after the Benin Bronzes, the masterpieces of the ancient Kingdom of Benin. "
          "Supporters march with replica plaques demanding the return of the originals.")

club(id="din", name="Dinkinesh", short="DIN", country="ETH", city="Addis Ababa", tier=3,
     founded=1936, nick=["The Marvels", "Lucy's Children"],
     colors=("#078930", "#FCDD09", "#DA121A"),
     home=("plain", "#078930", "#FCDD09", "#078930"),
     away=("plain", "#FCDD09", "#DA121A", "#DA121A"),
     stadium="Entoto Stadium", cap=35000, rival="axo", form="4-3-3",
     stad="High in the Entoto hills above Addis, among eucalyptus forest.",
     style="Endless running and neat passing at altitude.",
     hist="Named after Dinkinesh - 'you are marvellous' - the Amharic name for the 3.2-million-"
          "year-old human ancestor known as Lucy, found in Ethiopia.")

club(id="slc", name="Salé Corsairs", short="SCO", country="MAR", city="Salé", tier=3,
     founded=1928, nick=["The Corsairs", "Al-Qarasina"],
     colors=("#C1272D", "#006233", "#FFFFFF"),
     home=("plain", "#C1272D", "#006233", "#FFFFFF"),
     away=("plain", "#FFFFFF", "#C1272D", "#FFFFFF"),
     stadium="Bab Lamrissa Stadium", cap=30000, rival="mkt", form="4-2-3-1",
     stad="Next to the old sea-gate of the medina, facing Rabat across the river.",
     style="Raiding counter-attacks.",
     hist="Named after the 17th-century corsair republic of Salé. The club raids points "
          "on the road and sails home with them.")

club(id="clb", name="Cap-Vert Lébou", short="CVL", country="SEN", city="Dakar", tier=3,
     founded=1946, nick=["The Pirogues", "Lébou"],
     colors=("#00853F", "#FDEF42", "#E31B23"),
     home=("stripes", "#00853F", "#FDEF42", "#00853F"),
     away=("plain", "#FDEF42", "#00853F", "#00853F"),
     stadium="Stade de Yoff", cap=34000, rival="ndr", form="4-3-3",
     stad="On the beach at Yoff, with brightly painted fishing pirogues pulled up outside.",
     style="Powerful athletes, aerial dominance.",
     hist="The club of the Lébou fishing people of the Cap-Vert peninsula. Every season starts "
          "with a blessing of the pirogues.")

club(id="irz", name="Irazú", short="IRZ", country="CRC", city="San José", tier=3,
     founded=1921, nick=["El Volcán", "The Volcano"],
     colors=("#002B7F", "#CE1126", "#FFFFFF"),
     home=("plain", "#CE1126", "#002B7F", "#002B7F"),
     away=("plain", "#FFFFFF", "#002B7F", "#FFFFFF"),
     stadium="Estadio Cráter", cap=28000, rival="gsb", form="5-3-2",
     stad="A sunken stadium shaped like a crater, with the volcano visible on clear days.",
     style="Defend deep, erupt on the break.",
     hist="Named after the Irazú volcano that looms over the capital. They sit quietly and then "
          "explode.")

club(id="gsb", name="Guanacaste Sabaneros", short="GSA", country="CRC", city="Liberia", tier=3,
     founded=1955, nick=["Los Sabaneros", "The Cowboys"],
     colors=("#8B5A2B", "#FFFFFF", "#2E7D32"),
     home=("plain", "#FFFFFF", "#8B5A2B", "#8B5A2B"),
     away=("plain", "#8B5A2B", "#FFFFFF", "#FFFFFF"),
     stadium="Estadio La Sabana", cap=18000, rival="irz", form="4-4-2",
     stad="A ranch-style ground with wooden stands; cowboys ride a lap before kick-off.",
     style="Rugged and tireless.",
     hist="Named after the sabaneros, the cowboys of Guanacaste province. Small club, huge heart.")

club(id="mls", name="Monterrey La Silla", short="MLS", country="MEX", city="Monterrey", tier=3,
     founded=1945, nick=["La Silla", "The Saddle"],
     colors=("#1F2A44", "#9EA3A8", "#FFFFFF"),
     home=("stripes", "#1F2A44", "#9EA3A8", "#1F2A44"),
     away=("plain", "#FFFFFF", "#1F2A44", "#FFFFFF"),
     stadium="Estadio Acero", cap=51000, rival="tnc", form="4-2-3-1",
     stad="A steel stadium framed by the saddle-shaped Cerro de la Silla.",
     style="Industrial strength and set pieces.",
     hist="Named after the saddle-shaped mountain above Monterrey, the club of Mexico's steel "
          "city.")

club(id="mbt", name="Montego Bay Tainos", short="MBT", country="JAM", city="Montego Bay", tier=3,
     founded=1962, nick=["The Tainos", "The Bay"],
     colors=("#00A3E0", "#FED100", "#009B3A"),
     home=("plain", "#00A3E0", "#FED100", "#00A3E0"),
     away=("plain", "#FED100", "#009B3A", "#009B3A"),
     stadium="Sam Sharpe Park", cap=16000, rival="kmr", form="4-4-2",
     stad="A small seaside ground named after the leader of the 1831 Christmas Rebellion.",
     style="Quick and expressive.",
     hist="Named after the Taíno, the first people of the island who called it Xaymaca - land "
          "of wood and water.")

club(id="nzl", name="Nazca Lines", short="NAZ", country="PER", city="Ica", tier=3,
     founded=1958, nick=["Las Líneas", "The Lines"],
     colors=("#C2A878", "#5A3E2B", "#FFFFFF"),
     home=("chevron", "#C2A878", "#5A3E2B", "#5A3E2B"),
     away=("plain", "#5A3E2B", "#C2A878", "#5A3E2B"),
     stadium="Estadio del Colibrí", cap=20000, rival="cpc", form="4-3-3",
     stad="In the desert near the ancient geoglyphs; the pitch is surrounded by sand dunes.",
     style="Geometric passing patterns.",
     hist="Named after the giant desert geoglyphs. The club badge is the famous hummingbird.")

club(id="ufm", name="Ushuaia Fin del Mundo", short="UFM", country="ARG", city="Ushuaia", tier=3,
     founded=1970, nick=["El Fin del Mundo", "The Edge"],
     colors=("#5B7C99", "#FFFFFF", "#0B1F3A"),
     home=("plain", "#5B7C99", "#FFFFFF", "#0B1F3A"),
     away=("plain", "#FFFFFF", "#5B7C99", "#FFFFFF"),
     stadium="Estadio Austral", cap=15000, rival="rdp", form="4-4-2",
     stad="The southernmost stadium in the world; snow is cleared from the stands most months.",
     style="Hardy, defensive, unpleasant to play against.",
     hist="The club at the end of the world. Opponents travel thousands of kilometres and leave "
          "frozen and beaten.")

club(id="mht", name="Melaka Hang Tuah", short="MHT", country="MAS", city="Malacca", tier=3,
     founded=1952, nick=["The Laksamana", "Hang Tuah"],
     colors=("#010066", "#FFCC00", "#CC0001"),
     home=("plain", "#010066", "#FFCC00", "#010066"),
     away=("plain", "#FFCC00", "#CC0001", "#CC0001"),
     stadium="Stadium Bukit Cina", cap=25000, rival="skb", form="4-4-2",
     stad="A colonial-era ground modernised with a roof of traditional Malay curves.",
     style="Brave and loyal - they never leave a team-mate exposed.",
     hist="Named after Hang Tuah, the legendary admiral-warrior of the Malacca Sultanate.")

club(id="bgr", name="Bangkok Garuda", short="BGR", country="THA", city="Bangkok", tier=3,
     founded=1960, nick=["Garuda", "The Wings"],
     colors=("#A51931", "#D4A017", "#FFFFFF"),
     home=("plain", "#A51931", "#D4A017", "#A51931"),
     away=("plain", "#FFFFFF", "#A51931", "#FFFFFF"),
     stadium="Chao Phraya Stadium", cap=40000, rival="cml", form="4-3-3",
     stad="Gold-trimmed stands with temple-style roof peaks beside the river.",
     style="Technical, small and quick.",
     hist="Named after the Garuda, the divine bird of Thai mythology and a royal emblem.")

club(id="otg", name="Osaka Tengu", short="OTG", country="JPN", city="Osaka", tier=3,
     founded=1965, nick=["The Tengu", "Mountain Spirits"],
     colors=("#B22222", "#111111", "#FFFFFF"),
     home=("plain", "#B22222", "#111111", "#111111"),
     away=("plain", "#FFFFFF", "#B22222", "#FFFFFF"),
     stadium="Namba Dome", cap=42000, rival="trj", form="4-4-2",
     stad="A covered stadium with a red long-nosed Tengu mask hung over the home end.",
     style="Tricksters - clever set plays and feints.",
     hist="Named after the mischievous mountain spirits of Japanese folklore. Osaka's working "
          "class club, forever chasing Tokyo.")

club(id="bic", name="Busan Ironclads", short="BIC", country="KOR", city="Busan", tier=3,
     founded=1979, nick=["The Ironclads", "Turtle Ships"],
     colors=("#2E3B4E", "#E2001A", "#FFFFFF"),
     home=("plain", "#2E3B4E", "#E2001A", "#2E3B4E"),
     away=("plain", "#FFFFFF", "#2E3B4E", "#FFFFFF"),
     stadium="Admiral Yi Stadium", cap=50000, rival="shc", form="5-3-2",
     stad="By the harbour; the main stand is shaped like the hull of a turtle ship.",
     style="An iron defence that cannot be broken.",
     hist="Named after Admiral Yi Sun-sin's armoured turtle ships that defended Korea. The meanest "
          "defence in the Eagles League.")

club(id="kkl", name="Kerala Kalari", short="KKL", country="IND", city="Kochi", tier=3,
     founded=1971, nick=["Kalari", "The Masters"],
     colors=("#FFD100", "#004C99", "#FFFFFF"),
     home=("plain", "#FFD100", "#004C99", "#004C99"),
     away=("plain", "#004C99", "#FFD100", "#004C99"),
     stadium="Backwaters Arena", cap=55000, rival="krb", form="4-3-3",
     stad="Surrounded by palms and backwaters, with snake-boat races on the canal before games.",
     style="Agile, acrobatic, flexible.",
     hist="Named after Kalaripayattu, Kerala's ancient martial art. Their supporters are said "
          "to be the most loyal in India.")

club(id="pbs", name="Perth Black Swans", short="PBS", country="AUS", city="Perth", tier=3,
     founded=1950, nick=["The Black Swans", "Westerners"],
     colors=("#111111", "#C8102E", "#FFFFFF"),
     home=("plain", "#111111", "#C8102E", "#111111"),
     away=("plain", "#FFFFFF", "#111111", "#FFFFFF"),
     stadium="Swan River Oval", cap=38000, rival="ssc", form="4-2-3-1",
     stad="Riverside stadium where black swans drift past the stands.",
     style="Smooth and composed.",
     hist="Named after the black swan of Western Australia - the bird Europeans thought could "
          "not exist. A club that defies expectations.")

club(id="cmo", name="Christchurch Moa", short="CMO", country="NZL", city="Christchurch", tier=3,
     founded=1966, nick=["The Moa", "The Giants"],
     colors=("#6B3E26", "#F2E8CF", "#000000"),
     home=("plain", "#6B3E26", "#F2E8CF", "#000000"),
     away=("plain", "#F2E8CF", "#6B3E26", "#6B3E26"),
     stadium="Avon Park", cap=22000, rival="atn", form="4-4-2",
     stad="A rebuilt stadium with a giant moa skeleton sculpture at the entrance.",
     style="Big, tall and strong in the air.",
     hist="Named after the giant flightless bird of New Zealand. The city rebuilt the stadium "
          "after the earthquakes - and the club rebuilt with it.")

club(id="hrc", name="Coruña Hércules", short="HER", country="ESP", city="A Coruña", tier=3,
     founded=1915, nick=["La Torre", "The Tower"],
     colors=("#1D4E89", "#FFFFFF", "#F2A900"),
     home=("stripes", "#1D4E89", "#FFFFFF", "#1D4E89"),
     away=("plain", "#F2A900", "#1D4E89", "#1D4E89"),
     stadium="Estadio Torre de Hércules", cap=32000, rival="gra", form="4-4-2",
     stad="On the Atlantic cliffs next to the Roman lighthouse; the wind is a 12th man.",
     style="Atlantic toughness and long diagonals.",
     hist="Named after the Tower of Hercules, the oldest working Roman lighthouse - built, says "
          "legend, over the grave of a giant Hercules defeated.")

club(id="bko", name="Brest Korrigans", short="BKO", country="FRA", city="Brest", tier=3,
     founded=1919, nick=["Les Korrigans", "The Sprites"],
     colors=("#000000", "#FFFFFF", "#C8102E"),
     home=("stripes", "#000000", "#FFFFFF", "#000000"),
     away=("plain", "#FFFFFF", "#000000", "#FFFFFF"),
     stadium="Stade de la Lande", cap=21000, rival="plu", form="4-4-2",
     stad="Granite stands on the Breton moor; bagpipes play the team out.",
     style="Mischievous, unpredictable.",
     hist="Named after the korrigans, the small mischievous spirits of Breton folklore. They "
          "love to trick the big Paris club.")

# ============================================================ TIER 4
# BUFFALO LEAGUE (26) - split WEST / EAST (13 each)

def t4(region, **k):
    k["tier"] = 4
    k["region"] = region
    club(**k)


t4("West", id="lbt", name="Labadi Tides", short="LBT", country="GHA", city="Accra",
   founded=1958, nick=["The Tides", "Labadi"], colors=("#00A0B0", "#FFFFFF", "#F4A300"),
   home=("plain", "#00A0B0", "#F4A300", "#FFFFFF"), away=("plain", "#FFFFFF", "#00A0B0", "#00A0B0"),
   stadium="Labadi Beach Stadium", cap=22000, rival="kad", form="4-3-3",
   stad="A seaside ground in Accra; drummers play on the sand behind the goal.",
   style="Wave after wave of attacks.",
   hist="Accra's beach club, named after Labadi beach. Their supporters arrive dancing and "
        "leave dancing - win or lose.")

t4("West", id="lbr", name="Lobito Rail", short="LOR", country="ANG", city="Lobito",
   founded=1931, nick=["The Railmen", "Os Ferroviários"], colors=("#5C2D91", "#FDB913", "#FFFFFF"),
   home=("plain", "#5C2D91", "#FDB913", "#5C2D91"), away=("plain", "#FDB913", "#5C2D91", "#5C2D91"),
   stadium="Estação Stadium", cap=18000, rival="lkd", form="4-4-2",
   stad="Built beside the end of the Benguela railway line; trains sound their horns at kick-off.",
   style="Steady, mechanical, on time.",
   hist="Founded by workers of the Benguela railway at its Atlantic terminus.")

t4("West", id="mkt", name="Marrakech Koutoubia", short="MKT", country="MAR", city="Marrakech",
   founded=1947, nick=["The Red City", "Koutoubia"], colors=("#B5432A", "#FFFFFF", "#006233"),
   home=("plain", "#B5432A", "#FFFFFF", "#FFFFFF"), away=("plain", "#FFFFFF", "#B5432A", "#B5432A"),
   stadium="Stade de la Médina", cap=35000, rival="slc", form="4-3-3",
   stad="Pink-red walls echoing the old city, with the Atlas Mountains behind.",
   style="Technical and crafty.",
   hist="Named after the Koutoubia minaret that has guided travellers into Marrakech for 800 years.")

t4("West", id="ndr", name="Ndar", short="NDR", country="SEN", city="Saint-Louis",
   founded=1931, nick=["The Bridge", "Ndar"], colors=("#1F3C88", "#F2B701", "#FFFFFF"),
   home=("plain", "#1F3C88", "#F2B701", "#FFFFFF"), away=("plain", "#F2B701", "#1F3C88", "#1F3C88"),
   stadium="Stade du Fleuve", cap=15000, rival="clb", form="4-4-2",
   stad="On the river island of Saint-Louis, reached across the old iron bridge.",
   style="Patient and stubborn.",
   hist="Ndar is the Wolof name for Saint-Louis, the old island capital at the mouth of the "
        "Senegal River.")

t4("West", id="cmh", name="Cartagena La Heroica", short="CLH", country="COL", city="Cartagena",
   founded=1949, nick=["La Heroica", "The Walls"], colors=("#E87722", "#002A5C", "#FFFFFF"),
   home=("plain", "#E87722", "#002A5C", "#002A5C"), away=("plain", "#FFFFFF", "#E87722", "#FFFFFF"),
   stadium="Estadio Las Murallas", cap=26000, rival="eld", form="4-4-2",
   stad="Ochre walls copied from the old city's ramparts; the sea breeze cools the evening games.",
   style="Caribbean flair, champeta swing.",
   hist="Named after Cartagena's title 'La Heroica' - the heroic city that withstood sieges.")

t4("West", id="vas", name="Valparaíso Ascensores", short="VAS", country="CHI", city="Valparaíso",
   founded=1892, nick=["The Funiculars", "Los Porteños"], colors=("#00A6D6", "#F4D35E", "#FFFFFF"),
   home=("plain", "#00A6D6", "#F4D35E", "#FFFFFF"), away=("plain", "#F4D35E", "#00A6D6", "#00A6D6"),
   stadium="Estadio Cerro Alegre", cap=21000, rival="slt", form="4-3-3",
   stad="Hillside stadium among painted houses; fans ride the old funiculars to the game.",
   style="Colourful and open.",
   hist="The oldest club in Chile, named after the city's famous hillside funicular lifts.")

t4("West", id="ikp", name="Inverness Kelpies", short="IKP", country="SCO", city="Inverness",
   founded=1885, nick=["The Kelpies", "Water Horses"], colors=("#2C5F2D", "#97BC62", "#FFFFFF"),
   home=("plain", "#2C5F2D", "#97BC62", "#FFFFFF"), away=("plain", "#FFFFFF", "#2C5F2D", "#2C5F2D"),
   stadium="Loch End Park", cap=12000, rival="gcl", form="4-4-2",
   stad="On the northern tip of Loch Ness. Supporters swear something moves in the water at "
        "half-time.",
   style="Rugged highland football.",
   hist="Named after the kelpies, the shape-shifting water horses of Scottish legend.")

t4("West", id="prb", name="Porto Rabelo", short="PRB", country="POR", city="Porto",
   founded=1912, nick=["Os Rabelos", "The Boatmen"], colors=("#7B1E3A", "#FFFFFF", "#D4A017"),
   home=("plain", "#7B1E3A", "#D4A017", "#FFFFFF"), away=("plain", "#FFFFFF", "#7B1E3A", "#FFFFFF"),
   stadium="Estádio do Douro", cap=30000, rival="lnv", form="4-2-3-1",
   stad="On the Douro river; wooden rabelo boats are moored along the stadium quay.",
   style="Hard-working and technical.",
   hist="Named after the flat rabelo boats that carried port wine down the Douro.")

t4("West", id="nve", name="Napoli Vesuvio", short="NVE", country="ITA", city="Naples",
   founded=1922, nick=["Il Vulcano", "The Volcano"], colors=("#0067B1", "#FFFFFF", "#111111"),
   home=("plain", "#0067B1", "#FFFFFF", "#FFFFFF"), away=("plain", "#111111", "#0067B1", "#111111"),
   stadium="Stadio del Golfo", cap=55000, rival="fir", form="4-3-3",
   stad="A huge, crumbling, much-loved bowl facing the bay with Vesuvius behind.",
   style="Passion over structure.",
   hist="A fallen giant from the city under the volcano, desperate to rise again. Their crowd "
        "is still one of the loudest in Europe, even in the fourth tier.")

t4("West", id="hhh", name="Hamburg Hanse", short="HHA", country="GER", city="Hamburg",
   founded=1887, nick=["Die Hanseaten", "The Merchants"], colors=("#003D7A", "#E2001A", "#FFFFFF"),
   home=("plain", "#FFFFFF", "#003D7A", "#E2001A"), away=("plain", "#003D7A", "#FFFFFF", "#003D7A"),
   stadium="Speicherstadt Stadion", cap=50000, rival="rgl", form="4-4-2",
   stad="Built from red brick to match the old warehouse district.",
   style="Organised and efficient.",
   hist="Named after the Hanseatic League of merchant cities. Once one of Europe's richest "
        "clubs, now rebuilding in the fourth tier.")

t4("West", id="agr", name="Amsterdam Grachten", short="AGR", country="NED", city="Amsterdam",
   founded=1893, nick=["De Grachten", "The Canals"], colors=("#E85A0C", "#FFFFFF", "#111111"),
   home=("plain", "#E85A0C", "#111111", "#FFFFFF"), away=("plain", "#FFFFFF", "#E85A0C", "#FFFFFF"),
   stadium="Herengracht Arena", cap=48000, rival="rhv", form="4-3-3",
   stad="Fans arrive by canal boat and bicycle; the bike park holds 20,000.",
   style="Total football heritage.",
   hist="Named after Amsterdam's canals. Their academy still teaches 'total football' - every "
        "player can play every position.")

t4("West", id="rhv", name="Rotterdam Haven", short="RHA", country="NED", city="Rotterdam",
   founded=1890, nick=["De Havenmannen", "The Dockers"], colors=("#1C1C1C", "#E85A0C", "#FFFFFF"),
   home=("stripes", "#1C1C1C", "#FFFFFF", "#1C1C1C"), away=("plain", "#E85A0C", "#1C1C1C", "#1C1C1C"),
   stadium="De Kraan", cap=47000, rival="agr", form="4-4-2",
   stad="'The Crane' - a steel stadium in the port, with container cranes towering above.",
   style="Hard graft, no nonsense.",
   hist="The dockers' club of Europe's biggest port. Rotterdam works while Amsterdam talks.")

t4("West", id="nwn", name="Neva White Nights", short="NWN", country="RUS", city="St Petersburg",
   founded=1897, nick=["Belye Nochi", "White Nights"], colors=("#5DA9E9", "#FFFFFF", "#0B2545"),
   home=("plain", "#5DA9E9", "#FFFFFF", "#FFFFFF"), away=("plain", "#FFFFFF", "#5DA9E9", "#0B2545"),
   stadium="Neva Arena", cap=60000, rival="mfb", form="4-2-3-1",
   stad="A spaceship-like stadium on the Gulf of Finland; summer games are played in daylight "
        "at midnight.",
   style="Elegant and technical.",
   hist="Named after the summer white nights when the sun barely sets over St Petersburg.")

t4("East", id="okd", name="Okavango Delta", short="OKD", country="BOT", city="Maun",
   founded=1972, nick=["The Delta", "Mokoro Men"], colors=("#2E8B57", "#87CEEB", "#FFFFFF"),
   home=("plain", "#2E8B57", "#87CEEB", "#FFFFFF"), away=("plain", "#87CEEB", "#2E8B57", "#2E8B57"),
   stadium="Mokoro Park", cap=12000, rival="gpu", form="4-4-2",
   stad="A small ground on the delta's edge; elephants have walked across the pitch more than once.",
   style="Flowing, patient.",
   hist="Named after the great inland delta. Players and fans travel by mokoro - dugout canoe - in "
        "flood season.")

t4("East", id="aph", name="Alexandria Pharos", short="APH", country="EGY", city="Alexandria",
   founded=1914, nick=["The Lighthouse", "Pharos"], colors=("#0077B6", "#FFFFFF", "#D4A017"),
   home=("plain", "#FFFFFF", "#0077B6", "#0077B6"), away=("plain", "#0077B6", "#D4A017", "#0077B6"),
   stadium="Stade du Phare", cap=36000, rival="crh", form="4-3-3",
   stad="A seafront stadium whose floodlight tower is modelled on the ancient lighthouse.",
   style="Mediterranean passing.",
   hist="Named after the Pharos of Alexandria, one of the Seven Wonders of the Ancient World.")

t4("East", id="mpw", name="Mombasa Pwani", short="MPW", country="KEN", city="Mombasa",
   founded=1952, nick=["Wana Pwani", "The Dhows"], colors=("#00A3AD", "#FFFFFF", "#E4572E"),
   home=("plain", "#00A3AD", "#FFFFFF", "#FFFFFF"), away=("plain", "#E4572E", "#00A3AD", "#00A3AD"),
   stadium="Old Town Stadium", cap=20000, rival="nkf", form="4-4-2",
   stad="Swahili-arched stands near the old harbour; dhows sail past at sunset.",
   style="Relaxed until it suddenly isn't.",
   hist="Pwani means 'coast' in Swahili. The club of Kenya's ancient trading port.")

t4("East", id="msv", name="Musanze Volcanoes", short="MSV", country="RWA", city="Musanze",
   founded=1974, nick=["Ingagi", "The Gorillas"], colors=("#222222", "#5FAD56", "#FFFFFF"),
   home=("plain", "#222222", "#5FAD56", "#222222"), away=("plain", "#5FAD56", "#222222", "#222222"),
   stadium="Virunga Stadium", cap=14000, rival="kin", form="4-4-2",
   stad="In the shadow of the Virunga volcanoes, home of the mountain gorillas.",
   style="Strong and physical.",
   hist="Ingagi means gorilla in Kinyarwanda. The club funds gorilla conservation from every "
        "ticket sold.")

t4("East", id="axo", name="Aksum Obelisks", short="AXO", country="ETH", city="Aksum",
   founded=1959, nick=["The Obelisks", "Aksumites"], colors=("#7F6A93", "#E9C46A", "#FFFFFF"),
   home=("plain", "#7F6A93", "#E9C46A", "#FFFFFF"), away=("plain", "#E9C46A", "#7F6A93", "#7F6A93"),
   stadium="Stele Park", cap=16000, rival="din", form="4-3-3",
   stad="A stone stadium within sight of the ancient Aksumite stelae.",
   style="Tall, upright, disciplined.",
   hist="Named after the giant carved obelisks of the Aksumite Empire, one of the great "
        "civilisations of the ancient world.")

t4("East", id="xtc", name="Xi'an Terracotta", short="XTC", country="CHN", city="Xi'an",
   founded=1986, nick=["The Terracotta Army", "Bingmayong"], colors=("#B5651D", "#2F2F2F", "#FFFFFF"),
   home=("plain", "#B5651D", "#2F2F2F", "#2F2F2F"), away=("plain", "#2F2F2F", "#B5651D", "#2F2F2F"),
   stadium="Mausoleum Stadium", cap=50000, rival="spr", form="4-4-2",
   stad="Clay-coloured stands; terracotta warrior statues stand guard at each gate.",
   style="Rigid formation, mass defending.",
   hist="Named after the Terracotta Army buried to guard the first emperor. They line up in "
        "perfect formation and rarely break rank.")

t4("East", id="jab", name="Jeddah Al-Balad", short="JAB", country="KSA", city="Jeddah",
   founded=1945, nick=["Al-Balad", "Gate of the Sea"], colors=("#C8102E", "#FFFFFF", "#111111"),
   home=("stripes", "#C8102E", "#FFFFFF", "#111111"), away=("plain", "#FFFFFF", "#C8102E", "#FFFFFF"),
   stadium="Red Sea Stadium", cap=45000, rival="rnj", form="4-2-3-1",
   stad="A coral-stone stadium inspired by the old town's latticed balconies.",
   style="Quick wingers, coastal swagger.",
   hist="Named after Jeddah's historic old town, Al-Balad, the gateway of the Red Sea.")

t4("East", id="adf", name="Abu Dhabi Falconers", short="ADF", country="UAE", city="Abu Dhabi",
   founded=1974, nick=["Al-Saqqar", "The Falconers"], colors=("#8D6E63", "#FFFFFF", "#00732F"),
   home=("plain", "#FFFFFF", "#8D6E63", "#8D6E63"), away=("plain", "#00732F", "#FFFFFF", "#00732F"),
   stadium="Saqr Arena", cap=42000, rival="dkx", form="4-3-3",
   stad="A white wing-roofed stadium on the corniche; a falcon flies a lap before kick-off.",
   style="Patient and sharp-eyed.",
   hist="The old money of Emirati football, bitter that new-money Dubai Kings XI flew past them.")

t4("East", id="smk", name="Saigon Mekong", short="SMK", country="VIE", city="Ho Chi Minh City",
   founded=1975, nick=["River Dragons", "Cửu Long"], colors=("#00843D", "#FFCD00", "#FFFFFF"),
   home=("plain", "#00843D", "#FFCD00", "#00843D"), away=("plain", "#FFFFFF", "#00843D", "#FFFFFF"),
   stadium="Cửu Long Stadium", cap=38000, rival="hgt", form="4-4-2",
   stad="Riverside stadium with a dragon-scale roof, named after the nine dragons of the delta.",
   style="Fluid and quick.",
   hist="The Mekong is called Cửu Long - nine dragons - for its nine mouths. Saigon's people's club.")

t4("East", id="cml", name="Chiang Mai Lanna", short="CML", country="THA", city="Chiang Mai",
   founded=1980, nick=["Lanna Kingdom", "The Northerners"], colors=("#5B2C6F", "#D4A017", "#FFFFFF"),
   home=("plain", "#5B2C6F", "#D4A017", "#5B2C6F"), away=("plain", "#D4A017", "#5B2C6F", "#5B2C6F"),
   stadium="Doi Suthep Stadium", cap=25000, rival="bgr", form="4-3-3",
   stad="On the slopes below Doi Suthep temple, with lanterns released after home wins.",
   style="Calm and composed.",
   hist="Named after the ancient Lanna kingdom of northern Thailand - 'land of a million rice fields'.")

t4("East", id="twc", name="Tel Aviv White City", short="TWC", country="ISR", city="Tel Aviv",
   founded=1936, nick=["The White City", "HaIr HaLevana"], colors=("#0038B8", "#FFFFFF", "#9EC1F2"),
   home=("plain", "#FFFFFF", "#0038B8", "#0038B8"), away=("plain", "#0038B8", "#FFFFFF", "#0038B8"),
   stadium="Bauhaus Arena", cap=30000, rival="hcm", form="4-3-3",
   stad="Clean white modernist lines inspired by the city's Bauhaus buildings.",
   style="Modern, clean, fast.",
   hist="Named after Tel Aviv's 'White City' of Bauhaus architecture.")

t4("East", id="hcm", name="Haifa Carmel", short="HCA", country="ISR", city="Haifa",
   founded=1924, nick=["The Carmelites", "HaKarmel"], colors=("#00843D", "#FFFFFF", "#111111"),
   home=("plain", "#00843D", "#FFFFFF", "#FFFFFF"), away=("plain", "#FFFFFF", "#00843D", "#FFFFFF"),
   stadium="Mount Carmel Stadium", cap=30000, rival="twc", form="4-4-2",
   stad="Built into the slope of Mount Carmel, overlooking the bay and the port.",
   style="Hard-working, port-city grit.",
   hist="The club of Haifa's port and its mountain. Old rivals of the Tel Aviv modernists.")

t4("East", id="skb", name="Sabah Kinabalu", short="SKB", country="MAS", city="Kota Kinabalu",
   founded=1963, nick=["The Hornbills", "Borneo"], colors=("#D62828", "#FCBF49", "#111111"),
   home=("plain", "#D62828", "#FCBF49", "#111111"), away=("plain", "#FCBF49", "#D62828", "#D62828"),
   stadium="Likas Bay Stadium", cap=24000, rival="mht", form="4-4-2",
   stad="On the bay with Mount Kinabalu in the distance; rainforest grows right up to the stands.",
   style="Wild and unpredictable.",
   hist="Borneo's club, named after the island's great mountain. The rhinoceros hornbill is "
        "on the crest.")

# ============================================================ TIER 5
# RHINO LEAGUE (12) - the open tier. Third clubs of their nations.

def t5(**k):
    k["tier"] = 5
    club(**k)


t5(id="msg", name="Masvingo Great Walls", short="MGW", country="ZIM", city="Masvingo",
   founded=1952, nick=["The Walls", "Dzimba"], colors=("#7D6B57", "#D4A017", "#111111"),
   home=("plain", "#7D6B57", "#D4A017", "#111111"), away=("plain", "#D4A017", "#7D6B57", "#7D6B57"),
   stadium="Dzimbahwe Park", cap=12000, rival="bgu", form="4-4-2",
   stad="A dry-stone stadium built by local masons using the same technique as Great Zimbabwe.",
   style="Solid and patient.",
   hist="From the town beside the ruins of Great Zimbabwe, the stone city that gave the nation "
        "its name ('dzimba dza mabwe' - houses of stone).")

t5(id="kdb", name="Kano Durbar", short="KDB", country="NGA", city="Kano",
   founded=1960, nick=["The Horsemen", "Durbar"], colors=("#4B0082", "#FFFFFF", "#D4A017"),
   home=("plain", "#4B0082", "#D4A017", "#FFFFFF"), away=("plain", "#FFFFFF", "#4B0082", "#4B0082"),
   stadium="Emir's Park", cap=26000, rival="ekl", form="4-3-3",
   stad="Mud-red walls with horsemen in traditional dress riding in before big games.",
   style="Charging attacks.",
   hist="Named after the Durbar festival, when horsemen in ceremonial dress ride in salute.")

t5(id="dcn", name="Durban Cane", short="DCN", country="RSA", city="Durban",
   founded=1898, nick=["The Cane Cutters", "eThekwini"], colors=("#009B77", "#FFFFFF", "#F2A900"),
   home=("plain", "#009B77", "#F2A900", "#FFFFFF"), away=("plain", "#FFFFFF", "#009B77", "#FFFFFF"),
   stadium="Golden Mile Ground", cap=18000, rival="cse", form="4-4-2",
   stad="A beachfront ground where surfers watch from the boards.",
   style="Hot, humid, high-tempo.",
   hist="Founded by sugar-cane workers, many of Indian descent, on the Natal coast.")

t5(id="lxk", name="Luxor Karnak", short="LXK", country="EGY", city="Luxor",
   founded=1968, nick=["The Temple", "Karnak"], colors=("#C2A14D", "#1B3B6F", "#FFFFFF"),
   home=("plain", "#C2A14D", "#1B3B6F", "#1B3B6F"), away=("plain", "#1B3B6F", "#C2A14D", "#1B3B6F"),
   stadium="Avenue of Sphinxes Stadium", cap=15000, rival="aph", form="4-4-2",
   stad="Reached along an avenue lined with sphinx statues.",
   style="Old-fashioned and stubborn.",
   hist="From the city of temples on the Nile, the old capital Thebes.")

t5(id="tgl", name="Tintagel", short="TIN", country="ENG", city="Tintagel",
   founded=1902, nick=["The Pendragons", "Camelot"], colors=("#2B2D42", "#C9A227", "#FFFFFF"),
   home=("plain", "#2B2D42", "#C9A227", "#2B2D42"), away=("plain", "#FFFFFF", "#2B2D42", "#FFFFFF"),
   stadium="The Round Table", cap=8000, rival="shw", form="4-4-2",
   stad="A tiny circular ground on the Cornish cliffs, near the castle of Arthurian legend.",
   style="Romantic underdogs.",
   hist="The village club from the legendary birthplace of King Arthur, living the dream in the "
        "world league.")

t5(id="ptr", name="Palermo Trinacria", short="PTR", country="ITA", city="Palermo",
   founded=1900, nick=["La Trinacria", "The Three Legs"], colors=("#E6007E", "#111111", "#FFFFFF"),
   home=("plain", "#E6007E", "#111111", "#111111"), away=("plain", "#111111", "#E6007E", "#111111"),
   stadium="Stadio Conca d'Oro", cap=30000, rival="nve", form="4-3-3",
   stad="Below Monte Pellegrino in the 'golden shell' valley.",
   style="Fiery and emotional.",
   hist="Named after the Trinacria, the three-legged symbol of Sicily.")

t5(id="fdh", name="Vliegende Hollander", short="VHO", country="NED", city="Den Helder",
   founded=1921, nick=["The Phantoms", "Flying Dutchmen"], colors=("#36454F", "#E85A0C", "#FFFFFF"),
   home=("plain", "#36454F", "#E85A0C", "#36454F"), away=("plain", "#FFFFFF", "#36454F", "#FFFFFF"),
   stadium="Spookschip Stadion", cap=9000, rival="rhv", form="4-4-2",
   stad="A naval-town ground often swallowed by North Sea fog.",
   style="Ghostly - they appear from nowhere on the counter.",
   hist="Named after the legend of the ghost ship that can never make port.")

t5(id="abt", name="Amazonas Boto", short="ABO", country="BRA", city="Manaus",
   founded=1913, nick=["Os Botos", "River Dolphins"], colors=("#F48FB1", "#00695C", "#FFFFFF"),
   home=("plain", "#00695C", "#F48FB1", "#FFFFFF"), away=("plain", "#F48FB1", "#00695C", "#00695C"),
   stadium="Arena Encontro das Águas", cap=25000, rival="rgu", form="4-3-3",
   stad="Where the dark Rio Negro meets the sandy Solimões; humid, green and loud.",
   style="Slippery and seductive.",
   hist="Named after the boto, the Amazon's pink river dolphin, said in legend to become a "
        "charming stranger at festival nights.")

t5(id="ycn", name="Yucatán Cenote", short="YCE", country="MEX", city="Mérida",
   founded=1956, nick=["Los Mayas", "The Cenote"], colors=("#00A6A6", "#FFFFFF", "#7B3F00"),
   home=("plain", "#00A6A6", "#FFFFFF", "#FFFFFF"), away=("plain", "#FFFFFF", "#00A6A6", "#00A6A6"),
   stadium="Estadio Chichén", cap=20000, rival="mls", form="4-4-2",
   stad="Limestone stands around a natural sinkhole-shaped bowl.",
   style="Deep and mysterious.",
   hist="Named after the cenotes, the sacred sinkholes of the Maya world.")

t5(id="kkt", name="Kyoto Kitsune", short="KKT", country="JPN", city="Kyoto",
   founded=1972, nick=["The Foxes", "Kitsune"], colors=("#F28C28", "#FFFFFF", "#C8102E"),
   home=("plain", "#F28C28", "#FFFFFF", "#FFFFFF"), away=("plain", "#FFFFFF", "#F28C28", "#FFFFFF"),
   stadium="Torii Park", cap=20000, rival="otg", form="4-2-3-1",
   stad="Approached through rows of red torii gates.",
   style="Cunning and patient.",
   hist="Named after the kitsune, the clever fox spirits of Japanese folklore.")

t5(id="jhr", name="Jeju Hareubang", short="JHR", country="KOR", city="Jeju",
   founded=1988, nick=["Stone Grandfathers", "Hareubang"], colors=("#3A3A3A", "#F28C28", "#FFFFFF"),
   home=("plain", "#3A3A3A", "#F28C28", "#3A3A3A"), away=("plain", "#F28C28", "#3A3A3A", "#3A3A3A"),
   stadium="Hallasan Stadium", cap=15000, rival="bic", form="4-4-2",
   stad="Volcanic black-stone stands with stone grandfather statues at the gates.",
   style="Stone-faced defence.",
   hist="Named after the hareubang, the volcanic-rock 'stone grandfather' guardians of Jeju Island.")

t5(id="dsw", name="Darwin Saltwater", short="DSW", country="AUS", city="Darwin",
   founded=1969, nick=["The Salties", "Top Enders"], colors=("#556B2F", "#F4A261", "#FFFFFF"),
   home=("plain", "#556B2F", "#F4A261", "#FFFFFF"), away=("plain", "#F4A261", "#556B2F", "#556B2F"),
   stadium="Top End Oval", cap=12000, rival="pbs", form="4-4-2",
   stad="A tropical ground where the wet season makes every game a swamp battle.",
   style="Snapping, ambush football.",
   hist="Named after the saltwater crocodile of Australia's Top End.")

CLUBS = C
