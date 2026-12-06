"""Zamboanga Peninsula (IX): Zamboanga del Norte, Zamboanga del Sur,
Zamboanga Sibugay, Sulu, Zamboanga City, Isabela City.

Chavacano on the street, Subanen in the hills, Sama and Tausug on the water.
Sulu returned to this region in 2024 after the Supreme Court excluded it from
the Bangsamoro Autonomous Region.

Several entries here carry a standing advisory to clear the trip with the LGU
and the police first. That is not decoration: access in parts of Sulu, Basilan
and the western Zamboanga coast genuinely closes at short notice.
"""

from model import D, muncity, pack, say
from packs import ADVISORY_COORDINATE

R = "zamboanga-peninsula"

zc           = muncity("zamboanga-city-lgu", "Zamboanga City", "zamboanga-city", "City")

dapitan      = muncity("dapitan", "Dapitan City", "zamboanga-del-norte", "City")
dipolog      = muncity("dipolog", "Dipolog City", "zamboanga-del-norte", "City")
siayan       = muncity("siayan", "Siayan", "zamboanga-del-norte")
siocon       = muncity("siocon", "Siocon", "zamboanga-del-norte")

pagadian     = muncity("pagadian", "Pagadian City", "zamboanga-del-sur", "City")
tigbao       = muncity("tigbao", "Tigbao", "zamboanga-del-sur")
lakewood     = muncity("lakewood", "Lakewood", "zamboanga-del-sur")
dumalinao    = muncity("dumalinao", "Dumalinao", "zamboanga-del-sur")
lapuyan      = muncity("lapuyan", "Lapuyan", "zamboanga-del-sur")

ipil         = muncity("ipil", "Ipil", "zamboanga-sibugay")
talusan      = muncity("talusan", "Talusan", "zamboanga-sibugay")
payao        = muncity("payao", "Payao", "zamboanga-sibugay")

jolo         = muncity("jolo", "Jolo", "sulu")
maimbung     = muncity("maimbung", "Maimbung", "sulu")
indanan      = muncity("indanan", "Indanan", "sulu")

isabela      = muncity("isabela-city-lgu", "Isabela City", "isabela-city", "City")

DRY = "1,2,3,4,5,6,11,12"
YEAR = "1,2,3,4,5,6,7,8,9,10,11,12"

# ====================================================== ZAMBOANGA CITY ======

D("santa-cruz-pink-beach", "Great Santa Cruz Island (Pink Sand Beach)",
  muncity=zc, province="zamboanga-city", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.8869, lon=122.0756,
  summary="A protected coral-sand island tinted blush pink by crushed red organ-pipe coral, paired with Sama-Banguingui mangrove lagoon tours.",
  fee_label="PHP 100 Eco-Fee + Boat", fee_min=100,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-rose-900 to-amber-800",
  traffic=420, ret=58, peak=DRY,
  story=(
      "Unlike ordinary white beaches, Great Santa Cruz Island's shoreline gets its distinctive pastel-pink hue from billions of crushed red organ-pipe coral particles, Tubipora musica, washed ashore over millennia and mixed into the white carbonate sand.",
      "The island is home to a historic Sama-Banguingui burial ground where intricately carved wooden grave markers -- sunduk -- face Mecca, alongside a tidal lagoon navigated by local Sama paddlers in vinta outriggers. Day visits are capped and run through the city tourism office.",
      "10:00 AM to 2:00 PM, when overhead sunlight brings out the richest pink tone along the shoreline."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM)",
      "PHP 100 terminal and environmental fee; PHP 1,000 accredited boat roundtrip for up to 10 pax; PHP 200 mangrove lagoon vinta or kayak tour.",
      "Cash only on the island. No overnight stays are permitted; day trips run roughly 7:00 AM to 2:00 PM."
  ),
  legs=[
      ("Tricycle or taxi, airport to the Paseo del Mar tourism desk", "15 - 20 mins", "PHP 80 - 120", 80, 120),
      ("Accredited yellow outrigger boat to Santa Cruz Island", "20 mins", "PHP 1,000 (roundtrip, up to 10 pax)", 1000, 1000),
  ],
  rules=pack("island", "reef", extra=[
      "Collecting pink sand, shells or coral is strictly prohibited and bags are inspected on return.",
      "Overnight camping is banned to protect sea turtle nesting grounds.",
      "Respect the fenced Sama-Banguingui ancestral burial area and do not touch or pose with the sunduk markers.",
      "Visitor slots are limited per day. Book through the city tourism office rather than turning up at the wharf.",
  ]),
  phrases=say("chavacano"),
  guides=[
      ("Santa Cruz Island Sama Lagoon Paddlers", "Mangrove and lagoon vinta eco-guides", "Paseo del Mar Dispatch Desk, Zamboanga City", 1),
      ("Zamboanga City Tourism Office", "Island slot booking, accredited boats and fees", "Zamboanga City Hall", 1),
  ])

D("fort-pilar-shrine", "Fort Pilar Shrine and Museum",
  muncity=zc, province="zamboanga-city", region=R,
  tier="Famous Icon", category="Heritage & History",
  lat=6.9031, lon=122.0825,
  summary="A 1635 Spanish stone fort on the Zamboanga seafront whose east wall is an open-air Marian shrine, with the National Museum's regional branch inside.",
  fee_label="Free", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-stone-800 to-amber-900",
  traffic=520, ret=66, peak=YEAR, festival=(10, "Fiesta Pilar / Hermosa Festival"),
  story=(
      "The Real Fuerza de Nuestra Senora del Pilar de Zaragoza was begun by the Spanish in 1635 as the anchor of their presence in the southern islands, rebuilt after being abandoned and retaken more than once. Its walls carry the record of three centuries of contest between Spain and the Sulu and Maguindanao sultanates.",
      "The shrine on the fort's eastern wall grew from a devotion to the Virgin of the Pillar and is in constant use -- open air, candles burning at all hours, Masses against the stone. Inside the walls the National Museum keeps a regional branch on the marine and ethnographic collections of the peninsula. The Fiesta Pilar on 12 October is the city's biggest day.",
      "Late afternoon, when the light is on the east wall and the shrine fills. Any day of the year for the devotion."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), 15 minutes to the fort",
      "Free admission to the shrine and the museum branch; candles and offerings sold outside the wall; parking PHP 30.",
      "Card, GCash and ATMs through the city; cash for candles and the Paseo stalls."
  ),
  legs=[
      ("Tricycle or taxi, airport or city centre to Fort Pilar", "10 - 20 mins", "PHP 50 - 150", 50, 150),
  ],
  rules=pack("church", "museum", "heritage-town", extra=[
      "The shrine wall is a place of continuous prayer. Pass behind the kneeling rows, not through them.",
      "Do not climb the fort walls or the bastions.",
  ]),
  phrases=say("chavacano-pm"),
  guides=[
      ("National Museum Zamboanga Branch", "Fort and regional collection interpretation", "Fort Pilar, Zamboanga City", 1),
      ("Zamboanga City Tourism Office", "Heritage walks and Fiesta Pilar programme", "Zamboanga City Hall", 1),
  ])

D("paseo-del-mar-zamboanga", "Paseo del Mar and Plaza Pershing",
  muncity=zc, province="zamboanga-city", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=6.9050, lon=122.0742,
  summary="The city's seafront promenade next to Fort Pilar, with satti for breakfast, knickerbocker for the heat, and curacha crab in the evening.",
  fee_label="Free (food pay-as-you-go)", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-cyan-900 to-amber-800",
  traffic=330, ret=84, peak=YEAR,
  story=(
      "Paseo del Mar runs along the water beside Fort Pilar and is where Zamboanga eats in public. The dishes are the city's own: satti, skewered meat in a thick spiced sauce taken at breakfast; knickerbocker, a bowl of fruit, gelatin and shaved ice with milk; curacha, the deep-sea spanner crab cooked in Alavar sauce.",
      "Plaza Pershing a few blocks inland is the colonial-era civic square, named for the American governor, and the streets between the two hold the Chavacano heart of the city. Chavacano is a Spanish-based creole with roughly 400 years of continuous use here and a real literature.",
      "Satti before 9:00 AM; the Paseo from 5:00 PM. October for the Hermosa Festival around Fiesta Pilar."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), 15 minutes to the seafront",
      "No entrance. Satti roughly PHP 60 - 120; knickerbocker PHP 80 - 150; curacha by weight, roughly PHP 600 - 1,200 per kilo at the seafood restaurants.",
      "Card and GCash at the restaurants; cash at the Paseo stalls; ATMs all around Plaza Pershing."
  ),
  legs=[
      ("Tricycle or taxi, airport to Paseo del Mar or Plaza Pershing", "15 mins", "PHP 50 - 150", 50, 150),
  ],
  rules=pack("market", extra=[
      "Curacha is a deep-water crab with a short season. Ask what is actually fresh rather than ordering off the board.",
  ]),
  phrases=say("chavacano"),
  guides=[
      ("Zamboanga City Tourism Office", "Guided food and Chavacano heritage walks", "Zamboanga City Hall", 1),
      ("Paseo del Mar Vendors Association", "Stall directory and posted pricing", "Paseo del Mar, Zamboanga City", 0),
  ])

D("rio-hondo-stilt-village", "Rio Hondo Stilt Village",
  muncity=zc, province="zamboanga-city", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=6.9089, lon=122.0917,
  summary="A Sama and Tausug village built on stilts over the water beside the Zamboanga seafront, with a mosque at its centre and plank walkways for streets.",
  fee_label="Free (boat PHP 300)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-cyan-900 to-stone-800",
  traffic=110, ret=46, peak=DRY,
  story=(
      "Rio Hondo sits over the water at the mouth of a tidal channel a short walk from Fort Pilar -- a dense village of houses on timber piles linked by plank walkways, with the Taluksangay-style mosque at its heart. The residents are mostly Sama and Tausug, part of the maritime world that runs from here down through Basilan, Sulu and Tawi-Tawi.",
      "The village has been through a great deal, including the 2013 Zamboanga siege which displaced tens of thousands in these coastal barangays, and the rebuilding is visible. A visit is a visit to somebody's street, and it is best done with a local guide rather than alone.",
      "Mid-morning at high tide, when the channel is full. Arrange a guide through the city tourism office."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), 20 minutes to the Rio Hondo channel",
      "No entrance fee. Boat circuit of the channel PHP 300 - 500; local guide PHP 300 - 500 through the city tourism office.",
      "Cash only in the village; card and GCash in the city centre."
  ),
  legs=[
      ("Tricycle, Zamboanga City centre to Rio Hondo", "10 - 15 mins", "PHP 40 - 80", 40, 80),
      ("Boat circuit of the channel with a local boatman", "30 - 45 mins", "PHP 300 - 500", 300, 500),
  ],
  rules=pack("heritage-town", "mosque", extra=[
      "The walkways pass directly under people's windows. Keep your voice down and do not photograph into a house.",
      "Go with a local guide. This is a residential community, not a viewpoint, and the guide is also the introduction.",
      ADVISORY_COORDINATE,
  ]),
  phrases=say("sinama"),
  guides=[
      ("Zamboanga City Tourism Office", "Accredited local guides for the coastal barangays", "Zamboanga City Hall", 1),
  ])

D("taluksangay-mosque", "Taluksangay Mosque",
  muncity=zc, province="zamboanga-city", region=R,
  tier="Hidden Gem", category="Faith & Pilgrimage",
  lat=6.9719, lon=122.1975,
  summary="A red-domed mosque founded in 1885 on a mangrove shore east of the city, the first centre of Islamic propagation in western Mindanao.",
  fee_label="Free (donation)", fee_min=0,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-amber-900 to-emerald-950",
  traffic=90, ret=40, peak=YEAR,
  story=(
      "Taluksangay was established as a mosque and madrasah in 1885 by Hadji Abdullah Maas Nuno, and it became the principal centre for Islamic teaching and propagation in western Mindanao -- the reason the barangay was for a time the most important Muslim settlement on the peninsula.",
      "The present mosque with its red domes and minarets stands on a mangrove shoreline among Sama and Tausug stilt houses, about 19 kilometres east of the city centre. It is a working mosque and madrasah, not a monument.",
      "Outside the five daily prayers; mid-morning or mid-afternoon. Fridays are for the congregation, not for visitors."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), 40 minutes east to Taluksangay",
      "Free admission with a donation box. Headscarves are usually available to borrow at the entrance.",
      "Cash for the donation and the stalls; GCash and ATMs in the city centre."
  ),
  legs=[
      ("Jeepney or tricycle, Zamboanga City to Brgy. Taluksangay", "35 - 45 mins", "PHP 50 - 150", 50, 150),
  ],
  rules=pack("mosque", extra=[
      "Avoid visiting at Friday congregational prayer.",
      ADVISORY_COORDINATE,
  ]),
  phrases=say("tausug"),
  guides=[
      ("Taluksangay Mosque Caretakers", "Mosque orientation, history and prayer times", "Brgy. Taluksangay, Zamboanga City", 0),
      ("Zamboanga City Tourism Office", "Guided visits and current advisories", "Zamboanga City Hall", 1),
  ])

D("yakan-weaving-village", "Yakan Weaving Village, Upper Calarian",
  muncity=zc, province="zamboanga-city", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=6.9256, lon=122.0239,
  summary="A community of Yakan weavers displaced from Basilan, working the most intricate geometric textiles in the Philippines on backstrap looms you can sit beside.",
  fee_label="Free (textiles direct)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-amber-900 to-rose-900",
  traffic=140, ret=54, peak=YEAR,
  story=(
      "The weaving village in Upper Calarian was settled by Yakan families who left Basilan during the conflict of the 1970s, and it has been the main point of sale for Yakan textiles ever since. The weaving is extraordinary: tightly interlocked geometric patterns in silk and cotton, worked on a backstrap loom with the pattern held in memory.",
      "The named techniques -- bunga sama, sinaluan, pinantupan, seputangan -- are distinguished by structure rather than motif, and the seputangan headsquare is the most technically demanding textile made in the Philippines. The weavers sell directly from their houses.",
      "Any weekday morning, when the looms are actually in use. Weekends are quieter but you may not see weaving."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), 20 minutes to Upper Calarian",
      "No entrance fee. Textiles priced by the weavers -- a seputangan is months of work and priced accordingly; small woven pieces from PHP 300.",
      "Cash. Some weavers accept GCash; bring enough either way."
  ),
  legs=[
      ("Jeepney or tricycle, Zamboanga City to Upper Calarian", "20 - 25 mins", "PHP 30 - 100", 30, 100),
  ],
  rules=pack("weaving", extra=[
      "Never step over a loom or across stretched warp threads.",
      "Buy from the weaver rather than a reseller, and do not bargain down a posted price. These are hand-counted patterns.",
  ]),
  phrases=say("yakan"),
  guides=[
      ("Yakan Weaving Village Weavers Association", "Loom demonstrations and direct textile sales", "Upper Calarian, Zamboanga City", 1),
  ])

D("pasonanca-park", "Pasonanca Park and the Tree House",
  muncity=zc, province="zamboanga-city", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.9411, lon=122.0631,
  summary="The city's hillside park in its watershed reserve, with a swimming pool, a butterfly garden and a tree house the city will let you stay in.",
  fee_label="PHP 20 Entrance", fee_min=20,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-emerald-900 to-lime-800",
  traffic=170, ret=58, peak=YEAR,
  story=(
      "Pasonanca sits in the hills above Zamboanga inside the city's watershed reserve, and it has been the public park since the American period -- the pools are fed from the mountain stream that supplies the city. The tree house, built in the 1960s and rebuilt since, can be booked for a night through the city.",
      "The reserve above the park is the reason Zamboanga has water, and the park includes a butterfly garden and a forest trail. It is where the city goes on a Sunday.",
      "Weekday mornings for the pools and the trail; book the tree house weeks ahead."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), 25 minutes to Pasonanca",
      "PHP 20 park entrance; pool PHP 50 - 100; butterfly garden PHP 50; tree house booking through the city tourism office.",
      "Cash at the gate; card and GCash in the city centre."
  ),
  legs=[
      ("Jeepney or tricycle, Zamboanga City to Pasonanca", "20 - 25 mins", "PHP 30 - 100", 30, 100),
  ],
  rules=pack("springs", "sanctuary", extra=[
      "The pools are fed from the city's water supply stream. No soap and no bottles.",
  ]),
  phrases=say("chavacano"),
  guides=[
      ("Pasonanca Park Staff", "Park entry, trail access and tree house booking", "Pasonanca, Zamboanga City", 1),
  ])

D("merloquet-falls", "Merloquet Falls",
  muncity=zc, province="zamboanga-city", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.1500, lon=122.3167,
  summary="A two-tier waterfall that spreads across a wide mossy shelf in Zamboanga City's far north-east, two hours from the city and worth every one of them.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="No signal at the falls", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-emerald-950 to-teal-700",
  traffic=150, ret=50, peak="6,7,8,9,10,11,12",
  story=(
      "Merloquet drops in two stages: a narrow upper fall into a pool, then a wide sheet spreading across a fern-covered shelf into the main basin. It is in Barangay Sibulao, about 80 kilometres from the city centre -- still Zamboanga City, because the city's land area is enormous.",
      "The site is run by the barangay with the city, and the last stretch is a rough road and a stair. The surrounding uplands are Subanen country.",
      "July to December for the full spread across the shelf. The road is poor and the trip is long -- start early."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), then the national highway north-east to Sibulao",
      "PHP 30 barangay entrance; PHP 150 - 250 cottage; habal-habal from the highway junction PHP 200 - 350.",
      "Cash only. Nothing to withdraw past Vitali."
  ),
  legs=[
      ("Bus or van, Zamboanga City to Sibulao junction", "2 - 2.5 hrs", "PHP 120 - 180", 120, 180),
      ("Habal-habal to the Merloquet falls gate, then a stair", "25 mins + 10 mins", "PHP 200 - 350", 200, 350),
  ],
  rules=pack("waterfall", extra=[
      "The mossy shelf is extremely slippery. Do not walk out onto it.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Brgy. Sibulao Falls Caretakers", "Gate, stair and basin safety watch", "Zamboanga City Tourism Office", 1),
  ])

D("zamboanga-barter-market", "Zamboanga Barter Trade Market",
  muncity=zc, province="zamboanga-city", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=6.9103, lon=122.0797,
  summary="The market where goods from Sabah, Indonesia and the Sulu archipelago come ashore, and the cheapest place in the country to buy a malong.",
  fee_label="Free", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-amber-900 to-stone-800",
  traffic=180, ret=70, peak=YEAR,
  story=(
      "Zamboanga's barter trade has run for centuries as a licensed cross-border exchange with Sabah and the Indonesian islands, and the market near the city port is where it lands -- batik, malong, brassware, dried fish, coffee, household goods brought in on small craft from the south.",
      "The legal status of barter trade has been tightened and loosened repeatedly over the decades, and what is on the tables depends on the current rules. It remains the clearest reminder that Zamboanga faces south as much as north.",
      "Mornings. Prices move with the boats, so the stock changes week to week."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), 15 minutes to the port area",
      "No entrance. Goods at barter market prices; malong from roughly PHP 250, brass and batik variable.",
      "Cash in small notes. Card is not used here."
  ),
  legs=[
      ("Tricycle or jeepney, Zamboanga City centre to the barter market", "10 mins", "PHP 30 - 80", 30, 80),
  ],
  rules=pack("market", extra=[
      "Haggling is expected here, unlike at a cooperative. Start low and stay good-humoured.",
      "Do not buy wildlife products, turtle shell or anything you cannot legally carry home.",
  ]),
  phrases=say("chavacano"),
  guides=[
      ("Zamboanga City Tourism Office", "Market orientation and current barter rules", "Zamboanga City Hall", 1),
  ])

# ================================================= ZAMBOANGA DEL NORTE ======

D("rizal-shrine-dapitan", "Rizal Shrine, Dapitan",
  muncity=dapitan, province="zamboanga-del-norte", region=R,
  tier="Famous Icon", category="Heritage & History",
  lat=8.6539, lon=123.4247,
  summary="The estate where Jose Rizal lived his four years of exile, built a school, a water system and a relief map, and where almost all of it still stands.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-emerald-900 to-amber-900",
  traffic=480, ret=42, peak=YEAR,
  story=(
      "Rizal was deported to Dapitan in July 1892 and stayed until July 1896. With lottery winnings he bought the Talisay estate, and there he ran a clinic, taught boys without charge, built a water supply system for the town that functioned for decades, drained a marsh, farmed, and corresponded with European scientists while under military supervision.",
      "The shrine covers the reconstructed casa residencia, casita redonda, the school and the clinic on the original ground, with the dam and aqueduct works nearby. It is the most complete surviving setting of Rizal's adult life and far less crowded than Fort Santiago.",
      "Weekday mornings. 30 December, Rizal Day, and 19 June, his birthday, are the busy days."
  ),
  logistics=(
      "Dipolog Airport (DPL), 25 minutes to Dapitan",
      "PHP 30 entrance, PHP 20 students; guided interpretation on request at the desk; the Dapitan city plaza and relief map are a short ride away.",
      "Card and GCash in Dapitan and Dipolog; cash at the gate."
  ),
  legs=[
      ("Flight to Dipolog Airport (DPL)", "Varies", "Varies by carrier", 0, 0),
      ("Jeepney or tricycle, Dipolog to Dapitan and the Talisay shrine", "25 - 35 mins", "PHP 40 - 120", 40, 120),
  ],
  rules=pack("museum", "heritage-town", extra=[
      "The houses are reconstructions on original foundations with original artefacts inside. Do not sit on or handle the furniture.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Rizal Shrine Dapitan Staff (National Historical Commission)", "Site interpretation and exile-period history", "Brgy. Talisay, Dapitan City, Zamboanga del Norte", 1),
      ("Dapitan City Tourism Office", "City heritage circuit and relief map", "Dapitan City Hall", 1),
  ])

D("dapitan-plaza-relief-map", "Dapitan City Plaza and Rizal's Relief Map of Mindanao",
  muncity=dapitan, province="zamboanga-del-norte", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=8.6572, lon=123.4211,
  summary="The plaza where Rizal laid out a grass-and-stone relief map of Mindanao in 1892 to teach geography, still there in front of the church.",
  fee_label="Free", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 hour", gradient="from-lime-900 to-stone-800",
  traffic=180, ret=46, peak=YEAR,
  story=(
      "In 1892 Rizal, with the parish priest Father Francisco Sanchez and his pupils, built a relief map of Mindanao in the Dapitan plaza out of earth, grass and stone -- partly to teach geography, partly because he had nothing else to do with a mind like his under house arrest. It is still maintained in front of St James the Greater Church.",
      "The church and plaza are the old Jesuit core of Dapitan, one of the oldest Spanish settlements in the region, founded by Boholano migrants under Datu Pagbuaya after leaving Panglao. The whole plaza can be walked in twenty minutes and is free.",
      "Any time. Late afternoon for the light on the church front."
  ),
  logistics=(
      "Dipolog Airport (DPL), 25 minutes to Dapitan plaza",
      "Free. The city tourism office runs guided plaza walks on request at no fixed charge.",
      "Card, GCash and ATMs in Dapitan; nothing to pay at the plaza."
  ),
  legs=[
      ("Jeepney or tricycle, Dipolog to Dapitan City plaza", "25 - 35 mins", "PHP 40 - 120", 40, 120),
  ],
  rules=pack("heritage-town", "church", extra=[
      "The relief map is a maintained earthwork. Do not walk on it.",
  ]),
  phrases=say("cebuano-pm"),
  guides=[
      ("Dapitan City Tourism Office", "Plaza, church and relief map interpretation", "Dapitan City Hall, Zamboanga del Norte", 1),
  ])

D("sungkilaw-falls", "Sungkilaw Falls, Dapitan",
  muncity=dapitan, province="zamboanga-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.6000, lon=123.4500,
  summary="A tall, cold waterfall in Dapitan's interior with a short jungle approach, almost always empty despite being twenty minutes from the Rizal Shrine.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="Weak signal at the falls", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-950 to-teal-800",
  traffic=90, ret=46, peak="6,7,8,9,10,11,12",
  story=(
      "Sungkilaw drops into a deep plunge pool in the forested hills behind Dapitan, reached on a habal-habal ride and a walk down through secondary growth. The water comes off the same upland that Rizal tapped for the town's water system.",
      "The site is barangay-run with a simple stair and a couple of cottages. It is a fifteen-minute ride from one of the most visited heritage sites in Mindanao and sees a fraction of the traffic.",
      "July to December for volume. The approach gets muddy -- closed shoes."
  ),
  logistics=(
      "Dipolog Airport (DPL), then Dapitan and the interior road",
      "PHP 30 barangay entrance; PHP 150 - 250 habal-habal roundtrip; PHP 150 cottage.",
      "Cash only; ATMs in Dapitan and Dipolog."
  ),
  legs=[
      ("Jeepney, Dipolog to Dapitan", "25 - 35 mins", "PHP 40 - 60", 40, 60),
      ("Habal-habal to the Sungkilaw trailhead and walk", "20 mins + 15 mins", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("waterfall"),
  phrases=say("cebuano"),
  guides=[
      ("Brgy. Diwa-an Falls Caretakers, Dapitan", "Trail maintenance and basin safety", "Dapitan City Tourism Office", 1),
  ])

D("aliguay-island", "Aliguay Island",
  muncity=dapitan, province="zamboanga-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.8125, lon=123.3208,
  summary="A low white-sand island off Dapitan with a reef wall, a fishing village and a declared marine sanctuary, an hour out on a pumpboat.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="Weak signal on the island", signal_good=False,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-emerald-700",
  traffic=110, ret=54, peak=DRY,
  story=(
      "Aliguay is a flat coral island about 10 kilometres off Dapitan with white sand all the way round and a reef that drops into a wall on the seaward side. Around 400 households live there, mostly fishing and seaweed.",
      "The island's reef is a municipal marine sanctuary patrolled by the barangay, and the diving on the wall is the best in Zamboanga del Norte. Boats go from Dapitan's Pulauan port on a posted tariff.",
      "March to June for flat water and visibility. The crossing is open sea and gets rough at the end of the year."
  ),
  logistics=(
      "Dipolog Airport (DPL), then Dapitan and Pulauan port",
      "PHP 50 environmental fee; PHP 1,500 - 2,500 chartered boat for up to 10; PHP 300 - 600 cottage; snorkel rental PHP 150.",
      "Cash only on the island. ATMs in Dapitan and Dipolog."
  ),
  legs=[
      ("Jeepney or tricycle, Dipolog or Dapitan to Pulauan port", "20 - 35 mins", "PHP 40 - 100", 40, 100),
      ("Pumpboat, Pulauan port to Aliguay Island", "45 - 60 mins", "PHP 1,500 - 2,500 (up to 10 pax)", 1500, 2500),
  ],
  rules=pack("island", "reef", "sanctuary"),
  phrases=say("cebuano"),
  guides=[
      ("Aliguay Island Boatmen and Bantay Dagat", "Island transfers, sanctuary snorkelling and reef patrol", "Pulauan Port, Dapitan City", 1),
  ])

D("selinog-island", "Selinog Island",
  muncity=dapitan, province="zamboanga-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.7667, lon=123.3833,
  summary="Aliguay's smaller neighbour, a sandbar island with a lagoon, a handful of houses and nothing else at all.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="No signal on the island", signal_good=False,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-amber-700",
  traffic=60, ret=48, peak=DRY,
  story=(
      "Selinog lies between Aliguay and the Dapitan coast, smaller and lower, with a sand spit and a shallow lagoon on one side. A small fishing community lives on it and there is no resort development.",
      "It is usually combined with Aliguay on the same boat charter, and the reef between the two islands is the better snorkelling of the pair. Both sit inside Dapitan's municipal waters and its sanctuary network.",
      "March to June on a morning low tide for the spit."
  ),
  logistics=(
      "Dipolog Airport (DPL), then Dapitan and Pulauan port",
      "PHP 50 environmental fee; usually added to an Aliguay charter for PHP 300 - 600 extra; no facilities on the island.",
      "Cash only. Carry water, food and shade."
  ),
  legs=[
      ("Jeepney or tricycle to Pulauan port, Dapitan", "20 - 35 mins", "PHP 40 - 100", 40, 100),
      ("Pumpboat, Pulauan to Selinog Island", "35 - 50 mins", "PHP 1,500 - 2,500 shared with Aliguay", 1500, 2500),
  ],
  rules=pack("island", "reef"),
  phrases=say("cebuano"),
  guides=[
      ("Pulauan Port Boat Operators, Dapitan", "Island charters at the posted municipal tariff", "Pulauan Port, Dapitan City", 1),
  ])

D("dipolog-cogon-ecopark", "Dipolog Boulevard and the Cogon Eco-Tourism Park",
  muncity=dipolog, province="zamboanga-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.5861, lon=123.3511,
  summary="Dipolog's seafront boulevard and the mangrove eco-park behind it, with a boardwalk, a bird hide and the city's sunset.",
  fee_label="PHP 20 Entrance", fee_min=20,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-cyan-900 to-emerald-800",
  traffic=90, ret=56, peak=YEAR,
  story=(
      "Dipolog is the provincial capital and the gateway for most of Zamboanga del Norte, and its boulevard on Sulu Sea is where the city walks in the evening. Behind it the Cogon eco-park protects a mangrove stand with a boardwalk and a bird hide.",
      "The city is also known for its sardine and bottled-fish industry, and the market near the boulevard is where to buy it. Dipolog is twenty minutes from Dapitan, so the two are normally done together.",
      "Late afternoon for the boardwalk and the boulevard sunset; early morning for birds in the mangrove."
  ),
  logistics=(
      "Dipolog Airport (DPL), 10 minutes to the boulevard",
      "PHP 20 eco-park entrance; boardwalk included; bottled sardines and dried fish at the city market.",
      "Card, GCash and ATMs in Dipolog; cash at the park."
  ),
  legs=[
      ("Tricycle, Dipolog Airport or city centre to the boulevard and Cogon park", "10 - 15 mins", "PHP 30 - 70", 30, 70),
  ],
  rules=pack("marsh", "market"),
  phrases=say("cebuano-pm"),
  guides=[
      ("Dipolog City Tourism Office", "Eco-park access, boardwalk and city orientation", "Dipolog City Hall, Zamboanga del Norte", 1),
  ])

D("mount-dapiak-range", "Mount Dapiak-Manalikahan Range, Siayan",
  muncity=siayan, province="zamboanga-del-norte", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=8.1700, lon=123.0800,
  summary="The highest range on the Zamboanga peninsula, mossy and almost unclimbed, in Subanen ancestral domain above Siayan.",
  fee_label="PHP 150 Permit + guide", fee_min=150,
  signal_label="No signal on the range", signal_good=False,
  difficulty="Expedition", duration="3 days", gradient="from-green-950 to-emerald-900",
  traffic=25, ret=20, peak="2,3,4,5",
  story=(
      "Mount Dapiak and Mount Manalikahan form the highest ground on the Zamboanga peninsula at roughly 2,100 metres, carrying montane and mossy forest and a long list of endemics. The range is the watershed for much of Zamboanga del Norte.",
      "Siayan, the jump-off municipality, was for years one of the poorest in the Philippines and is heavily Subanen; the range is ancestral domain and guides come from those communities. There is effectively no climbing infrastructure.",
      "February to May. Everything -- permit, guides, porters, timing -- has to be arranged in advance through the LGU and the Subanen council."
  ),
  logistics=(
      "Dipolog Airport (DPL), then the interior road to Siayan",
      "PHP 150 permit; guide PHP 1,500 - 2,500 per group; porters PHP 700 - 900 per day; Subanen council courtesy as advised.",
      "Cash only, small bills. Withdraw in Dipolog."
  ),
  legs=[
      ("Jeepney or van, Dipolog to Siayan", "2 - 2.5 hrs", "PHP 120 - 200", 120, 200),
      ("Habal-habal to the upland jump-off barangay", "1 - 1.5 hrs", "PHP 350 - 600", 350, 600),
      ("Guided trek to the summit and back", "3 days", "Guide PHP 1,500 - 2,500 per group", 1500, 2500),
  ],
  rules=pack("mountain", "ancestral", "sanctuary"),
  phrases=say("cebuano-trail"),
  guides=[
      ("Siayan Municipal Tourism and Subanen Guides", "Permits, council clearance and trek guiding", "Siayan Municipal Hall, Zamboanga del Norte", 1),
  ])

D("siocon-coast", "Siocon Coast and the Subanen West",
  muncity=siocon, province="zamboanga-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.7069, lon=122.1392,
  summary="The west coast of the peninsula facing the Sulu Sea, with grey-sand bays, river mouths and Subanen communities in the hills behind.",
  fee_label="PHP 50 Community Fee", fee_min=50,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Moderate", duration="Full day", gradient="from-cyan-900 to-emerald-900",
  traffic=35, ret=36, peak=DRY,
  story=(
      "Siocon sits on the Sulu Sea side of Zamboanga del Norte, a coastal town with river mouths, mangrove and bays, reached on a long coast road from Zamboanga City. The hills behind are Subanen ancestral domain and the lowland is mixed Subanen, Kalibugan and settler.",
      "There is no tourism industry here. What there is: an empty coast, a working port, and communities who will host visitors if the arrangement goes through the municipality. Mining in the uplands is the long-running local dispute.",
      "Dry season. Confirm road conditions and current advisories with the LGU before travelling."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), then the west coast road north to Siocon",
      "PHP 50 community fee; boat hire PHP 800 - 1,500; homestay PHP 400 - 700 per person.",
      "Cash only. Withdraw in Zamboanga City; cash-out in Siocon is unreliable."
  ),
  legs=[
      ("Bus or van, Zamboanga City to Siocon", "4 - 5 hrs", "PHP 300 - 420", 300, 420),
      ("Habal-habal or boat along the coast", "30 - 60 mins", "PHP 300 - 1,500", 300, 1500),
  ],
  rules=pack("reef", "ancestral", extra=[ADVISORY_COORDINATE]),
  phrases=say("cebuano"),
  guides=[
      ("Siocon Municipal Tourism Desk", "Coast access, homestays and current advisories", "Siocon Municipal Hall, Zamboanga del Norte", 1),
  ])

# =================================================== ZAMBOANGA DEL SUR ======

D("pagadian-rotonda", "Pagadian City Rotonda and the Tilted Tricycles",
  muncity=pagadian, province="zamboanga-del-sur", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=7.8258, lon=123.4367,
  summary="The steepest city streets in the Philippines, worked by tricycles with their sidecars built at a tilt so they do not roll over.",
  fee_label="Free (tricycle PHP 15)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-stone-800 to-emerald-900",
  traffic=80, ret=60, peak=YEAR,
  story=(
      "Pagadian is built on hills so steep that its tricycles are made differently from anywhere else in the country: the sidecar is mounted at a pronounced tilt, raising the passenger wheel so the unit does not tip on a cross-slope. It is the city's unofficial emblem and a genuine piece of vernacular engineering.",
      "The Rotonda is the central roundabout and the point from which the steep roads radiate. Pagadian is the regional centre of Zamboanga Peninsula and the seat of the region, with Illana Bay below it.",
      "Any time. Take a tricycle up one of the steep roads -- it is the whole point and costs almost nothing."
  ),
  logistics=(
      "Pagadian Airport (PAG), 15 minutes to the Rotonda",
      "No entrance. Tricycle rides from PHP 15 within the city; special hire PHP 150 - 300 for a city circuit.",
      "Card, GCash and ATMs around the Rotonda."
  ),
  legs=[
      ("Tricycle from Pagadian Airport or the bus terminal to the Rotonda", "10 - 20 mins", "PHP 15 - 100", 15, 100),
  ],
  rules=pack("heritage-town", extra=[
      "Sit where the driver tells you on a steep road; the tilt only works with the weight in the right place.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Pagadian City Tourism Office", "City orientation, tricycle circuits and Illana Bay trips", "Pagadian City Hall, Zamboanga del Sur", 1),
  ])

D("lison-valley-falls", "Lison Valley Falls, Pagadian",
  muncity=pagadian, province="zamboanga-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.7667, lon=123.3833,
  summary="A tiered waterfall in a cool upland valley above Pagadian, with a view across Illana Bay from the road in.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="Weak signal in the valley", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-950 to-teal-700",
  traffic=80, ret=48, peak="6,7,8,9,10,11,12",
  story=(
      "Lison Valley sits in the hills above Pagadian at around 700 metres, cool enough for vegetables and coffee, and the falls there drop in several tiers through forest. The road up gives the best view of Illana Bay in the province.",
      "The valley barangays are Subanen and settler smallholders. The falls are a local picnic place with a simple gate and cottages rather than a developed attraction.",
      "July to December for flow; the valley road is poor after sustained rain."
  ),
  logistics=(
      "Pagadian Airport (PAG), then the upland road to Lison Valley",
      "PHP 30 barangay entrance; PHP 200 - 350 habal-habal roundtrip; PHP 150 cottage.",
      "Cash only; ATMs and GCash in Pagadian City."
  ),
  legs=[
      ("Habal-habal or van, Pagadian City to Lison Valley", "45 - 60 mins uphill", "PHP 200 - 350", 200, 350),
      ("Short walk from the road to the falls", "15 mins", "Free", 0, 0),
  ],
  rules=pack("waterfall", "farm"),
  phrases=say("cebuano-trail"),
  guides=[
      ("Lison Valley Barangay Caretakers", "Falls access, road conditions and cottages", "Pagadian City Tourism Office", 1),
  ])

D("mount-timolan", "Mount Timolan Protected Landscape",
  muncity=tigbao, province="zamboanga-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.8678, lon=123.2719,
  summary="A small protected forest block in Tigbao holding the last good stand in central Zamboanga del Sur, with a short summit trail and a Subanen community below.",
  fee_label="PHP 100 Permit", fee_min=100,
  signal_label="Weak signal on the trail", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-green-950 to-emerald-800",
  traffic=40, ret=30, peak="2,3,4,5",
  story=(
      "Mount Timolan was declared a protected landscape to save a remnant forest block above Tigbao -- a few thousand hectares of lowland to montane growth in a province that has lost most of its cover. It is the watershed for several municipalities.",
      "Subanen communities hold ancestral claims on the slopes, and the DENR co-manages with them and the LGU. The summit trail is short and the forest is the reason to walk it, not the view.",
      "February to May. Register with the DENR office in Tigbao or Pagadian before going up."
  ),
  logistics=(
      "Pagadian Airport (PAG), then the interior road to Tigbao",
      "PHP 100 DENR permit; guide PHP 400 - 800 per group; no facilities on the trail.",
      "Cash only; ATMs in Pagadian City."
  ),
  legs=[
      ("Van or jeep, Pagadian City to Tigbao", "1 - 1.5 hrs", "PHP 80 - 140", 80, 140),
      ("Habal-habal to the trailhead, then trek", "25 mins + 2 hrs", "PHP 150 - 300", 150, 300),
  ],
  rules=pack("mountain", "ancestral", "sanctuary"),
  phrases=say("cebuano-trail"),
  guides=[
      ("DENR Mount Timolan Protected Area Office", "Permits, Subanen guide referral and trail briefing", "Tigbao, Zamboanga del Sur", 1),
  ])

D("lake-maragang-lakewood", "Lake Maragang, Lakewood",
  muncity=lakewood, province="zamboanga-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.8500, lon=123.1833,
  summary="A quiet upland lake in the municipality named after it, ringed by forest, with rafts, a boardwalk and a Subanen community on the shore.",
  fee_label="PHP 30 + raft PHP 150", fee_min=30,
  signal_label="Weak signal at the lake", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-emerald-950 to-slate-800",
  traffic=55, ret=44, peak=DRY,
  story=(
      "Lake Maragang gives Lakewood its name -- a cool upland lake at around 500 metres in the interior of Zamboanga del Sur, with forest to the water's edge and no motors on it. Bamboo rafts and a boardwalk are the extent of the development.",
      "Lakewood is predominantly Subanen, and the lake is part of their traditional territory; the municipality runs the site with the barangay. It is the quietest lake in the region and the hardest to get to.",
      "Dry season mornings. The interior road is rough in the wet months."
  ),
  logistics=(
      "Pagadian Airport (PAG), then the interior road to Lakewood",
      "PHP 30 entrance; PHP 150 bamboo raft; PHP 200 cottage.",
      "Cash only; ATMs in Pagadian City."
  ),
  legs=[
      ("Van or jeep, Pagadian City to Lakewood", "1.5 - 2 hrs", "PHP 100 - 180", 100, 180),
      ("Habal-habal to the lakeshore", "20 mins", "PHP 80 - 150", 80, 150),
  ],
  rules=pack("lake", "ancestral"),
  phrases=say("cebuano"),
  guides=[
      ("Lakewood Municipal Tourism Desk", "Lake access, rafts and Subanen community visits", "Lakewood Municipal Hall, Zamboanga del Sur", 1),
  ])

D("punta-flecha-dumalinao", "Punta Flecha Dolphin Watching, Dumalinao",
  muncity=dumalinao, province="zamboanga-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.7489, lon=123.3692,
  summary="A headland on Illana Bay where spinner dolphins pass most mornings, watched from small boats run by the barangay rather than an operator.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-cyan-900 to-emerald-800",
  traffic=70, ret=58, peak=DRY,
  story=(
      "Punta Flecha is a point on the Dumalinao coast of Illana Bay where spinner and bottlenose dolphins pass close inshore, often in large pods, usually between dawn and nine. The barangay set up a viewing deck and a boat roster.",
      "This is not a dolphin show: the boats keep distance and the barangay enforces it. Illana Bay is also a fishing ground under pressure, and the dolphin watching is partly an argument for protecting it.",
      "Dawn to 9:00 AM, dry season, when the bay is flat and the pods come in."
  ),
  logistics=(
      "Pagadian Airport (PAG), 40 minutes to Dumalinao",
      "PHP 50 environmental fee; PHP 600 - 1,200 boat for up to 6; no guarantee of sightings and the barangay says so.",
      "Cash only; ATMs and GCash in Pagadian City."
  ),
  legs=[
      ("Jeepney or van, Pagadian City to Dumalinao", "35 - 45 mins", "PHP 40 - 80", 40, 80),
      ("Tricycle to Punta Flecha, then a barangay boat", "15 mins + 45 mins", "PHP 600 - 1,200", 600, 1200),
  ],
  rules=pack("reef", "sanctuary", extra=[
      "Boats keep to the distance the barangay sets and do not chase or circle a pod. If a boatman offers to get closer, decline.",
      "No swimming with the dolphins. It is prohibited here.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Punta Flecha Barangay Boat Roster", "Dolphin-watching boats under the barangay distance rules", "Brgy. Sibucao, Dumalinao, Zamboanga del Sur", 1),
  ])

D("lapuyan-subanen", "Lapuyan Subanen Communities",
  muncity=lapuyan, province="zamboanga-del-sur", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=7.6033, lon=123.2578,
  summary="One of the strongest surviving Subanen communities in the peninsula, where the buklog thanksgiving ritual is still held and visitors are received through the council.",
  fee_label="PHP 150 Community Fee", fee_min=150,
  signal_label="Weak signal in the uplands", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-amber-900 to-emerald-950",
  traffic=45, ret=32, peak=DRY,
  story=(
      "Lapuyan is predominantly Subanen, the river people of the Zamboanga peninsula, and it is one of the places where the buklog -- the great thanksgiving ritual, with its elevated dancing platform -- is still performed. UNESCO inscribed the buklog on its list of intangible heritage in urgent need of safeguarding in 2019.",
      "The ritual is not staged for visitors and happens on the community's own occasions. What can be arranged is a visit with the council: the gong ensembles, the weaving, the agriculture, and an account of what safeguarding actually requires.",
      "Dry season, arranged well in advance through the municipality and the council. Never assume a buklog will be happening."
  ),
  logistics=(
      "Pagadian Airport (PAG), then the coast and interior road to Lapuyan",
      "PHP 150 community fee; cultural programme PHP 2,000 - 4,000 per group by arrangement; crafts sold directly.",
      "Cash only, small bills. Withdraw in Pagadian City."
  ),
  legs=[
      ("Jeepney or van, Pagadian City to Lapuyan", "1.5 - 2 hrs", "PHP 100 - 180", 100, 180),
      ("Habal-habal to the upland barangay", "30 - 45 mins", "PHP 150 - 300", 150, 300),
  ],
  rules=pack("ancestral", "weaving", extra=[
      "The buklog is a ritual, not a performance. Do not ask for one to be held, and if you are present at a real one, follow the council's instructions exactly.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Lapuyan Subanen Council and Municipal Tourism", "Community visits, gong ensembles and craft sales", "Lapuyan Municipal Hall, Zamboanga del Sur", 1),
  ])

# ==================================================== ZAMBOANGA SIBUGAY =====

D("buluan-island-ipil", "Buluan Island and Sibuguey Bay",
  muncity=ipil, province="zamboanga-sibugay", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.7000, lon=122.6000,
  summary="A small island in Sibuguey Bay off Ipil with a sandbar, mangrove channels and a giant clam sanctuary, in the province nobody has heard of.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="Weak signal on the island", signal_good=False,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-emerald-700",
  traffic=50, ret=46, peak=DRY,
  story=(
      "Sibuguey Bay is a wide shallow embayment on the south coast of the peninsula, rimmed with mangrove and dotted with low islands. Buluan, off Ipil, has a sandbar, a reef flat and a community-run giant clam sanctuary.",
      "Zamboanga Sibugay was separated from Zamboanga del Sur in 2001 and has almost no tourism infrastructure; the bay's economy is fishing, mangrove crab and seaweed. Boats go from the Ipil coastal barangays.",
      "March to June on a low morning tide for the sandbar and the clam pens."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM) or Pagadian (PAG), then bus to Ipil",
      "PHP 50 environmental fee; PHP 800 - 1,500 boat for up to 8; no facilities on the island.",
      "Cash only. ATMs and GCash in Ipil poblacion."
  ),
  legs=[
      ("Bus or van, Zamboanga City or Pagadian to Ipil", "3 - 4 hrs", "PHP 220 - 330", 220, 330),
      ("Tricycle to the coastal barangay, then a boat to Buluan Island", "20 mins + 30 mins", "PHP 800 - 1,500", 800, 1500),
  ],
  rules=pack("island", "reef", "sanctuary", "marsh"),
  phrases=say("cebuano"),
  guides=[
      ("Ipil Coastal Boat Operators and Bantay Dagat", "Island transfers, clam sanctuary and mangrove channels", "Ipil Municipal Tourism Desk, Zamboanga Sibugay", 1),
  ])

D("olutanga-island", "Olutanga Island",
  muncity=talusan, province="zamboanga-sibugay", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.4344, lon=122.7850,
  summary="A large flat island across Sibuguey Bay with three municipalities on it, long empty beaches and a ferry that takes an hour.",
  fee_label="PHP 30 + ferry", fee_min=30,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-cyan-900 to-amber-800",
  traffic=45, ret=42, peak=DRY,
  story=(
      "Olutanga sits across Sibuguey Bay from the mainland and holds three municipalities -- Olutanga, Mabuhay and Talusan -- with coconut, fishing and some of the emptiest beaches in western Mindanao. The ferry runs from Ipil or Siay.",
      "There is essentially no visitor economy: a handful of lodging houses in the poblacions and beaches with nobody on them. The island's seaweed and fishing grounds are its living.",
      "March to June. Confirm the ferry schedule the day before; it is weather-dependent."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM) or Pagadian (PAG), then Ipil and the Olutanga ferry",
      "PHP 30 barangay fee where collected; ferry PHP 100 - 200 each way; lodging PHP 400 - 900.",
      "Cash only on the island. Withdraw in Ipil."
  ),
  legs=[
      ("Bus or van, Zamboanga City or Pagadian to Ipil", "3 - 4 hrs", "PHP 220 - 330", 220, 330),
      ("Passenger ferry, Ipil or Siay to Olutanga Island", "1 - 1.5 hrs", "PHP 100 - 200", 100, 200),
      ("Habal-habal or jeep across the island to Talusan", "40 - 60 mins", "PHP 100 - 200", 100, 200),
  ],
  rules=pack("island", "reef", extra=[
      "Ferry crossings are cancelled in bad weather and there are few sailings. Do not plan a same-day return in the wet season.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Talusan Municipal Tourism Desk", "Ferry schedules, beaches and lodging referrals", "Talusan Municipal Hall, Zamboanga Sibugay", 1),
  ])

D("payao-mangrove-crab", "Payao Mangrove Crab Farms",
  muncity=payao, province="zamboanga-sibugay", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=7.6214, lon=122.8603,
  summary="The mangrove crab capital of the Philippines, where Sibuguey Bay's fattening pens supply half the country's mud crab and you eat it at the pen.",
  fee_label="Free (crab by weight)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-emerald-900 to-amber-800",
  traffic=70, ret=76, peak=YEAR,
  story=(
      "Zamboanga Sibugay is the country's main source of mangrove crab -- alimango -- and Payao on Sibuguey Bay is the centre of it: fattening pens built into the mangrove, crab-let nurseries, and a trade that ships live crab to Manila and abroad.",
      "The industry rests on the mangrove, which is why the province has one of the more serious replanting programmes in Mindanao. Several growers cook at the pens for visitors, which is the cheapest and freshest mud crab you will ever eat.",
      "Any month, arranged a day ahead with a grower so a crab is ready. Mornings for the harvest."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM) or Pagadian (PAG), then Ipil and Payao",
      "No entrance. Crab by weight, roughly PHP 500 - 900 per kilo at the pen depending on size and grade; cooking charged nominally.",
      "Cash. GCash accepted by some growers; ATMs in Ipil."
  ),
  legs=[
      ("Bus or van, Zamboanga City or Pagadian to Ipil, then Payao", "3.5 - 4.5 hrs", "PHP 250 - 370", 250, 370),
      ("Tricycle or habal-habal to the mangrove crab pens", "20 mins", "PHP 60 - 120", 60, 120),
  ],
  rules=pack("market", "marsh", "farm", extra=[
      "Do not buy undersized or berried female crab. The size and spawning rules are what keep the fishery going.",
      "The pen walkways are narrow and tidal. Follow the grower.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Payao Mangrove Crab Growers Association", "Pen visits, harvest and cooking at the farm", "Payao Municipal Hall, Zamboanga Sibugay", 1),
  ])

# ================================================================ SULU ======

D("bud-dajo", "Bud Dajo",
  muncity=indanan, province="sulu", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=6.0489, lon=121.0319,
  summary="The volcanic crater on Jolo where hundreds of Tausug, most of them non-combatants, were killed by American forces in March 1906.",
  fee_label="Free (escort required)", fee_min=0,
  signal_label="Weak signal on the crater", signal_good=False,
  difficulty="Strenuous", duration="Full day", gradient="from-stone-900 to-emerald-950",
  traffic=20, ret=14, peak=DRY,
  story=(
      "In March 1906 around a thousand Tausug -- families who had withdrawn to the old crater of Bud Dajo rather than submit to the American cedula tax and disarmament -- were shelled and assaulted by US Army forces. Accounts of the dead range from several hundred to around a thousand, the great majority women and children. It was reported in the United States at the time as a battle and condemned by Mark Twain and others as a massacre.",
      "The crater is a few kilometres from Jolo town and is a place of memory for the Tausug, not a viewpoint. Understanding it is most of what is needed to understand Sulu's relationship with the Philippine state and with America.",
      "Dry season, and only with an escort arranged through the provincial government."
  ),
  logistics=(
      "Jolo Airport (JOL) from Zamboanga, or fast craft from Zamboanga port",
      "No entrance fee. An escort arranged through the provincial tourism office and the police is required; expect to pay a local guide PHP 800 - 1,500 for the day.",
      "Cash only, and bring all of it. Cash-out in Jolo is limited."
  ),
  legs=[
      ("Flight, Zamboanga to Jolo Airport (JOL)", "35 mins", "Varies by carrier", 0, 0),
      ("Escorted van or habal-habal, Jolo to the Bud Dajo approach", "40 - 60 mins", "PHP 800 - 1,500 per day", 800, 1500),
      ("Climb to the crater rim with the guide", "2 - 3 hrs", "Included in the guide fee", 0, 0),
  ],
  rules=pack("wartime", "mountain", extra=[
      "This is a mass grave. Behave as you would at one, and do not treat the crater as a photo backdrop.",
      ADVISORY_COORDINATE,
      "Travel to Sulu requires current advice. Clear the trip with the provincial government and the police, and do not travel independently.",
  ]),
  phrases=say("tausug"),
  guides=[
      ("Sulu Provincial Tourism Office", "Escort arrangement, historical interpretation and advisories", "Provincial Capitol, Patikul, Sulu", 1),
  ])

D("tulay-central-mosque-jolo", "Tulay Central Mosque, Jolo",
  muncity=jolo, province="sulu", region=R,
  tier="Hidden Gem", category="Faith & Pilgrimage",
  lat=6.0531, lon=121.0019,
  summary="The principal mosque of Jolo and the religious centre of the Tausug, in the town that was the seat of the Sultanate of Sulu.",
  fee_label="Free (donation)", fee_min=0,
  signal_label="4G Smart in Jolo", signal_good=True,
  difficulty="Easy", duration="1 hour", gradient="from-amber-900 to-emerald-950",
  traffic=30, ret=24, peak=YEAR,
  story=(
      "Masjid Tulay is the main mosque of Jolo, the town that was the capital of the Sultanate of Sulu -- a state that from the fifteenth century governed an archipelago reaching into present-day Sabah, and which never fully submitted to Spain. Islam reached Sulu before it reached anywhere else in the Philippines, with the Tuan Mashaika and Karim ul-Makhdum missions in the fourteenth century.",
      "Jolo today carries the weight of a long conflict, and the mosque has been damaged and rebuilt. It remains the religious centre of Tausug life and is best visited briefly, respectfully and with a local introduction.",
      "Outside the five daily prayers and not on Friday. Arrange the visit through the provincial tourism office."
  ),
  logistics=(
      "Jolo Airport (JOL) from Zamboanga, or fast craft from Zamboanga port",
      "Free with a donation box. Headscarves available to borrow. A local escort is strongly advised and arranged through the province.",
      "Cash only. ATMs in Jolo are few and sometimes offline."
  ),
  legs=[
      ("Flight, Zamboanga to Jolo Airport (JOL)", "35 mins", "Varies by carrier", 0, 0),
      ("Tricycle or escorted van, Jolo airport to the town centre", "15 mins", "PHP 50 - 300", 50, 300),
  ],
  rules=pack("mosque", extra=[
      ADVISORY_COORDINATE,
      "Travel to Sulu requires current advice. Clear the trip with the provincial government and the police, and do not travel independently.",
  ]),
  phrases=say("tausug"),
  guides=[
      ("Sulu Provincial Tourism Office", "Introductions, escorts and current advisories", "Provincial Capitol, Patikul, Sulu", 1),
  ])

D("maimbung-sultanate", "Maimbung and the Sultanate of Sulu Heritage",
  muncity=maimbung, province="sulu", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=5.9436, lon=121.0272,
  summary="The old royal town on Jolo's south coast where the Sultans of Sulu kept their palace, with the royal burial grounds and a boat-building shore.",
  fee_label="Free (escort required)", fee_min=0,
  signal_label="Weak signal", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-amber-900 to-cyan-900",
  traffic=15, ret=12, peak=DRY,
  story=(
      "Maimbung on the southern coast of Jolo island was the seat of the Sultanate of Sulu in its later period, where the darul jambangan -- the palace -- stood until a typhoon destroyed it in 1932. The royal burial grounds and the remains of the court town are there, along with a shore where lepa and vinta boats are still built by hand.",
      "The Sultanate's claim to North Borneo originates in grants recorded here, and the royal houses of Sulu still contest the succession. This is living political history, not a ruin.",
      "Dry season, with an escort and an introduction arranged through the provincial government."
  ),
  logistics=(
      "Jolo Airport (JOL) from Zamboanga, then the south coast road",
      "No entrance fee. Escort and local guide arranged through the province, PHP 800 - 1,500 for the day.",
      "Cash only, and bring all of it."
  ),
  legs=[
      ("Flight, Zamboanga to Jolo Airport (JOL)", "35 mins", "Varies by carrier", 0, 0),
      ("Escorted van, Jolo to Maimbung", "45 - 60 mins", "PHP 800 - 1,500 per day", 800, 1500),
  ],
  rules=pack("heritage-town", "mosque", extra=[
      "The royal burial grounds are a cemetery and a contested royal site. Ask before entering or photographing anything.",
      ADVISORY_COORDINATE,
      "Travel to Sulu requires current advice. Clear the trip with the provincial government and the police, and do not travel independently.",
  ]),
  phrases=say("tausug"),
  guides=[
      ("Sulu Provincial Tourism Office", "Royal site introductions, escorts and advisories", "Provincial Capitol, Patikul, Sulu", 1),
  ])

D("jolo-pis-siyabit", "Jolo Market and Tausug Pis Siyabit Weaving",
  muncity=jolo, province="sulu", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=6.0550, lon=121.0047,
  summary="The Jolo market and the Tausug weavers of pis siyabit, the tightly tapestry-woven headcloth that is the hardest textile in the Sulu archipelago to make.",
  fee_label="Free (textiles direct)", fee_min=0,
  signal_label="4G Smart in Jolo", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-rose-900 to-amber-900",
  traffic=25, ret=22, peak=YEAR,
  story=(
      "Pis siyabit is the Tausug square headcloth, woven in interlocking tapestry technique so dense that a single piece takes a weaver weeks. The patterns are geometric and named, and the cloth is worn by men as a headpiece and used as a sash and a ceremonial gift.",
      "The Jolo market is also where the archipelago's trade concentrates -- fish, Sabah goods, brass, and the kinds of mats and baskets the Sama and Tausug make. Both are best seen with a local introduction.",
      "Mornings. Arrange the visit through the provincial tourism office."
  ),
  logistics=(
      "Jolo Airport (JOL) from Zamboanga, or fast craft from Zamboanga port",
      "No entrance. Pis siyabit priced by the weaver, typically several thousand pesos for a full piece; smaller woven goods much less.",
      "Cash only, and bring enough. ATMs in Jolo are limited."
  ),
  legs=[
      ("Flight, Zamboanga to Jolo Airport (JOL)", "35 mins", "Varies by carrier", 0, 0),
      ("Tricycle or escorted van to the Jolo market and weavers", "15 - 25 mins", "PHP 50 - 300", 50, 300),
  ],
  rules=pack("weaving", "market", extra=[
      "A pis siyabit is weeks of work. Do not bargain it down.",
      ADVISORY_COORDINATE,
      "Travel to Sulu requires current advice. Clear the trip with the provincial government and the police, and do not travel independently.",
  ]),
  phrases=say("tausug"),
  guides=[
      ("Sulu Provincial Tourism Office", "Weaver introductions, market escort and advisories", "Provincial Capitol, Patikul, Sulu", 1),
  ])

D("bud-tumantangis", "Bud Tumantangis",
  muncity=indanan, province="sulu", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=6.0864, lon=120.9647,
  summary="The highest mountain on Jolo island, named the weeping mountain for the cloud that sits on it, climbed rarely and only with an escort.",
  fee_label="Free (escort required)", fee_min=0,
  signal_label="No signal on the mountain", signal_good=False,
  difficulty="Strenuous", duration="Full day", gradient="from-green-950 to-stone-900",
  traffic=12, ret=12, peak=DRY,
  story=(
      "Bud Tumantangis rises about 820 metres on the western side of Jolo island, the highest point in Sulu. The name means the weeping mountain in Tausug -- it is said that Tausug returning by sea would see its cloud cap first and weep at the sight of home.",
      "It is climbed by very few people. The forest on its upper slopes is the last substantial stand on Jolo, and the mountain is a landmark in Tausug song and memory more than a destination.",
      "Dry season, and only with an escort and clearance arranged through the provincial government."
  ),
  logistics=(
      "Jolo Airport (JOL) from Zamboanga",
      "No fee. Escort and local guides arranged through the province and the police, PHP 1,000 - 2,000 for the day.",
      "Cash only, and bring everything you need."
  ),
  legs=[
      ("Flight, Zamboanga to Jolo Airport (JOL)", "35 mins", "Varies by carrier", 0, 0),
      ("Escorted van to the approach barangay, then climb", "45 mins + 3 - 4 hrs", "PHP 1,000 - 2,000 per day", 1000, 2000),
  ],
  rules=pack("mountain", "ancestral", extra=[
      ADVISORY_COORDINATE,
      "Travel to Sulu requires current advice. Clear the climb with the provincial government and the police, and do not travel independently.",
  ]),
  phrases=say("tausug"),
  guides=[
      ("Sulu Provincial Tourism Office", "Climb clearance, escorts and local guides", "Provincial Capitol, Patikul, Sulu", 1),
  ])

# ======================================================== ISABELA CITY ======

D("isabela-city-baywalk", "Isabela City Baywalk and the Basilan Strait Crossing",
  muncity=isabela, province="isabela-city", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=6.7050, lon=121.9700,
  summary="Basilan's old capital, administered under Region IX, with a seafront, a Spanish-era fort site, and the fast-craft crossing from Zamboanga.",
  fee_label="Free", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-cyan-900 to-amber-900",
  traffic=50, ret=36, peak=DRY,
  story=(
      "Isabela City sits on the north coast of Basilan facing Zamboanga across the strait, and although it is on Basilan island it is administered under Region IX rather than BARMM, following the 2001 plebiscite in which the city voted to stay out. Fort Isabela II and the old Spanish settlement are its heritage core.",
      "The city is Yakan, Tausug, Sama, Chavacano and Chinese-Filipino, and the crossing from Zamboanga -- 45 minutes by fast craft -- is one of the more interesting short sea journeys in the country.",
      "Dry season, as a day trip from Zamboanga on the first fast craft, returning in the afternoon."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), then fast craft from Zamboanga port",
      "No entrance fees. Fast craft PHP 200 - 350 each way, 45 minutes; tricycles in the city PHP 15 - 50.",
      "Cash. GCash and ATMs in Isabela City proper."
  ),
  legs=[
      ("Fast craft, Zamboanga port to Isabela City, Basilan", "45 mins", "PHP 200 - 350", 200, 350),
      ("Tricycle around the city, baywalk and fort site", "10 - 20 mins", "PHP 15 - 50", 15, 50),
  ],
  rules=pack("heritage-town", "market", extra=[
      ADVISORY_COORDINATE,
      "Stay within Isabela City unless a local host is taking you further into Basilan, and return on an afternoon craft.",
  ]),
  phrases=say("yakan"),
  guides=[
      ("Isabela City Tourism Office", "City orientation, fort site and current advisories", "Isabela City Hall, Basilan", 1),
  ])

D("isabela-yakan-weaving", "Isabela City Yakan Weavers",
  muncity=isabela, province="isabela-city", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=6.7150, lon=121.9800,
  summary="Yakan weavers on Basilan itself, where the technique comes from, working the geometric patterns that the Zamboanga village sells.",
  fee_label="Free (textiles direct)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-amber-900 to-rose-900",
  traffic=35, ret=30, peak=YEAR,
  story=(
      "Yakan weaving is Basilan's own, and the families who remained through the conflict decades still weave here -- the same bunga sama, sinaluan and seputangan structures, on the same backstrap looms, in the place the tradition belongs to.",
      "Buying here rather than in Zamboanga puts the money closer to the source, and the weavers will show the difference between a hand-counted piece and a machine imitation, which is worth learning before you buy anywhere.",
      "Weekday mornings, arranged through the city tourism office so the weavers are expecting you."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), then fast craft to Isabela City",
      "No entrance. Textiles priced by the weavers; a seputangan is months of work and priced accordingly.",
      "Cash. Bring enough; cash-out in Isabela City is workable but limited."
  ),
  legs=[
      ("Fast craft, Zamboanga port to Isabela City", "45 mins", "PHP 200 - 350", 200, 350),
      ("Tricycle to the weaving barangay", "15 mins", "PHP 30 - 60", 30, 60),
  ],
  rules=pack("weaving", extra=[
      "Never step over a loom or across stretched warp threads.",
      ADVISORY_COORDINATE,
  ]),
  phrases=say("yakan"),
  guides=[
      ("Isabela City Tourism Office and Yakan Weavers", "Weaver introductions and direct sales", "Isabela City Hall, Basilan", 1),
  ])
