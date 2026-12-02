# -*- coding: utf-8 -*-
"""
Name pools and appearance profiles by nationality / community.
Used by build_world.py to generate players, managers and assistants
deterministically (fixed random seed) so the register never changes
between builds unless the data changes.

Each group: first names, surnames, skin tones (weighted), hair colours.
"""

SKIN = {  # label -> hex (used in-game for the player model)
    "deep brown": "#4A2C1D", "dark brown": "#5C3A24", "medium brown": "#7A4E2D",
    "light brown": "#A06A42", "tan": "#B98559", "olive": "#C8996B",
    "fair": "#E2B48C", "pale": "#F0CDB0",
}

G = {}


def grp(key, first, last, skin, hair=("black",), eyes=("brown",)):
    G[key] = dict(first=first.split(), last=last.split(), skin=skin, hair=hair, eyes=eyes)


AFR_SKIN = [("deep brown", 4), ("dark brown", 5), ("medium brown", 2)]
NAFR_SKIN = [("tan", 3), ("olive", 4), ("light brown", 2), ("medium brown", 1)]
EUR_SKIN = [("pale", 4), ("fair", 5), ("olive", 1)]
SEUR_SKIN = [("fair", 3), ("olive", 5), ("tan", 1)]
EASIA_SKIN = [("fair", 5), ("pale", 2), ("olive", 2)]
SEASIA_SKIN = [("olive", 3), ("tan", 4), ("light brown", 3)]
SASIA_SKIN = [("light brown", 4), ("medium brown", 4), ("tan", 2)]
LATAM_SKIN = [("olive", 3), ("tan", 4), ("light brown", 3), ("fair", 1)]
MIX_SKIN = [("light brown", 3), ("tan", 3), ("medium brown", 3), ("olive", 1)]
EUR_HAIR = ("brown", "dark brown", "blonde", "black", "light brown", "red", "dirty blonde")

# --- Africa -------------------------------------------------------------
grp("zim_ndebele",
    "Sipho Thabani Lwazi Nkosana Bongani Sibusiso Mthokozisi Ndumiso Mxolisi Nqobile Themba "
    "Lindani Khulekani Mduduzi Sizwe Nkululeko Busani Mbekezeli Zenzo Langelihle Thulani Qhawe",
    "Ncube Sibanda Dube Moyo Ndlovu Mpofu Nkomo Mlilo Tshuma Mathe Nyathi Mguni Khumalo "
    "Masuku Ngwenya Sithole Gumede Mabhena Ndebele Zulu Nleya Mhlanga Bhebhe", AFR_SKIN)
grp("zim_shona",
    "Tendai Tafadzwa Farai Kudakwashe Tinashe Takudzwa Nyasha Tatenda Simbarashe Munyaradzi "
    "Rutendo Anesu Tawanda Blessing Panashe Kudzai Ruvimbo Tapiwa Ngonidzashe Tonderai Fadzai",
    "Chikore Mutasa Chigumba Marufu Mapfumo Gumbo Mhofu Chiweshe Makoni Mushonga Zvobgo "
    "Dzvairo Chinyama Mukanya Gwaradzimba Nyamande Chirwa Madzima Tsvangirai Mlambo Hove",
    AFR_SKIN)
grp("zim_white",
    "Clark Joey Craig Graham Ross Duncan Gareth Brendan Ryan Callum Hayden Liam Kieran Shaun",
    "Harry Coley Ferreira McKenzie Van Rooyen Whitfield Carter Ellis Rhodes Pearce Fletcher "
    "Stanton Holloway", EUR_SKIN, EUR_HAIR, ("blue", "green", "brown", "grey"))
grp("rsa_zulu",
    "Sibusiso Thabo Mandla Sifiso Bheki Lungelo Sandile Nhlanhla Siyabonga Mlungisi Musa "
    "Ayanda Lwandle Njabulo Phumlani Sbu Thulani Khaya Zakhele Mpumelelo",
    "Dlamini Ndlovu Mkhize Zungu Mthembu Ngcobo Khanyile Shabalala Buthelezi Cele Ntuli "
    "Mabaso Gumede Mthethwa Hadebe Zwane Majola Biyela", AFR_SKIN)
grp("rsa_xhosa",
    "Lwazi Sipho Luvuyo Mzwandile Siyamthanda Lindokuhle Athenkosi Ongezwa Lukhanyo Unathi "
    "Xola Anele Lundi Sinethemba Zola Mihlali",
    "Mbeki Nkosi Qwabe Magwaza Sobukwe Mtshali Gqoba Mabandla Ntshona Jonas Mavuso Tshabalala "
    "Bokwe Hlathi Dyani", AFR_SKIN)
grp("rsa_sotho",
    "Tsepo Thabiso Lerato Katlego Kagiso Tumelo Neo Teboho Kabelo Lebogang Mpho Tshepiso "
    "Rethabile Karabo Retselisitsoe",
    "Mokoena Molefe Nkoana Mofokeng Sello Motaung Lekota Mahlangu Ramaphosa Seema Letsoalo "
    "Mokwena Mohapi Thobejane", AFR_SKIN)
grp("rsa_afrikaner",
    "Pieter Johan Hendrik Willem Gerhard Jaco Ruan Francois Morne Dewald Wian Stefan Riaan",
    "van der Merwe Botha du Plessis Steyn Pretorius Venter Nel Kruger Coetzee Joubert "
    "Swanepoel Olivier Bekker", EUR_SKIN, EUR_HAIR, ("blue", "green", "grey", "brown"))
grp("rsa_english",
    "Dylan Warren Bradley Grant Matthew Sean Tyrone Keegan Jason Lance Darren",
    "Smith Taylor Wilson Clarke Hughes Morgan Dixon Murray Parker Bell Reid Shaw",
    EUR_SKIN, EUR_HAIR, ("blue", "green", "grey", "brown"))
grp("rsa_indian",
    "Sanjay Kevin Ravi Nikhil Deshan Kumaran Pravin Rajesh Yuvan Kiran Ashwin Vishal Shiven",
    "Naidoo Pillay Moodley Govender Reddy Chetty Singh Rodrigues Maharaj Padayachee Moonsamy "
    "Ramlall Perumal", SASIA_SKIN)
grp("rsa_coloured",
    "Dwight Siyabonga Ashley Reagan Ebrahim Shane Brandon Mogamat Quinton Nathan Clint Waleed "
    "Jody Reece",
    "Moyo-Johnson Adams Daniels Petersen Abrahams Jacobs Hendricks Williams Isaacs Arendse "
    "February Fortuin Booysen Solomons", MIX_SKIN, ("black", "dark brown"), ("brown", "hazel", "green"))
grp("gha",
    "Kwame Kofi Kwabena Yaw Kojo Kwaku Kwesi Fiifi Nana Ebo Akwasi Selorm Elikem Nii Kpakpo "
    "Ato Mawuli Edem",
    "Mensah Owusu Asante Boateng Addo Ofori Appiah Agyeman Amankwah Darko Quaye Tetteh Kufuor "
    "Badu Ansah Opoku Larbi Amoako Tagoe", AFR_SKIN)
grp("bot",
    "Kagiso Tebogo Onalenna Kabo Thato Mpho Lesedi Boitumelo Tumisang Oratile Kgosi Gape "
    "Tshepo Goitseone",
    "Masire Khama Mogae Seretse Molefhe Kgosietsile Ramotswe Mmusi Sebego Nkwe Gaolathe "
    "Motsumi Phiri Letsholo", AFR_SKIN)
grp("egy",
    "Omar Youssef Karim Ahmed Mostafa Mahmoud Tarek Hossam Amr Sherif Khaled Ziad Hany Wael "
    "Seif Ramy Islam Adham Marwan",
    "El-Sayed Hassanein Fawzy Abdelrahman El-Masry Mansour Soliman Ragab Gaber Shawky Kamel "
    "Naguib Fathy Hegazy Zaki Badawi Darwish Ibrahim", NAFR_SKIN)
grp("ken",
    "Brian Kevin Dennis Victor Collins Eric Allan Kipchoge Wanjala Otieno Kamau Mutua Ochieng "
    "Barasa Wekesa Onyango Kiplagat",
    "Mwangi Odhiambo Kariuki Wanyama Njoroge Omondi Kibet Cheruiyot Mutiso Wafula Ndegwa "
    "Owino Kimani Rotich Nyaga Ouma", AFR_SKIN)
grp("nga_yoruba",
    "Ademola Babatunde Oluwaseun Tunde Femi Kayode Segun Olamide Damilola Ayodele Bolaji "
    "Adebayo Gbenga Tobi Kolawole",
    "Adeyemi Okonjo Balogun Adebayo Ogunleye Akinola Fashola Oyelaran Ajayi Bankole "
    "Olatunji Ogundipe Adewale Ilori", AFR_SKIN)
grp("nga_igbo",
    "James Chukwuemeka Obinna Ikenna Chidi Nnamdi Emeka Uche Kelechi Somto Chinedu Ifeanyi "
    "Onyekachi Ebuka Tochukwu",
    "Ebuka Okafor Nwosu Eze Okeke Obi Nwachukwu Uzoma Anyanwu Okonkwo Igwe Onuoha Chukwu "
    "Ezeani Mbah", AFR_SKIN)
grp("nga_hausa",
    "Abubakar Musa Ibrahim Sani Yusuf Aminu Bashir Usman Shehu Kabiru Nasir Haruna",
    "Bello Abdullahi Danjuma Lawal Garba Shagari Tanko Yakubu Sule Mohammed Dikko Umaru",
    AFR_SKIN)
grp("rwa",
    "Jean-Paul Eric Olivier Emmanuel Patrick Thierry Innocent Fabrice Yves Claude Didier "
    "Aimable Djihad Kevin",
    "Mugisha Habimana Niyonzima Uwimana Nshuti Hakizimana Ndayishimiye Mutabazi Gasana "
    "Rwigema Bizimana Kagame Ishimwe Manzi", AFR_SKIN)
grp("ang",
    "João Manuel Paulo António Edson Mateus Gelson Hélder Wilson Nelson Djalma Fredy "
    "Ary Kiesse",
    "Neto Santos da Silva Cassule Mbala Kiala Lukoki Domingos Mabululu Quissanga Zola "
    "Fernandes Tchikumbi Pedro", AFR_SKIN)
grp("eth",
    "Abebe Dawit Getachew Yonas Haile Tesfaye Solomon Bereket Kebede Mesfin Amanuel Henok "
    "Biniam Gebre",
    "Tadesse Bekele Wolde Mengistu Alemu Girma Hailu Desta Asfaw Tekle Negash Abera Lemma "
    "Gebremedhin", [("medium brown", 4), ("dark brown", 4), ("light brown", 2)])
grp("mar",
    "Youssef Hakim Achraf Sofiane Ilyas Anas Mehdi Yassine Reda Amine Hamza Zakaria Ayoub "
    "Nabil Othmane",
    "El Amrani Benali Ziani Bennani Alaoui Tazi Idrissi Chraibi Belhaj Ouahbi El Khayati "
    "Lahlou Berrada Fassi", NAFR_SKIN)
grp("sen",
    "Moussa Cheikh Ibrahima Mamadou Pape Abdoulaye Ousmane Babacar Lamine Alioune Modou "
    "Saliou Idrissa Malick",
    "Ndiaye Diop Fall Sow Sarr Gueye Diallo Faye Ba Ndour Seck Thiam Mbaye Cisse Kane",
    [("deep brown", 6), ("dark brown", 4)])

# --- North & South America ----------------------------------------------
grp("usa_w",
    "Tyler Brandon Cody Jake Austin Connor Hunter Logan Mason Wyatt Garrett Colton Bryce",
    "Miller Anderson Thompson Walker Hayes Brooks Sullivan Carter Bennett Harper Reed Coleman",
    EUR_SKIN, EUR_HAIR, ("blue", "green", "brown", "hazel"))
grp("usa_b",
    "DeAndre Marcus Jalen Darnell Terrence Isaiah Malik Andre Trevon Jordan Xavier Elijah Kendrick",
    "Washington Jackson Jefferson Robinson Freeman Banks Battle Gaines Mosley Booker Wright Holmes",
    AFR_SKIN)
grp("usa_h",
    "Diego Mateo Adrian Gabriel Julian Christian Angel Rafael Antonio Eduardo",
    "Garcia Martinez Rodriguez Lopez Hernandez Torres Ramirez Flores Vargas Castillo",
    LATAM_SKIN)
grp("mex",
    "Luis Jesús Alejandro Miguel Ángel Javier Héctor Raúl Hugo Rodrigo Emilio Santiago "
    "Iván Érick Uriel Cuauhtémoc",
    "Hernández González Ramírez Sánchez Morales Ortiz Gutiérrez Mendoza Reyes Cruz Aguilar "
    "Chávez Navarro Ochoa Salcedo Xolotl Tlaloc", LATAM_SKIN)
grp("jam",
    "Andre Ricardo Damion Kemar Leon Shamar Rohan Kevaughn Jevaughn Romario Dwayne Omari "
    "Tafari Marlon",
    "Campbell Brown Williams Gordon Lawrence McCleary Bailey Morrison Grant Henry Francis "
    "Chambers Blake Powell", AFR_SKIN)
grp("crc",
    "Keylor Bryan Joel Celso Randall Kendall Álvaro Yeltsin Ariel Johan Allan Jurguens",
    "Solano Vargas Bolaños Ruiz Mora Calvo Jiménez Rojas Arias Quesada Salazar Campos",
    LATAM_SKIN)
grp("arg",
    "Facundo Matías Nicolás Gonzalo Lautaro Franco Joaquín Agustín Tomás Leandro Emiliano "
    "Ezequiel Thiago Valentín",
    "Fernández Pereyra Romero Acosta Medina Benítez Suárez Herrera Giménez Ledesma Sosa "
    "Aguirre Domínguez Correa", SEUR_SKIN, ("black", "dark brown", "brown"))
grp("bra",
    "Gabriel Lucas Matheus Vinícius Rafael Pedro Thiago Caio Bruno Diego Wellington "
    "Juninho Rodrygo Éverton Danilo Kauã Yago",
    "Silva Santos Oliveira Souza Lima Pereira Costa Ferreira Almeida Nascimento Carvalho "
    "Barbosa Rocha Araújo Moreira Batista Conceição", MIX_SKIN + [("dark brown", 3), ("fair", 1)])
grp("col",
    "Juan Andrés Camilo Sebastián Carlos Jhon Wílmar Yerry Duván Mateus Jefferson Daniel",
    "Rodríguez Cuadrado Mina Valencia Zapata Arango Murillo Borja Montoya Quintero Restrepo "
    "Palacios", LATAM_SKIN + [("dark brown", 2)])
grp("chi",
    "Arturo Alexis Claudio Gary Mauricio Charles Esteban Felipe Matías Cristóbal Vicente",
    "Vidal Sánchez Bravo Medel Isla Aránguiz Pinilla Valdivia Millar Huenchullán Catrileo "
    "Painemal", LATAM_SKIN)
grp("per",
    "Paolo Renato Yoshimar Christian Edison Luis Raziel Piero Gianluca André",
    "Guerrero Carrillo Advíncula Cueva Flores Mamani Quispe Huamán Condori Yotún Tapia "
    "Callens", LATAM_SKIN)

# --- Europe -------------------------------------------------------------
grp("eng",
    "Harry Jack Oliver George Charlie Alfie Reece Callum Jordan Kieran Declan Marcus Mason "
    "Tyrese Ollie Ben",
    "Smith Jones Walker Wright Hughes Edwards Turner Cooper Ward Morris Bailey Fletcher "
    "Barnes Webb Holt Ashworth", EUR_SKIN + [("dark brown", 2), ("medium brown", 1)], EUR_HAIR,
    ("blue", "green", "brown", "grey", "hazel"))
grp("sco",
    "Callum Ewan Fraser Angus Lachlan Ruaridh Hamish Kyle Scott Craig Euan Murdo",
    "MacLeod Campbell Robertson Stewart Murray Fraser Douglas McGregor Sinclair Duncan "
    "Mackay Burns", EUR_SKIN, EUR_HAIR + ("red", "ginger"), ("blue", "green", "grey"))
grp("fra",
    "Lucas Hugo Théo Antoine Maxime Kylian Ousmane Moussa Adrien Raphaël Mathis Enzo Bakary "
    "Ibrahim Yanis",
    "Martin Bernard Dubois Moreau Laurent Lefèvre Girard Fournier Mercier Traoré Koné Camara "
    "Diaby Benhamou Rousseau", EUR_SKIN + AFR_SKIN[:2] + NAFR_SKIN[:1], EUR_HAIR)
grp("esp",
    "Pablo Álvaro Sergio Marcos Iker Unai Jordi Pau Rubén Adrián Hugo Nacho Mikel Dani",
    "García Martínez López Sánchez Navarro Iglesias Ruiz Ortega Castro Vidal Morales "
    "Etxeberria Puig Aranda", SEUR_SKIN, ("black", "dark brown", "brown"))
grp("por",
    "João Tiago Rúben Bernardo Diogo Gonçalo Rafael Nuno André Vitinha Francisco Rodrigo",
    "Silva Ferreira Costa Mendes Neves Carvalho Gomes Pinto Moutinho Teixeira Lopes Sousa",
    SEUR_SKIN + [("medium brown", 1), ("dark brown", 1)])
grp("pol",
    "Kamil Jakub Piotr Krzysztof Mateusz Łukasz Bartosz Tomasz Wojciech Michał Paweł Szymon",
    "Kowalski Nowak Wiśniewski Lewandowicz Zieliński Szymański Woźniak Kamiński Grabowski "
    "Pawlak Krawczyk Dudek", EUR_SKIN, EUR_HAIR, ("blue", "grey", "green", "brown"))
grp("ita",
    "Marco Alessandro Lorenzo Federico Matteo Andrea Davide Nicolò Giacomo Riccardo Gianluca "
    "Stefano Simone",
    "Rossi Russo Ferrari Esposito Bianchi Romano Colombo Ricci Marino Greco Bruno Gallo "
    "Conti De Luca", SEUR_SKIN, ("black", "dark brown", "brown"))
grp("ger",
    "Lukas Leon Jonas Felix Niklas Maximilian Tim Jannik Florian Kai Julian Moritz Leroy Serdar",
    "Müller Schmidt Schneider Fischer Weber Becker Hoffmann Wagner Schäfer Koch Richter "
    "Krämer Wolf Yilmaz", EUR_SKIN + [("medium brown", 1), ("olive", 1)], EUR_HAIR,
    ("blue", "grey", "green", "brown"))
grp("ned",
    "Daan Sem Bram Jesse Ruben Stijn Lars Virgil Frenkie Denzel Ryan Jurriën Teun",
    "de Jong van Dijk Bakker Visser Smit Meijer de Boer Mulder Bosch Vos Peters Hendriks "
    "Kluivers", EUR_SKIN + [("dark brown", 2), ("medium brown", 1)], EUR_HAIR,
    ("blue", "grey", "green", "brown"))
grp("rus",
    "Aleksandr Dmitri Sergei Ivan Artem Nikita Maksim Andrei Yuri Pavel Kirill Roman",
    "Ivanov Smirnov Kuznetsov Popov Sokolov Volkov Morozov Petrov Fedorov Orlov Zaytsev "
    "Belov", EUR_SKIN, EUR_HAIR, ("blue", "grey", "green", "brown"))

# --- Asia & Oceania -----------------------------------------------------
grp("jpn",
    "Takumi Kaoru Daichi Ritsu Takefusa Yuto Kyogo Wataru Hiroki Shoya Ko Daizen Ayase Haruto",
    "Sato Suzuki Takahashi Tanaka Watanabe Ito Yamamoto Nakamura Kobayashi Kato Yoshida "
    "Yamada Matsuda Inoue", EASIA_SKIN)
grp("chn",
    "Wei Lei Hao Jun Tao Yang Peng Chen Bin Xin Long Zhi Jie Rui",
    "Wang Li Zhang Liu Chen Yang Zhao Huang Zhou Wu Xu Sun Zhu Ma", EASIA_SKIN)
grp("ind",
    "Sunil Gurpreet Sandesh Anirudh Lallianzuala Sahal Ashique Jeakson Manvir Akash Rahul "
    "Arjun Vikram Brandon",
    "Chhetri Singh Jhingan Thapa Chhangte Samad Kuruniyan Bose Fernandes Pillai Das "
    "Banerjee Nair Menon", SASIA_SKIN)
grp("ksa",
    "Salem Fahad Abdullah Saud Nawaf Yasser Turki Sultan Faisal Mohammed Hattan Firas",
    "Al-Dawsari Al-Shahrani Al-Faraj Al-Owais Al-Bulaihi Al-Ghannam Al-Malki Al-Qahtani "
    "Al-Harbi Al-Otaibi Al-Shehri Al-Zahrani", NAFR_SKIN)
grp("uae",
    "Hamad Rashid Khalifa Saeed Mansour Ali Omar Majid Zayed Hamdan Ahmed Yousef",
    "Al-Ketbi Al-Mansouri Al-Hammadi Al-Shamsi Al-Nuaimi Al-Mazrouei Al-Kaabi Al-Suwaidi "
    "Al-Falasi Al-Dhaheri Al-Marri Al-Blooshi", NAFR_SKIN)
grp("vie",
    "Quang Văn Tuấn Đức Minh Hùng Thành Hoàng Công Duy Tiến Phượng",
    "Nguyễn Trần Lê Phạm Hoàng Vũ Đặng Bùi Đỗ Hồ Ngô Dương", SEASIA_SKIN)
grp("tha",
    "Chanathip Teerasil Supachok Theerathon Kawin Ekanit Suphanat Sarach Bordin Pansa Thitipan",
    "Songkrasin Dangda Sarachat Bunmathan Thamsatchanan Panya Mueanta Yooyen Phala Hemviboon "
    "Puangchan", SEASIA_SKIN)
grp("isr",
    "Eran Yossi Tomer Omer Dor Itay Eli Shon Manor Gil Oscar Liel",
    "Cohen Levi Mizrahi Peretz Biton Dahan Avraham Friedman Golan Katz Zahavi Atar",
    SEUR_SKIN + NAFR_SKIN[:2], ("black", "dark brown", "brown"))
grp("mas",
    "Safawi Faisal Arif Akhyar Syamer Hadi Aiman Azam Haziq Luqman Darren Kevin Kumar",
    "Rasid Halim Aiman Rashid Kutty Fazly Hakimi Nordin Tan Lok Selvam Ismail",
    SEASIA_SKIN + [("light brown", 2)])
grp("kor",
    "Min-jae Heung-min In-beom Kang-in Hee-chan Jae-sung Seung-ho Woo-young Gue-sung Hyun-woo "
    "Ji-sung Tae-hwan",
    "Kim Lee Park Choi Jung Kang Cho Yoon Jang Lim Han Oh", EASIA_SKIN)
grp("aus",
    "Mitchell Jackson Riley Harry Aaron Mathew Lachlan Connor Bailey Cooper Awer Nestory",
    "Ryan Irvine Mooy Leckie Boyle Souttar Hrustic Baccus Goodwin Duke Mabil Kuol",
    EUR_SKIN + [("dark brown", 2), ("deep brown", 1), ("olive", 1)], EUR_HAIR)
grp("nzl",
    "Chris Winston Liberato Marko Matthew Elijah Tim Ryan Callum Sarpreet Tane Wiremu Rangi",
    "Wood Reid Cacace Stamenić Garbett Just Payne Thomas McCowatt Singh Ngata Parata Tamihana",
    EUR_SKIN + [("light brown", 2), ("medium brown", 1)], EUR_HAIR)

# --- nationality -> weighted community groups ----------------------------
NAT_GROUPS = {
    "ZIM": [("zim_ndebele", 5), ("zim_shona", 5), ("zim_white", 1)],
    "RSA": [("rsa_zulu", 4), ("rsa_xhosa", 3), ("rsa_sotho", 3), ("rsa_afrikaner", 1),
            ("rsa_english", 1), ("rsa_indian", 1), ("rsa_coloured", 2)],
    "GHA": [("gha", 1)], "BOT": [("bot", 1)], "EGY": [("egy", 1)], "KEN": [("ken", 1)],
    "NGA": [("nga_yoruba", 3), ("nga_igbo", 3), ("nga_hausa", 2)],
    "RWA": [("rwa", 1)], "ANG": [("ang", 1)], "ETH": [("eth", 1)], "MAR": [("mar", 1)],
    "SEN": [("sen", 1)],
    "USA": [("usa_w", 4), ("usa_b", 3), ("usa_h", 3)], "MEX": [("mex", 1)],
    "JAM": [("jam", 1)], "CRC": [("crc", 1)],
    "ARG": [("arg", 1)], "BRA": [("bra", 1)], "COL": [("col", 1)], "CHI": [("chi", 1)],
    "PER": [("per", 1)],
    "ENG": [("eng", 1)], "SCO": [("sco", 1)], "FRA": [("fra", 1)], "ESP": [("esp", 1)],
    "POR": [("por", 1)], "POL": [("pol", 1)], "ITA": [("ita", 1)], "GER": [("ger", 1)],
    "NED": [("ned", 1)], "RUS": [("rus", 1)],
    "JPN": [("jpn", 1)], "CHN": [("chn", 1)], "IND": [("ind", 1)], "KSA": [("ksa", 1)],
    "UAE": [("uae", 1)], "VIE": [("vie", 1)], "THA": [("tha", 1)], "ISR": [("isr", 1)],
    "MAS": [("mas", 1)], "KOR": [("kor", 1)],
    "AUS": [("aus", 1)], "NZL": [("nzl", 1)],
}

# Famous real footballers - generated names that match are re-rolled.
BLOCKLIST = set("""
Mohamed Salah|Sadio Mane|Kylian Mbappe|Lionel Messi|Cristiano Ronaldo|Harry Kane|Son Heung-min|
Kim Min-jae|Lee Kang-in|Hwang Hee-chan|Virgil van Dijk|Frenkie de Jong|Achraf Hakimi|Hakim Ziyech|
Riyad Mahrez|Victor Osimhen|Ademola Lookman|Sunil Chhetri|Gurpreet Singh|Sandesh Jhingan|
Takefusa Kubo|Kaoru Mitoma|Wataru Endo|Daichi Kamada|Chanathip Songkrasin|Teerasil Dangda|
Salem Al-Dawsari|Arturo Vidal|Alexis Sanchez|Claudio Bravo|Gary Medel|Paolo Guerrero|
Keylor Navas|Bryan Ruiz|Joel Campbell|Juan Cuadrado|Yerry Mina|Duvan Zapata|Chris Wood|
Winston Reid|Mathew Leckie|Aaron Mooy|Harry Souttar|Mitchell Duke|Riley McGree|Jackson Irvine|
Kevin Prince|Andre Ayew|Thomas Partey|Mohammed Kudus|Kwame Nkrumah|Jay-Jay Okocha|
Nwankwo Kanu|Didier Drogba|Samuel Eto'o|Yaya Toure|Emmanuel Adebayor|George Weah|
Benni McCarthy|Lucas Radebe|Teko Modise|Khama Billiat|Marvelous Nakamba|Knowledge Musona|
Peter Ndlovu|Bruce Grobbelaar|Moses Chunga|Ahmed Hassan|Mohamed Aboutrika|Essam El-Hadary|
Hossam Hassan|Michael Olunga|Victor Wanyama|Dennis Oliech|Pape Diouf|Moussa Sow|Idrissa Gueye|
Cheikhou Kouyate|Ismaila Sarr|Edouard Mendy|Kalidou Koulibaly|Yassine Bounou|Sofiane Boufal|
Youssef En-Nesyri|Hakim Ziyech|Pablo Sarabia|Sergio Ramos|Iker Casillas|Marcos Alonso|
Luis Suarez|Diego Forlan|Gabriel Jesus|Vinicius Junior|Lucas Paqueta|Bruno Guimaraes|
Danilo Pereira|Rafael Leao|Joao Felix|Ruben Dias|Bernardo Silva|Diogo Jota|Joao Cancelo|
Thomas Muller|Leon Goretzka|Kai Havertz|Leroy Sane|Florian Wirtz|Jamal Musiala|Marco Rossi|
Federico Chiesa|Lorenzo Insigne|Andrea Pirlo|Matteo Darmian|Robert Lewandowski|Jakub Kiwior|
Piotr Zielinski|Kamil Glik|Wojciech Szczesny|Aleksandr Golovin|Artem Dzyuba|Igor Akinfeev|
Harry Maguire|Jack Grealish|Declan Rice|Marcus Rashford|Reece James|Mason Mount|Jordan Henderson|
Kieran Trippier|Callum Wilson|Ben White|Scott McTominay|Andrew Robertson|Kieran Tierney|
Lucas Hernandez|Theo Hernandez|Antoine Griezmann|Ousmane Dembele|Moussa Diaby|Hugo Lloris|
Adrien Rabiot|Raphael Varane|Pedro Neto|Wei Shihao|Wu Lei|Hao Junmin|Quang Hai|Nguyen Quang Hai|
Eran Zahavi|Manor Solomon|Safawi Rasid|Faisal Halim|Christian Pulisic|Tyler Adams|Weston McKennie|
DeAndre Yedlin|Jordan Morris|Raul Jimenez|Hirving Lozano|Javier Hernandez|Guillermo Ochoa|
Edson Alvarez|Hector Herrera|Leon Bailey|Michail Antonio|Andre Blake|Facundo Medina|
Lautaro Martinez|Emiliano Martinez|Nicolas Otamendi|Enzo Fernandez|Julian Alvarez|Paulo Dybala
""".replace("\n", "").split("|"))
