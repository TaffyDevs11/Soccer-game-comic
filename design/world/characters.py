# -*- coding: utf-8 -*-
"""
Hand-written story characters. They are inserted into squads before the
generator fills the remaining places, and they keep these exact details.

Fields: club, name, nat, pos, no, age, ovr, h (height cm), skin, hair, look, bio
Optional: born (birthplace), pace (override), foot
"""

STORY_NOTE = (
    "The story's main character is MANDLA KHUMALO, BG Stars' 19-year-old No.10. His surname is "
    "the clan name of the Ndebele royal line, which ties him to the title 'Kings of the Pitch'. "
    "DANIEL KAMANGA is the club's greatest legend and the story's narrator. He tells Mandla's "
    "story from the commentary gantry and the touchline, and the comic often cuts back to his own "
    "playing days.")

LEGENDS = [
    dict(name="Daniel Kamanga", nat="ZIM", role="Narrator - BG Stars legend & club ambassador",
         look="Tall and lean, close-cropped greying hair, a calm half-smile; always in a tailored "
              "black suit with a red pocket square. Walks with a slight limp from the injury that "
              "ended his career.",
         bio="The classic No.10 of the 'Constellation II' side, BG Stars' all-time top scorer (211 "
             "goals) and record appearance-maker. He captained the club to its first Kings Cup and "
             "won the Golden Nkosi in the same season. A knee injury in a derby against BG United "
             "ended his career at 31, and he blames United's dark arts for it to this day. Now the "
             "club's ambassador and the voice of the story, he sees in Mandla Khumalo everything he "
             "was - and every mistake he made."),
    dict(name="Lindiwe 'Mama Stars' Ndlovu", nat="ZIM", role="BG Stars kit-woman since 1999",
         look="Small, round glasses, red head-wrap, never without a sewing kit.",
         bio="Has washed, stitched and folded every BG Stars shirt for over forty years. The "
             "players call her Mama Stars, and the dressing room is hers."),
    dict(name="Obadiah 'Captain' Sithole", nat="ZIM", role="1962 'Constellation' captain (deceased)",
         look="Seen in black-and-white flashbacks: barrel-chested, centre-parted hair, captain's "
              "armband tied with string.",
         bio="Captain of the original 1962 Constellation side. His statue stands outside the BG "
             "Constellation."),
]

P = []


def p(**k):
    P.append(k)


# ---------------------------------------------------------------- BG STARS
p(club="bgs", name="Mandla Khumalo", nat="ZIM", pos="CAM", no=10, age=19, ovr=84, h=176,
  skin="dark brown", hair="black", foot="Left",
  look="Slim, quick-footed, short twists with a shaved line on the left side; wears his "
       "grandfather's copper bracelet taped under his wristband.",
  bio="Main character. Grew up in Makokoba, three streets from the old railway yards where BG "
      "Stars were founded. Joined the academy at 9 after Daniel Kamanga spotted him playing "
      "barefoot. A classic No.10 - vision, a first touch like velvet, and a temper he is still "
      "learning to control. Starts the story at 84 and rising.")
p(club="bgs", name="Siyabonga Moyo-Johnson", nat="ZIM", pos="ST", no=9, age=24, ovr=88, h=184,
  skin="light brown", hair="black", born="Bulawayo",
  look="Coloured (mixed-race), athletic, tight curls, a thin scar through the right eyebrow; "
       "quiet and watchful.",
  bio="Dwight's twin brother. Siyabonga stayed in Zimbabwe and plays for the Stone Kings (the "
      "Zimbabwe national team), while Dwight took South African citizenship. A selfless, clinical "
      "No.9 who lives in his brother's shadow - for now.")
p(club="bgs", name="Tsepo Nleya", nat="ZIM", pos="RM", no=7, age=27, ovr=86, h=162, pace=97,
  skin="deep brown", hair="black",
  look="The shortest man on the pitch; shaved head, socks rolled down to his ankles like the "
       "old-timers, always grinning.",
  bio="An old-school touchline winger in a tactical age - he only wants to beat his man and "
      "cross. The fastest player in the Super Lions League (pace 97). Plays the right side of "
      "the diamond.")
p(club="bgs", name="Clark Harry", nat="ZIM", pos="CB", no=5, age=29, ovr=85, h=193,
  skin="pale", hair="red",
  look="White Zimbabwean, flame-red hair and beard, freckles, a broken nose that was never "
       "reset.",
  bio="A farm boy from Matabeleland South who heads everything. Calm, loyal and the dressing "
      "room's peacemaker. He and Dwight Moyo-Johnson have a history of clashes.")
p(club="bgs", name="Joey Coley", nat="ZIM", pos="GK", no=1, age=31, ovr=84, h=191,
  skin="fair", hair="blonde",
  look="White Zimbabwean, shoulder-length blonde hair tied back, always in a sleeveless keeper "
       "top.",
  bio="Eccentric, superstitious keeper who talks to his posts. A penalty specialist - saved three "
      "in a shoot-out against BG United in the Association Cup.")
p(club="bgs", name="Bongani Dube", nat="ZIM", pos="CDM", no=6, age=33, ovr=83, h=182,
  skin="dark brown", hair="black",
  look="Broad shoulders, grey creeping into his beard, captain's armband.",
  bio="Club captain. Played his first season alongside Daniel Kamanga at the end of the "
      "legend's career; he is the bridge between the two generations.")
p(club="bgs", name="Kwabena Owusu", nat="GHA", pos="CM", no=8, age=28, ovr=83, h=180,
  skin="deep brown", hair="black",
  look="Tall and composed, neat beard, a small Adinkra tattoo (Gye Nyame) on his forearm.",
  bio="Signed from Kumasi Adinkra. The engine of the diamond.")
p(club="bgs", name="Lwazi Ncube", nat="ZIM", pos="LM", no=11, age=23, ovr=81, h=178,
  skin="dark brown", hair="black", look="Lean, high-top fade, headband.",
  bio="Academy graduate, Mandla's best friend since childhood.")
p(club="bgs", name="Nkosana Mlilo", nat="ZIM", pos="RB", no=2, age=22, ovr=81, h=177,
  skin="deep brown", hair="black", look="Wiry, braids tied up, fearless in the tackle.",
  bio="Raw, quick, and still learning when to stay at home.")
p(club="bgs", name="Kudakwashe Marufu", nat="ZIM", pos="CB", no=4, age=26, ovr=81, h=188,
  skin="dark brown", hair="black", look="Heavy-set, goggles-style sports glasses.",
  bio="Clark Harry's partner at the back; reads the game rather than running it.")
p(club="bgs", name="Tafadzwa Gumbo", nat="ZIM", pos="LB", no=3, age=25, ovr=80, h=175,
  skin="dark brown", hair="black", look="Compact, shaved sides, gold chain under his shirt.",
  bio="An overlapping left-back with a hammer of a left foot.")

# ---------------------------------------------------------------- BG UNITED
p(club="bgu", name="Dwight Moyo-Johnson", nat="RSA", pos="ST", no=9, age=24, ovr=97, h=185,
  skin="light brown", hair="black", born="Bulawayo",
  look="Coloured (mixed-race), the same face as his twin but with bleached curls, diamond studs "
       "and a permanent smirk.",
  bio="The best striker in the world. Born in Bulawayo, he took South African citizenship at 17 "
      "and plays for Amabutho (the South African national team) - a betrayal Zimbabwe has never "
      "forgiven. Proud, arrogant and brilliant; he signed for BG United to beat his brother every "
      "week.")
p(club="bgu", name="Sanjay 'Speedy' Rodrigues", nat="RSA", pos="RW", no=11, age=26, ovr=89, h=172,
  pace=96, skin="light brown", hair="black",
  look="Indian South African from Durban, slick side-parted hair, thin moustache, lightning-bolt "
       "boots.",
  bio="Earned the nickname 'Speedy' as a schoolboy in Chatsworth. The only player who can match "
      "Tsepo Nleya for pace, and their touchline duels are the subplot of every derby.")
p(club="bgu", name="James Ebuka", nat="NGA", pos="CM", no=8, age=25, ovr=87, h=183,
  skin="deep brown", hair="black", born="Johannesburg",
  look="Tall and powerful, low fade, a small cross on a chain, serious eyes.",
  bio="Nigerian, raised in Johannesburg after his family was displaced by civil war in Nigeria "
      "and rebuilt their lives in South Africa. Box-to-box, tireless, and the conscience of the "
      "United dressing room. Chose to represent Nigeria (The Green Storm).")
p(club="bgu", name="Tawanda Chiweshe", nat="ZIM", pos="CB", no=4, age=30, ovr=86, h=190,
  skin="dark brown", hair="black", look="Shaved head, thick neck, a growl of a voice.",
  bio="BG United captain. The man accused of the tackle that ended Daniel Kamanga's career "
      "was his mentor - and Tawanda defends him to this day.")
p(club="bgu", name="Kwame Asante", nat="GHA", pos="LW", no=7, age=27, ovr=87, h=176,
  skin="deep brown", hair="black", look="Dreadlocks tied up, gap-toothed smile.",
  bio="Two-footed winger, a showman who celebrates with a dance from Accra's streets.")
p(club="bgu", name="Pieter Botha", nat="RSA", pos="GK", no=1, age=30, ovr=85, h=195,
  skin="pale", hair="light brown", look="Huge frame, buzz-cut, sunburned neck.",
  bio="Afrikaner keeper from the Free State; a wall in one-on-ones.")

# ---------------------------------------------------------------- DUBAI KINGS XI
p(club="dkx", name="Rafael Nascimento", nat="BRA", pos="CAM", no=10, age=27, ovr=92, h=174,
  skin="medium brown", hair="black", look="Bleached tips, gold chain, unbuttoned collar.",
  bio="The most expensive transfer in history. A dazzling playmaker who chose Dubai over "
      "Bulawayo - and the comic never lets him forget it.")
p(club="dkx", name="Moussa Ndour", nat="SEN", pos="ST", no=9, age=28, ovr=90, h=190,
  skin="deep brown", hair="black", look="Towering, shaved head, calm.",
  bio="A target man with a sniper's finish. Second only to Dwight Moyo-Johnson in the scoring "
      "charts.")
p(club="dkx", name="Lukas Krämer", nat="GER", pos="CB", no=5, age=30, ovr=88, h=192,
  skin="pale", hair="blonde", look="Crew cut, square jaw, captain's armband for Germany.",
  bio="Signed from Ruhr Glückauf for a world-record fee for a defender.")
p(club="dkx", name="Omar Al-Mansouri", nat="UAE", pos="CM", no=8, age=26, ovr=85, h=179,
  skin="olive", hair="black", look="Neat beard, slicked hair, always the first to the fans.",
  bio="Club captain and Dubai-born local hero, the bridge between the expensive stars and the "
      "city.")
p(club="dkx", name="Hamdan Al-Falasi", nat="UAE", pos="GK", no=1, age=29, ovr=84, h=188,
  skin="olive", hair="black", look="Tall, goatee, wears black gloves with gold fingertips.",
  bio="Emirati number one with lightning reflexes.")

# ---------------------------------------------------------------- OTHER HEADLINE STARS
p(club="kad", name="Kofi Mensah-Badu", nat="GHA", pos="CAM", no=10, age=25, ovr=89, h=175,
  skin="deep brown", hair="black", look="Kente-pattern headband, gold-capped tooth.",
  bio="'The Symbolist' - every goal celebration draws a different Adinkra symbol in the air.")
p(club="egr", name="Thabo Mokoena", nat="RSA", pos="ST", no=9, age=28, ovr=89, h=186,
  skin="dark brown", hair="black", look="Powerful, beard, tattooed miner's helmet on his arm.",
  bio="Soweto-born goal machine and Dwight's main rival for the Amabutho No.9 shirt.")
p(club="crh", name="Seif El-Masry", nat="EGY", pos="GK", no=1, age=30, ovr=90, h=194,
  skin="olive", hair="black", look="Tall, thick beard, falcon tattoo on the chest.",
  bio="The best goalkeeper in the world for two seasons running; Nkosi Gloves winner.")
p(club="mhv", name="Callum Ashworth", nat="ENG", pos="CDM", no=6, age=27, ovr=87, h=184,
  skin="fair", hair="brown", look="Buzz-cut, bee tattoo behind the ear.",
  bio="Manchester born and bred, the Hive's ball-winner and captain.")
p(club="gra", name="Iker Aranda", nat="ESP", pos="CM", no=8, age=26, ovr=91, h=172,
  skin="olive", hair="dark brown", look="Slight, floppy hair, quiet.",
  bio="La Escuela's genius - the best passer in the world.")
p(club="rgl", name="Moritz Hoffmann", nat="GER", pos="CB", no=4, age=28, ovr=87, h=191,
  skin="pale", hair="dark brown", look="Moustache, rolled sleeves.",
  bio="Miner's grandson, Ruhr Glückauf's iron man.")
p(club="fir", name="Riccardo Conti", nat="ITA", pos="CB", no=3, age=29, ovr=89, h=189,
  skin="olive", hair="black", look="Slicked-back hair, elegant even in a slide tackle.",
  bio="The best defender in Europe, a pure Firenze product.")
p(club="plu", name="Bakary Traoré", nat="FRA", pos="LW", no=7, age=23, ovr=89, h=180,
  skin="deep brown", hair="black", look="Lean, short twists, wide grin.",
  bio="From the Paris suburbs; the fastest dribbler in Europe.")
p(club="trj", name="Haruto Inoue", nat="JPN", pos="CAM", no=10, age=24, ovr=88, h=170,
  skin="fair", hair="black", look="Neat side-part, calm, thunderbolt boots.",
  bio="Asia's finest playmaker; idolises Mandla's mentor Daniel Kamanga.")
p(club="spr", name="Zhao Long", nat="CHN", pos="ST", no=9, age=27, ovr=85, h=187,
  skin="fair", hair="black", look="Tall, crew cut, dragon tattoo.",
  bio="China's record scorer.")
p(club="atp", name="Isaiah Freeman", nat="USA", pos="ST", no=9, age=25, ovr=87, h=183,
  skin="dark brown", hair="black", look="Locs, headband, huge smile.",
  bio="Atlanta's hometown hero, who spent his youth at an academy in Accra.")
p(club="tnc", name="Cuauhtémoc Xolotl", nat="MEX", pos="RW", no=11, age=26, ovr=88, h=175,
  skin="tan", hair="black", look="Long hair tied up, eagle tattoo on the back.",
  bio="'El Águila' - the fastest winger in the Americas.")
p(club="pal", name="Kauã Conceição", nat="BRA", pos="LW", no=7, age=21, ovr=89, h=174,
  skin="dark brown", hair="black", look="Afro, capoeira moves in every celebration.",
  bio="The next great Brazilian; the most talked-about young player after Mandla.")
p(club="rdp", name="Thiago Ledesma", nat="ARG", pos="CAM", no=10, age=29, ovr=90, h=171,
  skin="olive", hair="dark brown", look="Beard, headband, captain's band.",
  bio="Río de la Plata's maestro and captain - street football royalty.")
p(club="eld", name="Jhon Mina-Palacios", nat="COL", pos="CAM", no=10, age=27, ovr=87, h=178,
  skin="dark brown", hair="black", look="Gold boots, bleached mohawk.",
  bio="El Dorado's golden boy.")
p(club="ufm", name="Ezequiel Sosa", nat="ARG", pos="GK", no=1, age=47, ovr=72, h=186,
  skin="fair", hair="grey", look="Grey beard, woolly hat, unbreakable.",
  bio="The oldest player in the World League; player-coach at the end of the world.")

PLAYERS = P

# ---------------------------------------------------------------- KEY STAFF
STAFF = {
    "bgs": dict(
        manager=dict(name="Nkululeko Mpofu", nat="ZIM", age=58,
                     look="Tall and upright, grey-flecked beard, rectangular reading glasses, a red "
                          "wool scarf in every weather.",
                     bio="'The Professor'. Played centre-back beside Daniel Kamanga and later "
                         "taught mathematics. He invented BG Stars' diamond and believes the "
                         "No.10 is the most important position in football."),
        assistant=dict(name="Thandiwe Sibanda", nat="ZIM", age=41,
                       look="Short natural hair, tablet always in hand, track jacket zipped to "
                            "the chin.",
                       bio="Former Zimbabwe women's international and the club's head of "
                           "analysis. The only person Mandla is truly afraid of.")),
    "bgu": dict(
        manager=dict(name="Farai Mutasa", nat="ZIM", age=51,
                     look="Sharp three-piece navy suits, shaved head, gold-rimmed glasses, never "
                          "raises his voice.",
                     bio="'The Architect'. A former BG Stars academy coach who left after a bitter "
                         "fall-out. Builds attacking teams that are thrilling to watch - and "
                         "always seem to get the decisions."),
        assistant=dict(name="Rui Fontes", nat="POR", age=55,
                       look="Silver ponytail, tanned, sunglasses on his head.",
                       bio="A Portuguese tactician who followed the money to Africa, Mutasa's "
                           "right-hand man for ten years.")),
    "dkx": dict(
        manager=dict(name="Álvaro Iturbe", nat="ESP", age=54,
                     look="Grey stubble, black turtleneck, expensive watch.",
                     bio="A possession purist hired from Granada Alhambra for an eye-watering fee."),
        assistant=dict(name="Hamad Al-Ketbi", nat="UAE", age=47,
                       look="Traditional kandura on match days, tracksuit in training.",
                       bio="A former Kings XI player; the club's link to its founders.")),
}
