"""SOCCSKSARGEN (XII): South Cotabato, Cotabato, Sultan Kudarat,
Sarangani, General Santos City.

The T'boli highlands, the Allah Valley plain, Mount Apo's western approach,
the tuna port, and a west coast on the Moro Gulf that almost nobody visits.
"""

from model import D, muncity, pack, say

R = "soccsksargen"

lake_sebu    = muncity("lake-sebu", "Lake Sebu", "south-cotabato")
tboli_town   = muncity("tboli", "T'boli", "south-cotabato")
tupi         = muncity("tupi", "Tupi", "south-cotabato")
koronadal    = muncity("koronadal", "Koronadal City", "south-cotabato", "City")
surallah     = muncity("surallah", "Surallah", "south-cotabato")
polomolok    = muncity("polomolok", "Polomolok", "south-cotabato")

alamada      = muncity("alamada", "Alamada", "cotabato")
kidapawan    = muncity("kidapawan", "Kidapawan City", "cotabato", "City")
arakan       = muncity("arakan", "Arakan", "cotabato")
magpet       = muncity("magpet", "Magpet", "cotabato")

tacurong     = muncity("tacurong", "Tacurong City", "sultan-kudarat", "City")
lebak        = muncity("lebak", "Lebak", "sultan-kudarat")
kalamansig   = muncity("kalamansig", "Kalamansig", "sultan-kudarat")
lutayan      = muncity("lutayan", "Lutayan", "sultan-kudarat")
esperanza_sk = muncity("esperanza-sultan-kudarat", "Esperanza", "sultan-kudarat")

glan         = muncity("glan", "Glan", "sarangani")
maitum       = muncity("maitum", "Maitum", "sarangani")
kiamba       = muncity("kiamba", "Kiamba", "sarangani")
maasim       = muncity("maasim", "Maasim", "sarangani")
alabel       = muncity("alabel", "Alabel", "sarangani")
malungon     = muncity("malungon", "Malungon", "sarangani")

gensan       = muncity("general-santos-lgu", "General Santos City", "general-santos", "City")

DRY = "1,2,3,4,5,6,11,12"
YEAR = "1,2,3,4,5,6,7,8,9,10,11,12"

# ======================================================= SOUTH COTABATO =====

D("lake-sebu-tnalak", "Lake Sebu and the T'nalak Weaving Villages",
  muncity=lake_sebu, province="south-cotabato", region=R,
  tier="Famous Icon", category="Indigenous Culture",
  lat=6.2186, lon=124.7014,
  summary="Misty highland ancestral watershed of the T'boli people, home to the sacred abaca dream-weavers and the lotus-covered lake they live around.",
  fee_label="PHP 50 Eco-Cultural Fee", fee_min=50,
  signal_label="4G Smart / Globe in Poblacion", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-amber-900 to-emerald-900",
  traffic=700, ret=64, peak="11,12,1,2,3", festival=(11, "Helobung Festival"),
  story=(
      "Lake Sebu sits in the Tiruray Highlands at about 1,000 metres and is the ancestral heartland of the T'boli people. According to T'boli cosmology Fu Dalu, the spirit of the abaca plant, reveals the sacred geometric patterns of t'nalak to master weavers in their dreams -- which is why a weaver is called a dreamweaver and not a designer.",
      "The tradition was recognised nationally through the National Living Treasure award to Lang Dulay in 1998. T'nalak is woven from hand-stripped abaca fibre tied and dyed with tree bark and roots, and the finished cloth is never cut with metal scissors out of respect for Fu Dalu. Three lakes -- Sebu, Seloton and Lahit -- sit in the same basin with tilapia pens and lotus across them.",
      "Early morning, 6:00 to 8:30 AM, for mist rising off the lotus-covered lake, or during the Helobung Festival in November."
  ),
  logistics=(
      "General Santos International Airport (GES)",
      "PHP 50 municipal tourism fee; PHP 150 Seven Falls zipline and trail access; boat on the lake PHP 150 - 300; t'nalak priced by the metre by the weavers.",
      "GCash available in the Poblacion; bring cash when buying t'nalak directly from the weaving centres."
  ),
  legs=[
      ("Bus or van, General Santos to Marbel (Koronadal)", "1 hr", "PHP 120 - 150", 120, 150),
      ("Van from Marbel to Surallah, then jeep or van to Lake Sebu", "1.5 hrs", "PHP 100 - 130", 100, 130),
  ],
  rules=pack("ancestral", "weaving", "lake", extra=[
      "Never step over a loom or across stretched t'nalak threads. It is a serious disrespect in this tradition, not a superstition.",
      "Ask consent before taking portraits of T'boli elders and weavers.",
  ]),
  phrases=say("tboli"),
  guides=[
      ("School of Living Traditions Cultural Center", "T'boli music, dance and brass casting immersion", "Brgy. Lamdalag, Lake Sebu", 1),
      ("Lake Sebu Indigenous Women Weavers Association", "Authentic dream-woven t'nalak cooperative", "Poblacion, Lake Sebu, South Cotabato", 1),
  ])

D("seven-falls-lake-sebu", "The Seven Falls of Lake Sebu",
  muncity=lake_sebu, province="south-cotabato", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=6.2250, lon=124.6861,
  summary="Seven waterfalls stepping down one river out of Lake Sebu, crossed by a zipline strung 180 metres above the gorge.",
  fee_label="PHP 150 Zipline + PHP 50", fee_min=50,
  signal_label="Weak signal in the gorge", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-950 to-teal-700",
  traffic=560, ret=54, peak=DRY,
  story=(
      "The river draining Lake Sebu drops through seven named falls -- Hikong Alo, Hikong Bente, Hikong B'lebel, Hikong Lowig, Hikong Kefo-i, Hikong Ukol and Hikong Tonok -- in T'boli, meaning passage, immeasurable, zigzag, booth, wild flower, short and soil. The first two are reached on foot and a long stair; the rest need a guide and a scramble.",
      "The zipline across the gorge runs about 180 metres above the floor in two spans and is the highest in the country. The falls and the gorge are inside the T'boli ancestral domain and the operation is municipal with T'boli staff.",
      "Dry season for the stair and the lower trail; the zipline runs most days weather permitting. Mornings are clearest."
  ),
  logistics=(
      "General Santos International Airport (GES), via Koronadal and Surallah",
      "PHP 50 environmental fee; PHP 150 for the two-span zipline; PHP 300 - 500 guide for falls three to seven.",
      "Cash at the gate; GCash in Lake Sebu Poblacion."
  ),
  legs=[
      ("Bus and van, General Santos to Lake Sebu via Surallah", "2.5 hrs", "PHP 220 - 280", 220, 280),
      ("Habal-habal to the Seven Falls complex", "15 mins", "PHP 60 - 100", 60, 100),
      ("Stair descent to Hikong Alo and Hikong Bente", "20 mins down, 35 up", "Free", 0, 0),
  ],
  rules=pack("waterfall", "ancestral", extra=[
      "Falls three through seven are a guided scramble only. The gorge sides are loose and people have fallen.",
      "The zipline has a weight limit and the operators enforce it.",
  ]),
  phrases=say("tboli"),
  guides=[
      ("Seven Falls Zipline and Trail Guides", "Zipline operation and gorge trail guiding", "Brgy. Lake Lahit, Lake Sebu, South Cotabato", 1),
  ])

D("lake-holon", "Lake Holon, Mount Melibengoy",
  muncity=tboli_town, province="south-cotabato", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=6.1114, lon=124.8906,
  summary="A crater lake at 1,756 metres in Mount Melibengoy, reached on a half-day climb through T'boli land, with water clear enough to drink.",
  fee_label="PHP 350 Permit + guide", fee_min=350,
  signal_label="No signal at the lake", signal_good=False,
  difficulty="Strenuous", duration="2 days", gradient="from-emerald-950 to-slate-800",
  traffic=320, ret=42, peak="2,3,4,5,11,12",
  story=(
      "Lake Holon fills the crater of Mount Melibengoy, long known as Mount Parker, at about 1,756 metres above the municipality of T'boli. The crater was formed by a catastrophic eruption in 1641 that darkened the sky across the region, and the lake that replaced it is one of the cleanest bodies of water in the Philippines.",
      "Holon is sacred to the T'boli, and the climb begins with a registration and briefing at the Salacafe or Kule jump-off where community guides are assigned. Camping is on the crater shore with a carry-in, carry-out rule and a cap on numbers.",
      "November to May. The Salacafe trail is the gentler of the two; Kule is shorter and much steeper."
  ),
  logistics=(
      "General Santos International Airport (GES), then Koronadal and T'boli town",
      "PHP 350 permit and registration; guide PHP 1,000 - 1,500 per group of 5; porters PHP 600 - 900; camping included in the permit; habal-habal to the jump-off extra.",
      "Cash only past T'boli poblacion. Withdraw in Koronadal or General Santos."
  ),
  legs=[
      ("Bus or van, General Santos to Koronadal, then to T'boli town", "2 - 2.5 hrs", "PHP 180 - 250", 180, 250),
      ("Habal-habal to the Salacafe or Kule jump-off", "45 - 60 mins", "PHP 250 - 400", 250, 400),
      ("Guided climb to the crater and the lake shore", "3 - 5 hrs each way", "Guide PHP 1,000 - 1,500 per group", 1000, 1500),
  ],
  rules=pack("mountain", "lake", "ancestral", extra=[
      "The lake is drinking water and a sacred site. No soap, no washing, no urinating within the crater catchment.",
      "Carry out everything, including food waste. The crater has no drainage.",
      "Visitor numbers are capped. Register in advance through the T'boli LGU.",
  ]),
  phrases=say("tboli"),
  guides=[
      ("Lake Holon T'boli Community Guides", "Mandatory crater guiding, porters and camp management", "T'boli Municipal Tourism Office, South Cotabato", 1),
  ])

D("mount-matutum", "Mount Matutum",
  muncity=tupi, province="south-cotabato", region=R,
  tier="Famous Icon", category="Adventure & Sport",
  lat=6.3614, lon=125.0725,
  summary="The near-perfect volcanic cone standing over South Cotabato at 2,286 metres, a protected landscape, climbable in a long day from Tupi.",
  fee_label="PHP 200 Permit + guide", fee_min=200,
  signal_label="No signal above the farms", signal_good=False,
  difficulty="Strenuous", duration="2 days", gradient="from-green-950 to-emerald-800",
  traffic=240, ret=32, peak="2,3,4,5",
  story=(
      "Matutum is a textbook stratovolcano cone, 2,286 metres, visible from General Santos, Koronadal and Polomolok and effectively the province's landmark. It is a declared protected landscape and the catchment for much of South Cotabato's water.",
      "The lower slopes are Blaan and Tboli ancestral land and are farmed in coffee, banana and pineapple; the upper forest is mossy and holds hornbills and the Philippine tarsier's southern relatives. Guides come from the Tupi and Polomolok upland barangays and registration is with the DENR and the LGU.",
      "February to May. Start before dawn from Kablon or Linan; the summit clouds over by mid-morning."
  ),
  logistics=(
      "General Santos International Airport (GES), 1 hour to Tupi",
      "PHP 200 permit; guide PHP 1,200 - 2,000 per group; porters PHP 700 - 900 per day; registration at the Tupi tourism office.",
      "Cash only at the jump-off. ATMs in Tupi, Polomolok and Koronadal."
  ),
  legs=[
      ("Bus or van, General Santos to Tupi", "45 - 60 mins", "PHP 60 - 100", 60, 100),
      ("Habal-habal to the Kablon or Linan jump-off", "40 - 50 mins", "PHP 200 - 350", 200, 350),
      ("Guided climb to the summit and back", "2 days", "Guide PHP 1,200 - 2,000 per group", 1200, 2000),
  ],
  rules=pack("mountain", "ancestral", "farm"),
  phrases=say("hiligaynon"),
  guides=[
      ("Mount Matutum Protected Landscape PAMB", "Permits, registration and route briefing", "PAMB Office, Tupi, South Cotabato", 1),
      ("Tupi Upland Barangay Guides", "Accredited summit guiding and porters", "Brgy. Kablon, Tupi, South Cotabato", 1),
  ])

D("tboli-living-traditions", "T'boli School of Living Traditions, Lake Sebu",
  muncity=lake_sebu, province="south-cotabato", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=6.2300, lon=124.7100,
  summary="A community school where T'boli elders teach the hegalong, the kulintang, brass casting and the dances to their own young people, and visitors may sit in.",
  fee_label="PHP 200 Community Fee", fee_min=200,
  signal_label="4G Smart in the Poblacion", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-amber-900 to-emerald-950",
  traffic=160, ret=48, peak=DRY,
  story=(
      "Schools of Living Traditions are a national programme in which culture bearers teach their own art to the next generation in the community rather than in a classroom. The T'boli school at Lake Sebu covers the hegalong two-stringed lute, the kulintang gong row, the t'nalak loom, brass casting by the lost-wax method and the madal dances.",
      "The point of the school is transmission, not performance -- which means a visit is a visit to a class. Arranged ahead, the community will demonstrate and explain; arriving unannounced is an interruption.",
      "Arrange a day or two in advance through the centre. Mornings, when the sessions actually run."
  ),
  logistics=(
      "General Santos International Airport (GES), via Koronadal and Surallah",
      "PHP 200 community fee; demonstration and workshop PHP 1,500 - 3,500 per group by arrangement; instruments and brass sold directly.",
      "Cash only, small bills. GCash in Lake Sebu Poblacion."
  ),
  legs=[
      ("Bus and van, General Santos to Lake Sebu", "2.5 hrs", "PHP 220 - 280", 220, 280),
      ("Habal-habal to Brgy. Lamdalag", "15 mins", "PHP 60 - 100", 60, 100),
  ],
  rules=pack("ancestral", "weaving", extra=[
      "This is a school. Do not interrupt a session to pose with an instrument or a learner.",
      "Brass and instruments are made to be used. Ask before handling anything.",
  ]),
  phrases=say("tboli"),
  guides=[
      ("T'boli School of Living Traditions", "Music, dance, weaving and brass casting instruction", "Brgy. Lamdalag, Lake Sebu, South Cotabato", 1),
  ])

D("allah-valley-surallah", "The Allah Valley and the Surallah Rice Plain",
  muncity=surallah, province="south-cotabato", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=6.3681, lon=124.7458,
  summary="The rice bowl of southern Mindanao seen from the Surallah viewdeck, with the Allah river running the length of it and Matutum and Melibengoy on either side.",
  fee_label="Free", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-lime-900 to-emerald-800",
  traffic=90, ret=46, peak=YEAR,
  story=(
      "The Allah Valley runs north-west from Surallah through Banga, Norala and Santo Nino, a flat alluvial plain irrigated from the Allah river and planted almost entirely to rice. It is the largest contiguous rice area in southern Mindanao and the reason Koronadal is the regional centre.",
      "Surallah is the junction town for Lake Sebu and T'boli, and the viewdeck above it takes in the whole plain. The valley's farming was shaped by the post-war resettlement programmes that brought Ilonggo and Ilocano settlers into Cotabato, which is why Hiligaynon is the street language here.",
      "Harvest and planting -- roughly March to April and September to October -- when the plain is either gold or flooded mirror."
  ),
  logistics=(
      "General Santos International Airport (GES), 1.5 hours to Surallah",
      "Free at the viewdeck. Rice, fruit and vegetables sold at the Surallah public market at farm-gate prices.",
      "Cash at the market; GCash and ATMs in Surallah and Koronadal."
  ),
  legs=[
      ("Bus or van, General Santos to Koronadal, then Surallah", "1.5 - 2 hrs", "PHP 160 - 220", 160, 220),
  ],
  rules=pack("farm", "market", extra=[
      "The paddies are private and in production. Photograph from the road or the viewdeck.",
  ]),
  phrases=say("hiligaynon"),
  guides=[
      ("Surallah Municipal Tourism Office", "Viewdeck, valley orientation and Lake Sebu transfers", "Surallah Municipal Hall, South Cotabato", 1),
  ])

D("tupi-flower-farms", "Tupi Flower and Vegetable Farms",
  muncity=tupi, province="south-cotabato", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=6.3333, lon=125.0333,
  summary="Cut-flower and highland vegetable farms on Matutum's lower slopes, where Mindanao's roses and lettuce are actually grown.",
  fee_label="PHP 50 - 100 Farm Entry", fee_min=50,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-lime-900 to-amber-800",
  traffic=130, ret=58, peak=YEAR,
  story=(
      "Tupi sits at 400 to 800 metres on Matutum's apron, cool enough to grow roses, chrysanthemums, lettuce and strawberries that the lowland cannot. The farms supply florists and supermarkets across Mindanao and several open their rows to visitors.",
      "The area was settled in the resettlement decades and is now a mix of Ilonggo, Ilocano, Blaan and Tboli smallholders, with the Dole pineapple plantation at Polomolok on the next ridge. Farm-gate prices for flowers here are a third of city prices.",
      "Any month. Early morning for the cool and for the cut being loaded for market."
  ),
  logistics=(
      "General Santos International Airport (GES), 1 hour to Tupi",
      "PHP 50 - 100 entry at the farms that charge; flowers and produce sold at farm-gate; some farms offer picking for a fee.",
      "Cash at the farms; GCash and ATMs in Tupi poblacion."
  ),
  legs=[
      ("Bus or van, General Santos to Tupi", "45 - 60 mins", "PHP 60 - 100", 60, 100),
      ("Habal-habal or tricycle to the upland farm barangays", "20 - 30 mins", "PHP 100 - 200", 100, 200),
  ],
  rules=pack("farm", "market"),
  phrases=say("hiligaynon"),
  guides=[
      ("Tupi Municipal Tourism and Agriculture Office", "Farm referrals, picking arrangements and directions", "Tupi Municipal Hall, South Cotabato", 1),
  ])

D("marbel-public-market", "Marbel Public Market, Koronadal",
  muncity=koronadal, province="south-cotabato", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=6.5031, lon=124.8464,
  summary="The regional market for the Allah Valley and the T'boli highlands, where lowland rice meets upland coffee, abaca and native produce.",
  fee_label="Free", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-amber-900 to-stone-800",
  traffic=150, ret=76, peak=YEAR,
  story=(
      "Koronadal, called Marbel by everyone who lives there, is the regional centre of SOCCSKSARGEN and its market is where the valley's rice and the highland's produce change hands. The upland sections carry T'boli and Blaan goods -- brass, abaca, native coffee, wild honey.",
      "The city was founded by the 1939 National Land Settlement Administration resettlement, which is why its street language is Hiligaynon in the middle of Cotabato. The market is the clearest place to see what the province actually produces.",
      "From 5:00 AM for the trucks and the fish; mid-morning for the dry goods and the upland section."
  ),
  logistics=(
      "General Santos International Airport (GES), 1 hour to Koronadal",
      "No entrance. Produce at market prices; coffee and honey from the upland stalls roughly PHP 200 - 500 per kilo.",
      "Cash in small notes; GCash increasingly accepted and ATMs around the market."
  ),
  legs=[
      ("Bus or van, General Santos to Koronadal (Marbel)", "1 hr", "PHP 120 - 150", 120, 150),
  ],
  rules=pack("market"),
  phrases=say("hiligaynon"),
  guides=[
      ("Koronadal City Tourism Office", "Market orientation and producer referrals", "Koronadal City Hall, South Cotabato", 1),
  ])

D("polomolok-pineapple-plateau", "Polomolok Pineapple Plateau and Matutum Viewpoints",
  muncity=polomolok, province="south-cotabato", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=6.2200, lon=125.0650,
  summary="The Dole plantation plateau under Mount Matutum, where pineapple rows frame the cone from the roadside viewpoints.",
  fee_label="Free (viewpoints)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-lime-900 to-emerald-800",
  traffic=110, ret=50, peak=YEAR,
  story=(
      "Polomolok holds one of the largest pineapple operations in Asia, established from the 1960s on the plateau between General Santos and Matutum. The cannery and the fields employ a large part of the municipality, and the geometry of the rows against the volcano is the image of South Cotabato.",
      "The fields are private and worked; the roadside viewpoints along the national highway and the Kinilis road are public and free. Fresh fruit is sold at the roadside stalls at prices no city matches.",
      "Early morning for the clearest view of Matutum before cloud builds on the cone."
  ),
  logistics=(
      "General Santos International Airport (GES), 30 minutes to Polomolok",
      "Free at the roadside viewpoints; plantation tours are arranged by the company and rarely available; fruit at the roadside stalls.",
      "Cash for the stalls; GCash and ATMs in Polomolok."
  ),
  legs=[
      ("Bus or van, General Santos to Polomolok", "30 - 40 mins", "PHP 40 - 70", 40, 70),
  ],
  rules=pack("farm", extra=[
      "The fields are private property in production. Photograph from the road.",
  ]),
  phrases=say("hiligaynon"),
  guides=[
      ("Polomolok Municipal Tourism Office", "Viewpoint directions and Matutum jump-off referrals", "Polomolok Municipal Hall, South Cotabato", 1),
  ])

# ============================================================ COTABATO ======

D("asik-asik-falls", "Asik-Asik Falls, Alamada",
  muncity=alamada, province="cotabato", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=7.3600, lon=124.5600,
  summary="A sixty-metre wall of ferns and moss with spring water pouring straight out of the rock face -- no river above it, no catchment, just the cliff.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="No signal at the falls", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-950 to-lime-800",
  traffic=380, ret=48, peak=YEAR,
  story=(
      "Asik-Asik is not fed by a river. Groundwater emerges along a bedding plane across the full width of a sixty-metre cliff and falls as hundreds of separate threads through a curtain of ferns into a boulder stream below. Asik-asik is Hiligaynon for sprinkling.",
      "It was effectively unknown outside Alamada until around 2011, when photographs of it circulated and the municipality built a stair -- several hundred steps -- down to the base. The watershed above is Manobo ancestral land and the barangay runs the gate.",
      "Any month, since the spring does not depend on rain. Mornings for the light through the spray."
  ),
  logistics=(
      "Awang Airport, Cotabato (CBO) or General Santos (GES), then Midsayap or Libungan and up to Alamada",
      "PHP 30 barangay entrance; PHP 150 - 300 habal-habal from the poblacion; PHP 200 cottage.",
      "Cash only. Nearest ATMs are in Midsayap or Kabacan."
  ),
  legs=[
      ("Bus or van to Midsayap or Libungan, Cotabato", "2 - 4 hrs depending on origin", "PHP 150 - 350", 150, 350),
      ("Van or habal-habal to Alamada and Brgy. Dado", "1 - 1.5 hrs", "PHP 150 - 350", 150, 350),
      ("Descend the stair to the base of the falls", "15 mins down, 30 up", "Free", 0, 0),
  ],
  rules=pack("waterfall", "ancestral", extra=[
      "Do not pull at the ferns and moss on the face. The curtain is the attraction and it does not grow back quickly.",
      "Several hundred steps down means the same back up in heat. Plan for it.",
  ]),
  phrases=say("hiligaynon"),
  guides=[
      ("Brgy. Dado Falls Caretakers, Alamada", "Gate, stair maintenance and local guiding", "Alamada Municipal Tourism Desk, Cotabato", 1),
  ])

D("mount-apo-kidapawan", "Mount Apo via the Kidapawan Trail",
  muncity=kidapawan, province="cotabato", region=R,
  tier="Famous Icon", category="Adventure & Sport",
  lat=7.0075, lon=125.1181,
  summary="The classic western approach to the Philippines' highest mountain, through Lake Agco's boiling mud and the Mandarangan sulphur field to the summit boulders.",
  fee_label="PHP 500 - 1,500 Permit", fee_min=500,
  signal_label="No signal above the treeline", signal_good=False,
  difficulty="Expedition", duration="3 - 4 days", gradient="from-stone-900 to-emerald-900",
  traffic=520, ret=24, peak="2,3,4,5",
  story=(
      "The Kidapawan route is the oldest established trail up Apo Sandawa, starting at Lake Agco in Barangay Ilomavis and climbing past the Marbel river crossings, the Mandarangan sulphur vents and Lake Venado to the summit at 2,954 metres. It is longer than the Davao routes and takes in more of the volcano's working geology.",
      "The mountain is sacred to the Manobo and Bagobo-Tagabawa peoples on this side as well, and the Kidapawan permit process includes a community component. Climber numbers are capped under the Mount Apo Natural Park plan following the 2016 summit fire.",
      "February to May. Book the permit weeks ahead; the route closes periodically for rehabilitation."
  ),
  logistics=(
      "Awang Airport, Cotabato (CBO) or Davao (DVO), then bus to Kidapawan City",
      "PHP 500 - 1,500 permit depending on route and residency; guide PHP 2,500 - 4,000 per group; porters PHP 1,000 - 1,200 per day; medical certificate and orientation mandatory.",
      "Cash only past Kidapawan. ATMs and GCash in Kidapawan City."
  ),
  legs=[
      ("Bus or van, Davao City or Cotabato City to Kidapawan City", "2 - 3 hrs", "PHP 180 - 280", 180, 280),
      ("Habal-habal or van, Kidapawan to Lake Agco, Brgy. Ilomavis", "1 hr", "PHP 300 - 500", 300, 500),
      ("Guided climb to the summit and back", "3 - 4 days", "Guide PHP 2,500 - 4,000 per group", 2500, 4000),
  ],
  rules=pack("mountain", "ancestral", extra=[
      "Carry out all rubbish including tissue; the summit zone has no soil and nothing breaks down there.",
      "No open fires above the last camp.",
      "Stay upwind of the Mandarangan solfataras; sulphur dioxide pools in still air.",
      "The climber cap is enforced at the jump-off. No permit means no climb.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Mount Apo Natural Park PAMB, Kidapawan", "Permits, quota, orientation and closures", "PAMB Office, Kidapawan City, Cotabato", 1),
      ("Ilomavis Guides and Porters Association", "Accredited Kidapawan-route guiding and porters", "Brgy. Ilomavis, Kidapawan City", 1),
  ])

D("lake-agco-mandarangan", "Lake Agco and the Mandarangan Mud Springs",
  muncity=kidapawan, province="cotabato", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.9931, lon=125.1000,
  summary="Boiling mud pots and sulphur springs at 1,200 metres on Mount Apo's western flank, with hot pools you can actually soak in and a cold lake beside them.",
  fee_label="PHP 100 Entrance", fee_min=100,
  signal_label="Weak signal at the resort", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-amber-900 to-stone-900",
  traffic=200, ret=56, peak=DRY,
  story=(
      "Lake Agco sits at about 1,200 metres in Barangay Ilomavis, the jump-off for the Kidapawan trail up Apo, and the ground around it is geothermally active -- boiling mud pots, fumaroles, and sulphur water hot enough to cook an egg in, which the staff will demonstrate.",
      "The site is also the Philippines' main geothermal power field: the Mount Apo Geothermal Plant generates from the same system. Soaking pools are fed from the springs and cooled to usable temperatures; the cold lake is next to them.",
      "Dry season. It is cold at this altitude, which makes the hot pools worth the trip even at midday."
  ),
  logistics=(
      "Awang Airport, Cotabato (CBO) or Davao (DVO), then Kidapawan City",
      "PHP 100 entrance; PHP 300 - 600 cottage; hot pool access included; guided mud-spring walk PHP 150.",
      "Cash only at the gate; ATMs and GCash in Kidapawan City."
  ),
  legs=[
      ("Bus or van, Davao or Cotabato City to Kidapawan City", "2 - 3 hrs", "PHP 180 - 280", 180, 280),
      ("Habal-habal or van to Lake Agco, Brgy. Ilomavis", "1 hr", "PHP 300 - 500", 300, 500),
  ],
  rules=pack("hotspring", extra=[
      "The mud pots are at boiling point and the crust around them is thin. Stay on the boardwalk and the marked path.",
      "Hydrogen sulphide collects in hollows on still days. Leave if you feel lightheaded.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Lake Agco Site Staff and Ilomavis Guides", "Mud spring walk, pool safety and Apo jump-off", "Brgy. Ilomavis, Kidapawan City, Cotabato", 1),
  ])

D("kidapawan-fruit-market", "Kidapawan City Fruit Market",
  muncity=kidapawan, province="cotabato", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=7.0083, lon=125.0894,
  summary="The fruit basket of Cotabato at the foot of Mount Apo, where durian, marang, lanzones and mangosteen come in at prices that will annoy you later.",
  fee_label="Free", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-amber-900 to-emerald-900",
  traffic=120, ret=74, peak="8,9,10,11",
  story=(
      "Kidapawan sits on Apo's volcanic apron and grows fruit on it -- durian, marang, mangosteen, lanzones, rambutan -- which is why the city brands itself the fruit basket of Cotabato and holds a Timpupo fruit festival in August.",
      "The market is a working wholesale and retail point rather than a tourist stop, and the prices reflect that: durian here runs well under Davao city rates in season. It is also the staging town for the Kidapawan Apo trail, so climbers stock up here.",
      "August to October for the full fruit calendar. Mornings for the trucks."
  ),
  logistics=(
      "Awang Airport, Cotabato (CBO) or Davao (DVO), then Kidapawan City",
      "No entrance. Fruit at wholesale and retail market prices, roughly PHP 50 - 150 per kilo for durian in season.",
      "Cash in small notes; GCash accepted by many vendors; ATMs around the market."
  ),
  legs=[
      ("Bus or van, Davao City or Cotabato City to Kidapawan City", "2 - 3 hrs", "PHP 180 - 280", 180, 280),
  ],
  rules=pack("market", extra=[
      "Durian cannot go on a bus or a plane as hand carry. Have it vacuum-packed at the market.",
  ]),
  phrases=say("hiligaynon"),
  guides=[
      ("Kidapawan City Tourism Office", "Market orientation, Timpupo festival and Apo staging", "Kidapawan City Hall, Cotabato", 1),
  ])

D("arakan-valley-manobo", "Arakan Valley Manobo Communities",
  muncity=arakan, province="cotabato", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=7.3667, lon=125.1333,
  summary="Manobo communities in the upland valley north of Kidapawan, where visits are arranged through the tribal council and the welcome is a real one.",
  fee_label="PHP 150 Community Fee", fee_min=150,
  signal_label="Weak signal in the valley", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-amber-900 to-emerald-950",
  traffic=40, ret=32, peak=DRY,
  story=(
      "The Arakan valley in northern Cotabato holds Manobo communities with titled ancestral domain across the uplands toward the Davao de Oro border. Agriculture, abaca and upland rice are the economy, and the valley has a long and difficult history of displacement.",
      "A visit arranged through the tribal council covers the ritual welcome, the kulintang and agong ensembles, backstrap weaving, and a frank conversation about land. This is not a performance venue; nothing happens here without the council.",
      "Dry season, arranged well in advance. Confirm conditions with the municipality the week you plan to travel."
  ),
  logistics=(
      "Awang Airport, Cotabato (CBO) or Davao (DVO), then Kidapawan and up to Arakan",
      "PHP 150 community fee; cultural programme PHP 2,000 - 4,000 per group by arrangement; crafts sold directly.",
      "Cash only, small bills. Withdraw in Kidapawan City."
  ),
  legs=[
      ("Bus or van, Davao or Cotabato City to Kidapawan City", "2 - 3 hrs", "PHP 180 - 280", 180, 280),
      ("Van or habal-habal, Kidapawan to Arakan", "1.5 - 2 hrs", "PHP 150 - 300", 150, 300),
  ],
  rules=pack("ancestral", "weaving", extra=[
      "Coordinate with the Arakan municipal tourism office and the tribal council a week ahead; access is sometimes closed at short notice and the LGU is the only reliable source on the day.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Arakan Manobo Tribal Council", "Community visits, cultural programme and craft sales", "Arakan Municipal Hall, Cotabato", 1),
  ])

D("magpet-highland-coffee", "Magpet Highland Coffee and Apo's North Slope",
  muncity=magpet, province="cotabato", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=7.1167, lon=125.1000,
  summary="Arabica smallholdings on Mount Apo's northern slope in Magpet, with farm visits, a cold climate and a view of the volcano from behind.",
  fee_label="PHP 100 Farm Tour", fee_min=100,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-amber-900 to-emerald-900",
  traffic=70, ret=56, peak="11,12,1,2,3",
  story=(
      "Magpet sits on Apo's north-western flank at 500 to 1,200 metres, cool enough for arabica, and its smallholder growers -- Manobo, Obo and settler families -- have been shifting from selling dried cherry to processing and selling their own lots.",
      "The municipality is also a quieter jump-off for Apo and for the Mount Apo north slope trails. The farm visits cover picking, pulping, drying and a cupping, and the growers sell direct.",
      "Harvest is roughly November to March, which is when a farm visit shows anything."
  ),
  logistics=(
      "Awang Airport, Cotabato (CBO) or Davao (DVO), then Kidapawan and up to Magpet",
      "PHP 100 farm tour with a cupping; green and roasted coffee sold directly by the growers.",
      "Cash at the farms; ATMs and GCash in Kidapawan City."
  ),
  legs=[
      ("Bus or van, Davao or Cotabato City to Kidapawan City", "2 - 3 hrs", "PHP 180 - 280", 180, 280),
      ("Van or habal-habal, Kidapawan to Magpet and the upland barangays", "1 - 1.5 hrs", "PHP 150 - 300", 150, 300),
  ],
  rules=pack("farm", "ancestral", extra=[
      "Buy at the growers' posted price. Haggling here comes straight out of a smallholder's margin.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Magpet Coffee Growers and Municipal Tourism", "Farm visits, processing demonstration and cupping", "Magpet Municipal Hall, Cotabato", 1),
  ])

# ====================================================== SULTAN KUDARAT ======

D("baras-bird-sanctuary", "Baras Bird Sanctuary, Tacurong",
  muncity=tacurong, province="sultan-kudarat", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=6.6833, lon=124.6667,
  summary="A private bamboo grove in Tacurong where tens of thousands of herons and egrets roost every evening, protected by one family for decades.",
  fee_label="PHP 60 Entrance", fee_min=60,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-emerald-900 to-amber-800",
  traffic=200, ret=52, peak="11,12,1,2,3",
  story=(
      "The sanctuary is a few hectares of bamboo and fruit trees on the Baras family's land in Tacurong, where egrets, night herons and openbills began roosting decades ago and were simply left alone. The colony now runs into the tens of thousands, and the evening return is the show.",
      "The family refused to cut the grove or let hunters in, which in a province with no other protected roost is why the birds are still there. It has since been declared a local conservation area and the family still runs it.",
      "Arrive by 4:30 PM for the return to roost, or before 6:00 AM for the departure. November to March for the highest numbers."
  ),
  logistics=(
      "General Santos International Airport (GES) or Awang (CBO), then Tacurong City",
      "PHP 60 entrance; guided walk included; bird hide access at no extra charge.",
      "Cash at the gate; GCash and ATMs in Tacurong City."
  ),
  legs=[
      ("Bus or van, General Santos or Koronadal to Tacurong City", "1 - 1.5 hrs", "PHP 100 - 150", 100, 150),
      ("Tricycle to Brgy. D'Ledesma and the sanctuary", "15 mins", "PHP 50 - 80", 50, 80),
  ],
  rules=pack("sanctuary", extra=[
      "No flash, no clapping, no shouting and no drones. A flushed colony abandons nests.",
      "Stay on the paths and under the hides; the ground under a roost is the colony's own.",
  ]),
  phrases=say("hiligaynon"),
  guides=[
      ("Baras Bird Sanctuary Family Guides", "Roost timing, hide access and species identification", "Brgy. D'Ledesma, Tacurong City, Sultan Kudarat", 1),
  ])

D("lebak-coast", "Lebak Coast and Tibpuan Beach",
  muncity=lebak, province="sultan-kudarat", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.6247, lon=124.0617,
  summary="Sultan Kudarat's west coast on the Moro Gulf, a long grey-sand beach and a fishing port, on a road most travellers never take.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-cyan-900 to-stone-800",
  traffic=60, ret=46, peak=DRY,
  story=(
      "Lebak faces the Moro Gulf on the far western side of Sultan Kudarat, cut off from the rest of the province by the Daguma range -- the road in comes down from Isulan over the mountains or up the coast from Kalamansig. Tibpuan is its main beach.",
      "The town is a mix of Maguindanaon, Teduray, Ilonggo and Cebuano settlers and a working fishing port. There is almost no tourism here and that is the appeal; the coast is long, empty and cheap.",
      "March to June for calm gulf water. The mountain road is poor in the wet season."
  ),
  logistics=(
      "Awang Airport, Cotabato (CBO) or General Santos (GES), then Isulan and over the Daguma range",
      "PHP 30 entrance where collected; PHP 200 - 500 cottage; boat hire PHP 600 - 1,200.",
      "Cash only. GCash and an ATM in Lebak poblacion."
  ),
  legs=[
      ("Bus or van, General Santos or Cotabato City to Isulan", "2 - 3 hrs", "PHP 180 - 260", 180, 260),
      ("Van or bus, Isulan over the Daguma range to Lebak", "2.5 - 3.5 hrs", "PHP 180 - 280", 180, 280),
  ],
  rules=pack("reef", extra=[
      "This is a working fishing shore. Keep clear of nets and hauled boats.",
      "Confirm road conditions with the LGU before taking the mountain route in the wet season.",
  ]),
  phrases=say("hiligaynon"),
  guides=[
      ("Lebak Municipal Tourism Desk", "Beach access, boats and road conditions", "Lebak Municipal Hall, Sultan Kudarat", 1),
  ])

D("kalamansig-coast", "Kalamansig and the Moro Gulf Coast",
  muncity=kalamansig, province="sultan-kudarat", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.5569, lon=124.0506,
  summary="A remote Moro Gulf port town with reef islets offshore, waterfalls in the hills behind, and no visitor infrastructure at all.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="Weak signal", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-cyan-900 to-emerald-800",
  traffic=40, ret=40, peak=DRY,
  story=(
      "Kalamansig sits south of Lebak on the same cut-off western coast, a fishing and logging port with reef islets a short boat ride out and rivers coming down off the Daguma range behind it. It is one of the least-visited municipalities in Region XII.",
      "The population is Maguindanaon, Teduray, Manobo-Dulangan and settler, and the Daguma uplands behind the town are ancestral domain. There are no resorts; arrangements go through the municipality.",
      "March to June. Check conditions with the LGU and the local police before travelling; the area has periodic advisories."
  ),
  logistics=(
      "Awang Airport, Cotabato (CBO) or General Santos (GES), then Isulan and over the Daguma range",
      "PHP 50 environmental fee; PHP 800 - 1,800 boat to the reef islets; homestay PHP 400 - 700.",
      "Cash only, and bring enough. Cash-out is unreliable west of the Daguma range."
  ),
  legs=[
      ("Bus or van, General Santos or Cotabato City to Isulan", "2 - 3 hrs", "PHP 180 - 260", 180, 260),
      ("Van or bus, Isulan over the range to Kalamansig", "3 - 4 hrs", "PHP 200 - 320", 200, 320),
      ("Village boat to the reef islets", "30 - 45 mins", "PHP 800 - 1,800", 800, 1800),
  ],
  rules=pack("island", "reef", "ancestral", extra=[
      "Coordinate with the Kalamansig municipal office and the PNP station a day ahead; access here is sometimes closed at short notice and the LGU is the only reliable source on the day.",
  ]),
  phrases=say("maguindanaon"),
  guides=[
      ("Kalamansig Municipal Tourism Desk", "Boats, homestays and current advisories", "Kalamansig Municipal Hall, Sultan Kudarat", 1),
  ])

D("lake-buluan-lutayan", "Lake Buluan, Lutayan Shore",
  muncity=lutayan, province="sultan-kudarat", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.6900, lon=124.8000,
  summary="A broad shallow freshwater lake shared between two provinces, worked by fisherfolk from stilt villages, and one of the best bird sites in the region.",
  fee_label="PHP 30 + boat", fee_min=30,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-emerald-900 to-amber-900",
  traffic=50, ret=42, peak="11,12,1,2,3",
  story=(
      "Lake Buluan covers roughly 6,000 hectares of shallow freshwater between Sultan Kudarat and Maguindanao del Sur, part of the Liguasan Marsh system. It is fished hard -- tilapia, mudfish, catfish -- from stilt houses and fish pens out on the water.",
      "The lake is also a significant waterbird site, with egrets, ducks and jacanas in numbers through the northern winter. Lutayan's shore is the easiest access from the Sultan Kudarat side, and the boats are the fisherfolk's own.",
      "November to March for the birds and for the calmest water. Early morning for both."
  ),
  logistics=(
      "General Santos International Airport (GES), then Tacurong or Isulan and on to Lutayan",
      "PHP 30 barangay fee; PHP 500 - 900 fishing boat for a lake circuit; no built facilities.",
      "Cash only; GCash in Tacurong and Isulan."
  ),
  legs=[
      ("Bus or van, General Santos to Tacurong City", "1 - 1.5 hrs", "PHP 100 - 150", 100, 150),
      ("Van or habal-habal, Tacurong to the Lutayan lakeshore", "40 - 60 mins", "PHP 100 - 200", 100, 200),
      ("Fishing boat circuit of the lake and stilt villages", "2 - 3 hrs", "PHP 500 - 900", 500, 900),
  ],
  rules=pack("lake", "marsh", extra=[
      "The stilt houses and fish pens are homes and livelihoods. Do not board or tie up without being asked.",
  ]),
  phrases=say("maguindanaon"),
  guides=[
      ("Lutayan Lakeshore Fisherfolk", "Lake boats, stilt village circuits and bird spotting", "Lutayan Municipal Hall, Sultan Kudarat", 1),
  ])

D("daguma-range-esperanza", "Daguma Range, Esperanza",
  muncity=esperanza_sk, province="sultan-kudarat", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.5700, lon=124.5133,
  summary="The forested mountain wall that cuts Sultan Kudarat in half, with Manobo-Dulangan communities in it and almost no outside visitors.",
  fee_label="PHP 100 Community Fee", fee_min=100,
  signal_label="No signal in the range", signal_good=False,
  difficulty="Strenuous", duration="2 days", gradient="from-green-950 to-emerald-900",
  traffic=25, ret=22, peak="2,3,4,5",
  story=(
      "The Daguma range runs north-south through Sultan Kudarat, separating the Allah Valley side from the Moro Gulf coast, and still carries substantial forest on its upper slopes. It is the reason Lebak and Kalamansig feel like a different province.",
      "Manobo-Dulangan communities hold ancestral domain across much of the range and are the only practical guides into it. There is no trail infrastructure, no register beyond the barangay's, and logging pressure is the live issue.",
      "February to May, arranged through the municipality and the tribal council, with conditions confirmed the week of travel."
  ),
  logistics=(
      "General Santos International Airport (GES), then Isulan and Esperanza",
      "PHP 100 community fee; guide PHP 1,000 - 2,000 per group; porters by arrangement; no facilities.",
      "Cash only, small bills. Withdraw in Isulan or Tacurong."
  ),
  legs=[
      ("Bus or van, General Santos to Isulan", "2 - 2.5 hrs", "PHP 160 - 230", 160, 230),
      ("Van or habal-habal, Isulan to Esperanza and the upland barangay", "1.5 - 2 hrs", "PHP 200 - 400", 200, 400),
      ("Guided trek into the range", "2 days", "Guide PHP 1,000 - 2,000 per group", 1000, 2000),
  ],
  rules=pack("mountain", "ancestral", extra=[
      "Coordinate with the Esperanza municipal office and the tribal council well ahead; access here is sometimes closed at short notice and the LGU is the only reliable source on the day.",
  ]),
  phrases=say("hiligaynon"),
  guides=[
      ("Esperanza Municipal Tourism and Dulangan Guides", "Range access, council clearance and trek guiding", "Esperanza Municipal Hall, Sultan Kudarat", 1),
  ])

# =========================================================== SARANGANI ======

D("gumasa-beach-glan", "Gumasa Beach, Glan",
  muncity=glan, province="sarangani", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=5.9103, lon=125.1264,
  summary="Several kilometres of fine white sand on Sarangani Bay, called the Boracay of the South and host to the SarBay music festival every May.",
  fee_label="PHP 50 - 150 Entrance", fee_min=50,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-amber-700",
  traffic=520, ret=78, peak="3,4,5,6,11,12", festival=(5, "Sarangani Bay Festival (SarBay)"),
  story=(
      "Gumasa is a long crescent of powder-fine white sand on the eastern arm of Sarangani Bay in Glan, backed by coconut and with a shallow turquoise shelf. The comparison to Boracay is the local slogan and is not unreasonable on the sand itself.",
      "Glan is also one of the oldest towns in Sarangani with a cluster of American-era and post-war heritage houses in the poblacion. The Sarangani Bay Festival in May turns the beach into the biggest beach event in southern Mindanao.",
      "March to June for the water; the third week of May for SarBay if a crowd is what you want. Weekdays outside May are near-empty."
  ),
  logistics=(
      "General Santos International Airport (GES), 1.5 hours to Glan",
      "PHP 50 - 150 entrance depending on the beach operation; PHP 400 - 1,200 cottage; boat hire PHP 800 - 1,500.",
      "GCash and ATMs in Glan poblacion; cash on the beach."
  ),
  legs=[
      ("Bus or van, General Santos to Glan", "1.5 - 2 hrs", "PHP 120 - 180", 120, 180),
      ("Tricycle or habal-habal, Glan poblacion to Gumasa", "20 - 25 mins", "PHP 80 - 150", 80, 150),
  ],
  rules=pack("reef", extra=[
      "Sarangani Bay is a protected seascape. No coral, shells or sand leave the beach.",
      "During SarBay the beach is a licensed event space with its own rules; respect the marked zones.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Glan Municipal Tourism Office", "Beach operations, SarBay logistics and heritage house walk", "Glan Municipal Hall, Sarangani", 1),
      ("Gumasa Beach Operators Association", "Cottages, boats and beach safety watch", "Brgy. Gumasa, Glan, Sarangani", 1),
  ])

D("ayub-cave-maitum", "Ayub Cave and the Maitum Burial Jars",
  muncity=maitum, province="sarangani", region=R,
  tier="Famous Icon", category="Heritage & History",
  lat=6.0417, lon=124.4750,
  summary="The cave where anthropomorphic burial jars with modelled human faces were found, dated to the metal age and unlike anything else in the Philippines.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="Weak signal at the cave", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-stone-900 to-amber-900",
  traffic=130, ret=28, peak=DRY,
  story=(
      "In 1991 the National Museum excavated Ayub Cave in Barangay Pinol, Maitum, and recovered earthenware secondary burial jars whose lids are modelled as human heads -- with eyes, noses, mouths, some smiling, some with ear ornaments. They date to roughly 5 BC to 225 AD and nothing comparable has been found anywhere else in the archipelago.",
      "The originals are in the National Museum; the cave and a local interpretive display are what Maitum has. The find reframed the metal age in Mindanao, and the faces are now the municipality's and the province's emblem.",
      "Dry season. The cave approach is a short climb and gets slippery after rain."
  ),
  logistics=(
      "General Santos International Airport (GES), then the Sarangani west coast road to Maitum",
      "PHP 50 entrance; PHP 200 - 300 local guide; interpretive display included.",
      "Cash only; GCash in Maitum poblacion."
  ),
  legs=[
      ("Bus or van, General Santos to Maitum", "2.5 - 3 hrs", "PHP 180 - 260", 180, 260),
      ("Habal-habal to Brgy. Pinol and the cave", "25 - 35 mins", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("cave", "museum", extra=[
      "This is an excavated burial site. Do not dig, move stones or remove anything, including potsherds.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Maitum Municipal Tourism and Site Guides", "Cave guiding and burial jar interpretation", "Maitum Municipal Hall, Sarangani", 1),
  ])

D("tuka-marine-park-kiamba", "Tuka Marine Park, Kiamba",
  muncity=kiamba, province="sarangani", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=5.9833, lon=124.6333,
  summary="Four small coves and a protected reef on Sarangani's west coast, reached by boat from Kiamba, with the best shore snorkelling in the province.",
  fee_label="PHP 75 + boat", fee_min=75,
  signal_label="Weak signal at the coves", signal_good=False,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-emerald-700",
  traffic=110, ret=56, peak=DRY,
  story=(
      "Tuka is a set of four small coves tucked under a headland west of Kiamba, inside a municipal marine protected area, with a reef that starts a few metres off the sand. Boats run from the Kiamba shore because there is no road in.",
      "The sanctuary is patrolled by Bantay Dagat volunteers and the coves have been kept deliberately undeveloped -- cottages, a toilet block, nothing more. Kiamba is Blaan, Tboli, Maguindanaon and settler, with weaving traditions in the uplands behind.",
      "March to June for visibility. The coves are exposed to the gulf swell at the end of the year."
  ),
  logistics=(
      "General Santos International Airport (GES), then the west coast road to Kiamba",
      "PHP 75 environmental fee; PHP 800 - 1,500 boat for up to 8; PHP 300 cottage; PHP 150 snorkel rental.",
      "Cash only at the coves; GCash and an ATM in Kiamba poblacion."
  ),
  legs=[
      ("Bus or van, General Santos to Kiamba", "2 - 2.5 hrs", "PHP 150 - 220", 150, 220),
      ("Boat from the Kiamba shore to the Tuka coves", "20 - 30 mins", "PHP 800 - 1,500 (up to 8 pax)", 800, 1500),
  ],
  rules=pack("island", "reef", "sanctuary"),
  phrases=say("cebuano"),
  guides=[
      ("Tuka Marine Park Boatmen and Bantay Dagat", "Cove transfers, snorkel guiding and reef patrol", "Kiamba Municipal Tourism Office, Sarangani", 1),
  ])

D("lemlunay-reef-maasim", "Lemlunay Reef, Maasim",
  muncity=maasim, province="sarangani", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=5.9500, lon=125.0333,
  summary="The dive coast of Sarangani Bay, with walls, a sardine run and the Tboli word for paradise attached to it.",
  fee_label="PHP 100 + dive fees", fee_min=100,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Moderate", duration="Full day", gradient="from-cyan-950 to-emerald-800",
  traffic=130, ret=66, peak=DRY,
  story=(
      "Lemlunay is Tboli for paradise or the afterlife, and the name was given to the dive area off Maasim on the western arm of Sarangani Bay. The sites run from shallow coral garden to wall, with regular pelagic traffic and a seasonal sardine aggregation.",
      "Sarangani Bay is a declared protected seascape, and the dive operators work with the municipality and the Bantay Dagat on the sanctuary zones. Maasim's uplands are Tboli and Blaan, and the Lemlunay festival is tied to the same name.",
      "March to June for the flattest water and best visibility. Ask operators about the sardine aggregation timing."
  ),
  logistics=(
      "General Santos International Airport (GES), 1 hour to Maasim",
      "PHP 100 environmental fee; two-tank dive roughly PHP 2,500 - 3,500 with gear; snorkel trips PHP 600 - 1,200.",
      "Card and GCash with the established dive operators; cash for the barangay fees."
  ),
  legs=[
      ("Bus or van, General Santos to Maasim", "1 - 1.5 hrs", "PHP 90 - 140", 90, 140),
      ("Dive boat from the Maasim shore to the reef sites", "15 - 40 mins", "Included in the dive package", 0, 0),
  ],
  rules=pack("reef", "sanctuary", extra=[
      "Certification is checked. Discover-scuba is available but the wall sites are not for it.",
      "Sanctuary zones are no-take and marked. The Bantay Dagat do board boats.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Maasim Dive Operators and Bantay Dagat", "Guided dives, snorkel trips and sanctuary briefing", "Maasim Municipal Tourism Office, Sarangani", 1),
  ])

D("sarangani-bay-seascape", "Sarangani Bay Protected Seascape, Alabel",
  muncity=alabel, province="sarangani", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.1000, lon=125.2833,
  summary="The whole bay as one protected seascape, with mangrove rehabilitation sites, a turtle hatchery and whale shark sightings off the Alabel shore.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-cyan-900 to-emerald-800",
  traffic=90, ret=48, peak=DRY,
  story=(
      "Sarangani Bay was declared a protected seascape in 1996, covering about 215,000 hectares of water and shoreline across six municipalities and General Santos. It is the management frame for everything else on this coast -- the dive sites, the beaches, the tuna fishery.",
      "The Alabel shore holds mangrove rehabilitation plots, a sea turtle hatchery and the provincial environment office that runs the whole thing. Whale sharks move through the bay seasonally and sightings are reported rather than chased.",
      "Dry season. Ask at the provincial environment office about hatchling releases and the whale shark season before planning around either."
  ),
  logistics=(
      "General Santos International Airport (GES), 30 minutes to Alabel",
      "PHP 50 entrance at the managed sites; guided mangrove walk PHP 200 - 400; hatchery visit by arrangement.",
      "Cash at the sites; GCash and ATMs in Alabel and General Santos."
  ),
  legs=[
      ("Bus or van, General Santos to Alabel", "25 - 35 mins", "PHP 30 - 60", 30, 60),
      ("Tricycle to the mangrove and hatchery sites", "15 mins", "PHP 50 - 90", 50, 90),
  ],
  rules=pack("marsh", "sanctuary", "reef", extra=[
      "Whale sharks are not to be touched, fed or chased. Operators that offer otherwise are breaking the seascape rules.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Sarangani Bay Protected Seascape Office", "Mangrove sites, hatchery visits and seascape rules", "Provincial Capitol, Alabel, Sarangani", 1),
  ])

D("malungon-blaan-weaving", "Malungon Blaan Communities",
  muncity=malungon, province="sarangani", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=6.2706, lon=125.2786,
  summary="Blaan communities in the hills between Sarangani and Davao del Sur, where mabal tabih weaving, beadwork and the kumbing are still practised.",
  fee_label="PHP 150 Community Fee", fee_min=150,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-amber-900 to-emerald-950",
  traffic=60, ret=38, peak=DRY,
  story=(
      "Malungon is Sarangani's only inland municipality, in the hills on the Davao del Sur boundary, and it is the province's Blaan heartland. Blaan mabal tabih is ikat-dyed abaca woven on a backstrap loom, worn with elaborate beadwork and embroidered blouses.",
      "The weavers are few and mostly elderly, and the province runs transmission programmes with the communities. A visit arranged through the council means a demonstration and direct purchase -- the part that actually sustains the practice.",
      "Dry season, arranged a day or two ahead so the weavers are expecting visitors."
  ),
  logistics=(
      "General Santos International Airport (GES), 1 hour to Malungon",
      "PHP 150 community fee; demonstration PHP 1,500 - 3,000 per group by arrangement; textiles priced and sold by the weavers.",
      "Cash only, and bring enough -- a woven panel is weeks of work."
  ),
  legs=[
      ("Bus or van, General Santos to Malungon", "1 - 1.5 hrs", "PHP 80 - 130", 80, 130),
      ("Habal-habal to the upland weaving barangay", "30 - 45 mins", "PHP 150 - 300", 150, 300),
  ],
  rules=pack("ancestral", "weaving"),
  phrases=say("cebuano"),
  guides=[
      ("Malungon Blaan Weavers and Municipal Tourism", "Weaving visits, demonstrations and direct sales", "Malungon Municipal Hall, Sarangani", 1),
  ])

# ==================================================== GENERAL SANTOS CITY ===

D("gensan-fish-port", "General Santos Fish Port Complex Tuna Auction",
  muncity=gensan, province="general-santos", region=R,
  tier="Famous Icon", category="Food & Market",
  lat=6.1069, lon=125.1703,
  summary="The tuna capital's 5 AM auction floor, where yellowfin the size of a person are graded, cored and sold for the Japanese market, and it is free to watch.",
  fee_label="Free (register at the gate)", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-cyan-900 to-stone-800",
  traffic=340, ret=72, peak=YEAR, festival=(9, "Tuna Festival"),
  story=(
      "General Santos handles the largest tuna landings in the Philippines, and the fish port complex at Tambler is where it happens: handline-caught yellowfin brought in whole, laid out on the floor, core-sampled with a steel probe, graded by eye and colour, and sold within the hour for air freight to Japan.",
      "The handline fishery is the point of local pride -- single hooks from small boats rather than purse seines -- and the port is a working industrial facility that happens to let visitors in. The city's Tuna Festival in September is built around it.",
      "5:00 to 7:00 AM, when the boats have landed and the grading is on. Register at the gate; closed shoes required."
  ),
  logistics=(
      "General Santos International Airport (GES), 20 minutes to Tambler",
      "Free, with registration at the administration gate. Closed footwear is required. Fish sold at the adjacent market at landing prices.",
      "Card, GCash and ATMs in the city; cash at the market."
  ),
  legs=[
      ("Taxi, jeepney or tricycle, General Santos city centre to the Fish Port Complex, Tambler", "20 - 30 mins", "PHP 50 - 200", 50, 200),
  ],
  rules=pack("market", extra=[
      "This is a working industrial floor with forklifts, ice and steel probes. Stay where the staff put you.",
      "Closed shoes are mandatory and the gate enforces it.",
      "Ask before photographing graders and buyers; the grading is commercially sensitive.",
  ]),
  phrases=say("hiligaynon"),
  guides=[
      ("General Santos City Tourism Office", "Auction access, timing and guided port visits", "General Santos City Hall", 1),
      ("Fish Port Complex Administration", "Gate registration and floor escort", "Brgy. Tambler, General Santos City", 1),
  ])

D("queen-tuna-park", "Queen Tuna Park and the Sarangani Bay Baywalk",
  muncity=gensan, province="general-santos", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=6.1047, lon=125.1583,
  summary="General Santos's public waterfront on Sarangani Bay, with a grilled-tuna row along it and the cheapest good seafood in Mindanao.",
  fee_label="Free (food pay-as-you-go)", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-cyan-900 to-amber-800",
  traffic=200, ret=82, peak=YEAR,
  story=(
      "Queen Tuna Park is the city's baywalk, a stretch of Sarangani Bay shoreline with a promenade, a market and a line of grills. What you eat here is the part of the tuna that does not go to Japan -- jaw, belly, collar, panga -- grilled over charcoal and sold by the piece.",
      "Tuna panga and buntot at a seaside carinderia is the single most characteristic meal in the city, and it costs a fraction of what the same cut fetches anywhere else. The park also handles ferry traffic to Sarangani's islands.",
      "Late afternoon into evening, when the grills are lit and the bay cools down."
  ),
  logistics=(
      "General Santos International Airport (GES), 20 minutes to the baywalk",
      "No entrance. Grilled tuna jaw or belly roughly PHP 150 - 350 a piece with rice; by weight at the market stalls.",
      "Cash in small notes; GCash at many stalls; ATMs in the city centre."
  ),
  legs=[
      ("Jeepney, tricycle or taxi to Queen Tuna Park, General Santos", "10 - 20 mins", "PHP 15 - 150", 15, 150),
  ],
  rules=pack("market"),
  phrases=say("hiligaynon"),
  guides=[
      ("Queen Tuna Park Vendors Association", "Stall directory, cuts and posted pricing", "Queen Tuna Park, General Santos City", 0),
      ("General Santos City Tourism Office", "Guided food walks and ferry information", "General Santos City Hall", 1),
  ])
