"""Mindanao geography: the six regions and their first-level units.

REAL DATA. Region and province names, PSGC codes, capitals and gateways follow
the PSA Philippine Standard Geographic Code. Two boundary facts worth stating
because they surprise people:

  * Sulu sits under Region IX here, not BARMM. The Supreme Court ruling of
    September 2024 (Province of Sulu v. Medialdea) excluded Sulu from the
    Bangsamoro Autonomous Region after the province voted against the Organic
    Law, and it reverted to Zamboanga Peninsula.
  * Maguindanao became Maguindanao del Norte and Maguindanao del Sur in 2022
    (RA 11550, plebiscite 17 September 2022).

Region outlines are coastal waypoints, not survey data -- they are accurate
enough that a pin placed from its real coordinates lands in the right province,
which is all the atlas map asks of them.

access_score: 5 = jet airport inside the unit, 4 = airport within two hours,
3 = sealed highway from an airport, 2 = ferry or long mountain road,
1 = ferry plus habal-habal. The visit generator reads it.
"""

from projection import blob, multipath, path

# ---------------------------------------------------------------- regions ----
# outline: coastal waypoints as (lon, lat), traced clockwise.
# islands: (lon, lat, rx_deg, ry_deg, rotation_deg) blobs appended as subpaths.

REGIONS = [
    {
        "region_id": 9,
        "slug": "zamboanga-peninsula",
        "psgc_code": "0900000000",
        "name": "Zamboanga Peninsula",
        "roman_numeral": "IX",
        "short_name": "Zamboanga",
        "seat": "Pagadian City",
        "map_fill": "#D5E5DD",
        "sort_order": 6,
        "blurb": (
            "The long south-west arm of Mindanao, where Chavacano is the street "
            "language and the Sama, Yakan, Subanen and Tausug coasts meet. Pink "
            "coral sand, Spanish bastions, the country's densest weaving "
            "traditions, and since 2024 the Sulu archipelago again."
        ),
        "label": (122.55, 7.60),
        "outline": [
            (123.42, 8.68), (123.60, 8.20), (123.55, 7.95), (123.75, 7.90),
            (123.50, 7.70), (123.10, 7.40), (122.55, 7.25), (122.20, 6.95),
            (121.95, 6.90), (122.05, 7.45), (122.10, 7.75), (122.30, 7.95),
            (122.60, 8.15), (123.00, 8.45),
        ],
        "islands": [
            (121.00, 6.03, 0.33, 0.13, 10),    # Jolo and the Sulu chain
            (120.30, 5.60, 0.22, 0.10, 25),    # Pata / Siasi group
            # Offshore from Dapitan; small, but the atlas has destinations on both.
            (123.32, 8.81, 0.05, 0.04, 0),     # Aliguay
            (123.38, 8.77, 0.04, 0.03, 0),     # Selinog
        ],
    },
    {
        "region_id": 10,
        "slug": "northern-mindanao",
        "psgc_code": "1000000000",
        "name": "Northern Mindanao",
        "roman_numeral": "X",
        "short_name": "Northern Mindanao",
        "seat": "Cagayan de Oro City",
        "map_fill": "#CBE0D6",
        "sort_order": 3,
        "blurb": (
            "Mindanao's front door. White-water rapids at Cagayan de Oro, the "
            "pineapple-and-pine highlands of Bukidnon, Maria Cristina's falls at "
            "Iligan, and Camiguin -- the island with seven volcanoes and a "
            "cemetery under the sea."
        ),
        "label": (124.40, 8.30),
        "outline": [
            (123.80, 8.10), (124.24, 8.26), (124.65, 8.52), (125.00, 8.72),
            (125.30, 8.95), (125.40, 8.60), (125.30, 8.10), (125.25, 7.70),
            (124.95, 7.60), (124.45, 7.75), (124.00, 7.80), (123.85, 8.00),
        ],
        "islands": [
            (124.72, 9.17, 0.17, 0.14, 0),     # Camiguin
            (123.78, 8.33, 0.22, 0.30, 0),     # Misamis Occidental strip
        ],
    },
    {
        "region_id": 11,
        "slug": "davao-region",
        "psgc_code": "1100000000",
        "name": "Davao Region",
        "roman_numeral": "XI",
        "short_name": "Davao",
        "seat": "Davao City",
        "map_fill": "#C2DBD0",
        "sort_order": 2,
        "blurb": (
            "Built around the Davao Gulf and crowned by Mount Apo. Mindanao's "
            "first UNESCO World Heritage Site sits in Davao Oriental, the "
            "Philippine Eagle's last strongholds are here, and the Mandaya, "
            "Kalagan, Bagobo-Tagabawa and Ata Manobo hold the uplands."
        ),
        "label": (125.85, 6.95),
        "outline": [
            (125.70, 8.00), (126.00, 7.85), (126.30, 7.60), (126.55, 7.28),
            (126.62, 7.18), (126.45, 6.70), (126.20, 6.28), (126.05, 6.62),
            (125.88, 7.00), (125.75, 7.30), (125.70, 7.42), (125.61, 7.08),
            (125.45, 6.90), (125.35, 6.70), (125.55, 6.40), (125.62, 5.95),
            (125.40, 5.80), (125.25, 6.30), (125.20, 6.80), (125.30, 7.10),
            (125.40, 7.50), (125.55, 7.85),
        ],
        "islands": [
            (125.42, 5.44, 0.13, 0.09, 0),     # Sarangani Islands, Davao Occ.
            (125.70, 7.00, 0.09, 0.07, 0),     # Samal
        ],
    },
    {
        "region_id": 12,
        "slug": "soccsksargen",
        "psgc_code": "1200000000",
        "name": "SOCCSKSARGEN",
        "roman_numeral": "XII",
        "short_name": "SOCCSKSARGEN",
        "seat": "Koronadal City",
        "map_fill": "#CCE0D6",
        "sort_order": 4,
        "blurb": (
            "South Cotabato, Cotabato, Sultan Kudarat, Sarangani and General "
            "Santos. Tuna capital of the Philippines, the T'boli dream-weaving "
            "highlands of Lake Sebu, the Allah Valley rice plain, and the "
            "unvisited west coast facing the Moro Gulf."
        ),
        "label": (124.60, 6.55),
        "outline": [
            (124.95, 7.45), (125.20, 7.20), (125.25, 6.95), (125.20, 6.60),
            (125.35, 6.25), (125.30, 5.75), (125.05, 5.90), (124.45, 6.00),
            (124.10, 6.25), (123.95, 6.60), (124.05, 6.90), (124.35, 7.10),
            (124.45, 7.30), (124.70, 7.40),
        ],
        "islands": [],
    },
    {
        "region_id": 13,
        "slug": "caraga",
        "psgc_code": "1600000000",
        "name": "Caraga",
        "roman_numeral": "XIII",
        "short_name": "Caraga",
        "seat": "Butuan City",
        "map_fill": "#BFD8CC",
        "sort_order": 1,
        "blurb": (
            "The Pacific coast. Surf at Siargao, the stingless jellyfish lagoons "
            "of Bucas Grande, the widest waterfall in the country at Bislig, and "
            "the Agusan Marsh -- a wetland the size of a province where families "
            "live on floating houses."
        ),
        "label": (125.80, 9.10),
        "outline": [
            (125.33, 8.95), (125.30, 9.25), (125.45, 9.55), (125.49, 9.82),
            (125.90, 9.78), (126.18, 9.30), (126.22, 9.05), (126.35, 8.60),
            (126.33, 8.20), (126.28, 7.92), (126.00, 7.88), (125.72, 8.05),
            (125.55, 8.45), (125.40, 8.70),
        ],
        "islands": [
            (126.03, 9.84, 0.16, 0.19, 10),    # Siargao
            (125.96, 9.62, 0.09, 0.08, 0),     # Bucas Grande
            (125.62, 10.14, 0.12, 0.26, 0),    # Dinagat Islands
        ],
    },
    {
        "region_id": 14,
        "slug": "barmm",
        "psgc_code": "1900000000",
        "name": "Bangsamoro Autonomous Region in Muslim Mindanao",
        "roman_numeral": None,
        "short_name": "BARMM",
        "seat": "Cotabato City",
        "map_fill": "#D8E6DF",
        "sort_order": 5,
        "blurb": (
            "Lanao del Sur around Lake Lanao, the Maguindanaos on the Cotabato "
            "flood plain, Basilan and Tawi-Tawi out in the Sulu Sea. The oldest "
            "continuously Islamic society in the Philippines, with the torogan "
            "houses, okir carving, inaul silk and Yakan weaving to prove it."
        ),
        "label": (124.20, 7.45),
        "outline": [
            (124.00, 8.06), (124.45, 8.04), (124.65, 7.60), (124.80, 6.95),
            (124.60, 6.70), (124.35, 6.90), (124.15, 7.10), (123.95, 7.35),
            (123.90, 7.60), (124.00, 7.80),
        ],
        "islands": [
            (122.05, 6.58, 0.22, 0.17, 0),     # Basilan
            (119.80, 5.03, 0.24, 0.11, 15),    # Tawi-Tawi / Bongao
            (119.48, 4.66, 0.15, 0.10, 20),    # Sibutu / Sitangkai
        ],
    },
]

# Lake Lanao, drawn as a hole-less blob over BARMM so the map reads correctly.
LAKES = [
    {"name": "Lake Lanao", "lon": 124.27, "lat": 7.85, "rx": 0.13, "ry": 0.16},
    {"name": "Lake Sebu", "lon": 124.70, "lat": 6.22, "rx": 0.04, "ry": 0.03},
    {"name": "Agusan Marsh", "lon": 125.83, "lat": 8.30, "rx": 0.13, "ry": 0.18},
    {"name": "Lake Mainit", "lon": 125.52, "lat": 9.38, "rx": 0.06, "ry": 0.08},
]


def region_svg(region: dict) -> str:
    """Region outline plus its islands as a single `d` attribute."""
    parts = [path(region["outline"])]
    for (lon, lat, rx, ry, rot) in region.get("islands", []):
        parts.append(blob(lon, lat, rx, ry, rot))
    return multipath(*parts)


# -------------------------------------------------------------- provinces ----
# (slug, psgc, name, region_id, capital, unit_type, access_score, gateway, blurb)

P = "Province"
HUC = "Highly Urbanised City"
ICC = "Independent City"

PROVINCES = [
    # --- Region IX ---------------------------------------------------------
    ("zamboanga-del-norte", "0972000000", "Zamboanga del Norte", 9, "Dipolog City", P, 4,
     "Dipolog Airport (DPL); Dapitan is 20 minutes away by jeep",
     "Rizal's exile town, the Subanen heartland, and a north coast of "
     "unpublicised white-sand coves facing the Sulu Sea."),
    ("zamboanga-del-sur", "0973000000", "Zamboanga del Sur", 9, "Pagadian City", P, 4,
     "Pagadian Airport (PAG); buses from Zamboanga and Ozamiz",
     "Illana Bay, the steepest city streets in the country, and Subanen "
     "upland communities on the slopes of Mount Timolan."),
    ("zamboanga-sibugay", "0983000000", "Zamboanga Sibugay", 9, "Ipil", P, 3,
     "Road from Zamboanga City or Pagadian; nearest airports ZAM and PAG",
     "The youngest province on the peninsula: mangrove bays, Sibuguey "
     "shellfish flats and almost no tourism infrastructure."),
    ("sulu", "1573000000", "Sulu", 9, "Jolo", P, 2,
     "Jolo Airport (JOL) from Zamboanga; fast craft from Zamboanga port",
     "Seat of the Sultanate of Sulu. Tausug maritime culture, Bud Dajo, "
     "and some of the clearest reef water in the Philippines."),
    ("zamboanga-city", "0983700000", "Zamboanga City", 9, "Zamboanga City", HUC, 5,
     "Zamboanga International Airport (ZAM)",
     "Asia's Latin City. Chavacano, Fort Pilar, the stilt villages of Rio "
     "Hondo and the pink-sand island that only Zamboanga has."),
    ("isabela-city", "0997200000", "Isabela City", 9, "Isabela City", ICC, 3,
     "Fast craft from Zamboanga port, 45 minutes",
     "Basilan's old capital, administered under Region IX: Yakan weaving, "
     "rubber country and the Strait crossing."),

    # --- Region X ----------------------------------------------------------
    ("bukidnon", "1013000000", "Bukidnon", 10, "Malaybalay City", P, 3,
     "Laguindingan Airport (CGY) then 2-3 hours by van",
     "The highlands: pine ridges, white-water on the Cagayan de Oro river, "
     "the Kaamulan gathering of seven indigenous peoples, and Mount Kitanglad."),
    ("camiguin", "1018000000", "Camiguin", 10, "Mambajao", P, 3,
     "Camiguin Airport (CGM) or the Balingoan-Benoni ferry, 1 hour",
     "Seven volcanoes on an island you can ring in a morning. Hot springs, "
     "cold springs, a sunken cemetery and the sweetest lanzones in the country."),
    ("lanao-del-norte", "1035000000", "Lanao del Norte", 10, "Tubod", P, 4,
     "Iligan City by bus from Cagayan de Oro; Laguindingan Airport (CGY)",
     "Iligan calls itself the City of Majestic Waterfalls and has the "
     "receipts: more than twenty, led by Maria Cristina and Tinago."),
    ("misamis-occidental", "1042000000", "Misamis Occidental", 10, "Oroquieta City", P, 3,
     "Ozamiz Airport (OZC); ferries across Panguil Bay",
     "A quiet strip between two bays: Spanish-era Fort Santiago at Ozamiz, "
     "mangrove boardwalks and the Mount Malindang range behind."),
    ("misamis-oriental", "1043000000", "Misamis Oriental", 10, "Cagayan de Oro City", P, 5,
     "Laguindingan International Airport (CGY)",
     "The arrival coast. White-water rafting, the Initao caves, Gingoog's "
     "waterfalls and the ferry piers for Camiguin."),
    ("cagayan-de-oro", "1043200000", "Cagayan de Oro City", 10, "Cagayan de Oro City", HUC, 5,
     "Laguindingan International Airport (CGY), 46 km west",
     "City of Golden Friendship. Rafting capital of the south, Higaonon "
     "heritage, and the best eating street in Northern Mindanao."),
    ("iligan-city", "1035300000", "Iligan City", 10, "Iligan City", HUC, 4,
     "Laguindingan Airport (CGY) then 2 hours; buses from Cagayan de Oro",
     "Waterfall city. Maria Cristina powers half of Mindanao and still looks "
     "like a postcard; Tinago hides in a ravine one barangay over."),

    # --- Region XI ---------------------------------------------------------
    ("davao-de-oro", "1182000000", "Davao de Oro", 11, "Nabunturan", P, 3,
     "Davao International Airport (DVO) then 2-3 hours by bus",
     "Formerly Compostela Valley. Mount Candalaga's waterfalls, the Mandaya "
     "and Mansaka uplands, and the gold country around Diwalwal."),
    ("davao-del-norte", "1123000000", "Davao del Norte", 11, "Tagum City", P, 4,
     "Davao International Airport (DVO), 1 hour to Tagum",
     "Banana plains, the Island Garden City of Samal across the strait, and "
     "the Hijo river mouth."),
    ("davao-del-sur", "1124000000", "Davao del Sur", 11, "Digos City", P, 4,
     "Davao International Airport (DVO), 1 hour to Digos",
     "The Mount Apo massif, the Bagobo-Tagabawa communities on its flanks, "
     "and a coastline of black volcanic sand."),
    ("davao-occidental", "1186000000", "Davao Occidental", 11, "Malita", P, 2,
     "Davao International Airport (DVO) then 4-5 hours; boat to Sarangani",
     "The Philippines' newest province and its least visited coast, ending "
     "at the Sarangani Islands within sight of Indonesia."),
    ("davao-oriental", "1125000000", "Davao Oriental", 11, "Mati City", P, 3,
     "Davao International Airport (DVO) then 3-4 hours by bus",
     "Mount Hamiguitan's century-old bonsai forest, the Pacific beaches of "
     "Mati, Aliwagwag's 84 tiers, and the easternmost point of the country."),
    ("davao-city", "1123900000", "Davao City", 11, "Davao City", HUC, 5,
     "Francisco Bangoy International Airport (DVO)",
     "The gateway to the whole southern half of Mindanao: Kadayawan in "
     "August, the Philippine Eagle Center, and durian all year."),

    # --- Region XII --------------------------------------------------------
    ("cotabato", "1247000000", "Cotabato", 12, "Kidapawan City", P, 3,
     "Awang Airport (CBO) or Davao (DVO); buses to Kidapawan",
     "North Cotabato: the eastern approach to Mount Apo, Asik-Asik Falls "
     "pouring straight out of a cliff face, and the Manobo uplands."),
    ("south-cotabato", "1263000000", "South Cotabato", 12, "Koronadal City", P, 4,
     "General Santos International Airport (GES), 1 hour to Koronadal",
     "Lake Sebu and the T'boli, the Allah Valley rice plain, and Mount "
     "Matutum standing over all of it."),
    ("sultan-kudarat", "1265000000", "Sultan Kudarat", 12, "Isulan", P, 2,
     "General Santos (GES) or Awang (CBO) then 2-3 hours",
     "Named for the Sultan who held off three colonial empires. Baras bird "
     "sanctuary, the Kalamansig coast and almost no visitors."),
    ("sarangani", "1280000000", "Sarangani", 12, "Alabel", P, 4,
     "General Santos International Airport (GES), 30 minutes to Alabel",
     "Two arms around Sarangani Bay: Glan's white sand on one side, the "
     "Blaan and Tboli coast of Maitum and Kiamba on the other."),
    ("general-santos", "1263100000", "General Santos City", 12, "General Santos City", HUC, 5,
     "General Santos International Airport (GES)",
     "Tuna capital of the Philippines. The 5 a.m. fish port auction is the "
     "real attraction and it is free."),

    # --- Region XIII -------------------------------------------------------
    ("agusan-del-norte", "1602000000", "Agusan del Norte", 13, "Cabadbaran City", P, 4,
     "Bancasi Airport, Butuan (BXU)",
     "The Agusan river mouth, Mindanao's oldest archaeology, and the "
     "Balangay boats that proved pre-colonial Butuan was a trading port."),
    ("agusan-del-sur", "1603000000", "Agusan del Sur", 13, "Prosperidad", P, 3,
     "Butuan Airport (BXU) then 1-3 hours by bus",
     "The Agusan Marsh: 19,000 hectares of floating villages, and the "
     "Manobo communities who have lived on the water for generations."),
    ("dinagat-islands", "1685000000", "Dinagat Islands", 13, "San Jose", P, 2,
     "Surigao City (SUG) then a 1-hour boat from Surigao port",
     "An island province of ultramafic ridges, a bonsai forest on bare rock "
     "and lagoons nobody photographs."),
    ("surigao-del-norte", "1667000000", "Surigao del Norte", 13, "Surigao City", P, 4,
     "Sayak Airport, Siargao (IAO) or Surigao City Airport (SUG)",
     "Siargao's Cloud 9, the Bucas Grande lagoons, and the island-hopping "
     "water between them."),
    ("surigao-del-sur", "1668000000", "Surigao del Sur", 13, "Tandag City", P, 3,
     "Tandag Airport (TDG); buses from Butuan or Davao",
     "Enchanted River, Tinuy-an Falls, the Cantilan heritage coast and a "
     "Pacific shoreline of sinkholes and sea cliffs."),
    ("butuan-city", "1602400000", "Butuan City", 13, "Butuan City", HUC, 5,
     "Bancasi Airport (BXU)",
     "Caraga's gateway and the site of the Balangay excavations: proof of a "
     "320 AD maritime polity on the Agusan river."),

    # --- BARMM -------------------------------------------------------------
    ("basilan", "1907000000", "Basilan", 14, "Lamitan City", P, 2,
     "Fast craft from Zamboanga port to Isabela or Lamitan, 1-2 hours",
     "Yakan weaving country. Rubber, latex and the most intricate "
     "geometric textiles in the Philippines."),
    ("lanao-del-sur", "1936000000", "Lanao del Sur", 14, "Marawi City", P, 2,
     "Laguindingan Airport (CGY) then 3 hours via Iligan",
     "Lake Lanao and the Maranao: torogan houses, okir carving, the brass "
     "and the kulintang gong ensembles."),
    ("maguindanao-del-norte", "1938000000", "Maguindanao del Norte", 14, "Datu Odin Sinsuat", P, 4,
     "Awang Airport, Datu Odin Sinsuat (CBO)",
     "The Illana Bay coast and the lower Rio Grande de Mindanao, home of "
     "the inaul silk looms."),
    ("maguindanao-del-sur", "1987000000", "Maguindanao del Sur", 14, "Buluan", P, 2,
     "General Santos (GES) or Awang (CBO) then 2-3 hours",
     "Liguasan Marsh, the Buluan lake country and the inaul weaving towns "
     "of the upper valley."),
    ("tawi-tawi", "1970000000", "Tawi-Tawi", 14, "Bongao", P, 2,
     "Sanga-Sanga Airport, Bongao (TWT) from Zamboanga",
     "The southernmost province: Bud Bongao, the Sama Dilaut sea nomads, "
     "Turtle Islands, and water that is genuinely the clearest in the country."),
    ("cotabato-city", "1980400000", "Cotabato City", 14, "Cotabato City", ICC, 4,
     "Awang Airport (CBO), 20 minutes",
     "Seat of the Bangsamoro government. The largest mosque in the "
     "Philippines on one side of the river, the oldest church in Cotabato "
     "on the other."),
]
