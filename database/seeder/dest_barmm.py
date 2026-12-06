"""Bangsamoro Autonomous Region in Muslim Mindanao (BARMM): Basilan,
Lanao del Sur, Maguindanao del Norte, Maguindanao del Sur, Tawi-Tawi,
Cotabato City.

Sulu is not here. The Supreme Court ruled in 2024 that Sulu is excluded from
BARMM after its 2019 plebiscite vote, so it sits under Region IX in
dest_zamboanga.py. Isabela City, on Basilan island, voted to stay out in 2001
and is likewise under Region IX.

This is the oldest Islamic ground in the Philippines and the region with the
least tourism infrastructure. Several entries carry a standing advisory to
clear the trip with the LGU and the police first; in Lanao del Sur and the
Basilan interior that is not a formality.
"""

from model import D, muncity, pack, say
from packs import ADVISORY_COORDINATE

R = "barmm"

lamitan      = muncity("lamitan", "Lamitan City", "basilan", "City")
maluso       = muncity("maluso", "Maluso", "basilan")
sumisip      = muncity("sumisip", "Sumisip", "basilan")

marawi       = muncity("marawi", "Marawi City", "lanao-del-sur", "City")
tugaya       = muncity("tugaya", "Tugaya", "lanao-del-sur")
balindong    = muncity("balindong", "Balindong", "lanao-del-sur")
wao          = muncity("wao", "Wao", "lanao-del-sur")
bacolod_kal  = muncity("bacolod-kalawi", "Bacolod-Kalawi", "lanao-del-sur")
butig        = muncity("butig", "Butig", "lanao-del-sur")

datu_odin    = muncity("datu-odin-sinsuat", "Datu Odin Sinsuat", "maguindanao-del-norte")
parang       = muncity("parang", "Parang", "maguindanao-del-norte")
sultan_kuda  = muncity("sultan-kudarat-mag", "Sultan Kudarat", "maguindanao-del-norte")
barira       = muncity("barira", "Barira", "maguindanao-del-norte")

buluan       = muncity("buluan-mag", "Buluan", "maguindanao-del-sur")
datu_piang   = muncity("datu-piang", "Datu Piang", "maguindanao-del-sur")
sultan_sabar = muncity("sultan-sa-barongis", "Sultan sa Barongis", "maguindanao-del-sur")
shariff_aguak = muncity("shariff-aguak", "Shariff Aguak", "maguindanao-del-sur")

bongao      = muncity("bongao", "Bongao", "tawi-tawi")
panglima    = muncity("panglima-sugala", "Panglima Sugala", "tawi-tawi")
sitangkai   = muncity("sitangkai", "Sitangkai", "tawi-tawi")
simunul     = muncity("simunul", "Simunul", "tawi-tawi")
sibutu      = muncity("sibutu", "Sibutu", "tawi-tawi")

cotabato    = muncity("cotabato-city-lgu", "Cotabato City", "cotabato-city", "City")

DRY = "1,2,3,4,5,6,11,12"
YEAR = "1,2,3,4,5,6,7,8,9,10,11,12"

ADVISORY_BARMM = ("Travel here needs current advice. Clear the trip with the municipal "
                  "or provincial government and the police before you go, and travel with "
                  "a local host rather than independently.")

# ============================================================== BASILAN =====

D("bulingan-falls", "Bulingan Falls, Lamitan",
  muncity=lamitan, province="basilan", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.6472, lon=122.1325,
  summary="A wide, cold waterfall in Lamitan's uplands, Basilan's best-known natural site and part of the city's Lami-Lamihan festival week.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="Weak signal at the falls", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-emerald-950 to-teal-700",
  traffic=90, ret=44, peak="6,7,8,9,10,11,12",
  story=(
      "Bulingan drops over a broad rock lip into a wide shallow basin in the hills above Lamitan, about seven kilometres from the city centre. It is the one site in Basilan that has always had visitors, and the city maintains the stair, the cottages and the picnic ground.",
      "Lamitan is the historic seat of the Yakan and was the stronghold of Datu Kalun in the nineteenth century. The Lami-Lamihan Festival each June brings the Yakan communities into the city in full dress, and Bulingan is part of the week.",
      "July to December for volume; June for Lami-Lamihan. Go in the morning and arrange the trip through the city tourism office."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), then fast craft to Isabela or Lamitan",
      "PHP 30 city entrance; PHP 150 - 250 cottage; habal-habal from Lamitan proper PHP 150 - 300 roundtrip.",
      "Cash only at the falls. GCash and ATMs in Lamitan and Isabela City."
  ),
  legs=[
      ("Fast craft, Zamboanga port to Lamitan or Isabela City", "1 - 1.5 hrs", "PHP 200 - 400", 200, 400),
      ("Habal-habal or van, Lamitan proper to Bulingan Falls", "20 - 30 mins", "PHP 150 - 300", 150, 300),
  ],
  rules=pack("waterfall", extra=[ADVISORY_COORDINATE, ADVISORY_BARMM]),
  phrases=say("yakan"),
  guides=[
      ("Lamitan City Tourism Office", "Falls access, Lami-Lamihan programme and escorts", "Lamitan City Hall, Basilan", 1),
  ])

D("lami-lamihan-lamitan", "Lami-Lamihan Festival, Lamitan",
  muncity=lamitan, province="basilan", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=6.6508, lon=122.1364,
  summary="Basilan's June festival, when Yakan communities come into Lamitan in full woven dress for the mounted procession and the agung ensembles.",
  fee_label="Free", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-rose-900 to-amber-800",
  traffic=70, ret=52, peak="6", festival=(6, "Lami-Lamihan Festival"),
  story=(
      "Lami-Lamihan is held in Lamitan in June and is the Yakan's own festival rather than a tourism invention -- the name is from the Yakan for a gathering or a merrymaking. Communities arrive from the interior barangays in full ceremonial dress, which for the Yakan means the finest handwoven textile in the Philippines.",
      "The programme runs to agung and kulintang ensembles, horse-mounted processions, traditional games, and competitions in Yakan dress and weaving. It is also the one week when the Basilan interior is comfortably and openly visitable.",
      "June, dates set each year by the city. Book accommodation in Lamitan or Isabela well ahead -- there is very little of it."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), then fast craft to Lamitan or Isabela City",
      "Free to attend. Lodging in Lamitan PHP 800 - 2,000; textiles sold directly by the weavers during festival week.",
      "Cash. GCash and ATMs in Lamitan and Isabela City."
  ),
  legs=[
      ("Fast craft, Zamboanga port to Lamitan or Isabela City", "1 - 1.5 hrs", "PHP 200 - 400", 200, 400),
      ("Tricycle around Lamitan during festival week", "10 - 20 mins", "PHP 15 - 60", 15, 60),
  ],
  rules=pack("heritage-town", "weaving", extra=[
      "Ask before photographing anyone in ceremonial dress. The textiles are family property and the wearer decides.",
      ADVISORY_BARMM,
  ]),
  phrases=say("yakan"),
  guides=[
      ("Lamitan City Tourism Office", "Festival schedule, seating and weaver introductions", "Lamitan City Hall, Basilan", 1),
  ])

D("basilan-yakan-weavers", "Yakan Weavers of Basilan",
  muncity=lamitan, province="basilan", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=6.6400, lon=122.1550,
  summary="The home ground of Yakan weaving, where seputangan and bunga sama are counted out thread by thread on backstrap looms in the upland barangays.",
  fee_label="Free (textiles direct)", fee_min=0,
  signal_label="Weak signal in the uplands", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-amber-900 to-rose-900",
  traffic=45, ret=38, peak=YEAR,
  story=(
      "Yakan weaving belongs to Basilan. The structures -- bunga sama, sinaluan, pinantupan and above all the seputangan headsquare -- are distinguished by how the threads interlock rather than by printed motif, and the seputangan is the most technically demanding textile made anywhere in the Philippines.",
      "Decades of conflict scattered many weaving families to Zamboanga City, but the upland barangays around Lamitan still weave, and a piece bought here goes directly to the household that made it. The weavers will show you the difference between hand-counted work and a machine imitation.",
      "Weekday mornings, arranged through the city tourism office so the weavers expect you."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), then fast craft to Lamitan",
      "No entrance. Textiles priced by the weaver; a full seputangan represents months of work. Small woven pieces from PHP 400.",
      "Cash only, and bring enough. Cash-out in Lamitan is limited."
  ),
  legs=[
      ("Fast craft, Zamboanga port to Lamitan", "1 - 1.5 hrs", "PHP 200 - 400", 200, 400),
      ("Habal-habal to the weaving barangay with a local escort", "20 - 40 mins", "PHP 150 - 350", 150, 350),
  ],
  rules=pack("weaving", "ancestral", extra=[
      "Never step over a loom or across stretched warp threads.",
      "Do not bargain a posted price down. These are hand-counted patterns.",
      ADVISORY_COORDINATE, ADVISORY_BARMM,
  ]),
  phrases=say("yakan"),
  guides=[
      ("Lamitan Yakan Weavers and City Tourism Office", "Weaver introductions, loom demonstrations and direct sales", "Lamitan City Hall, Basilan", 1),
  ])

D("maluso-bay-basilan", "Maluso Bay and the Basilan West Coast",
  muncity=maluso, province="basilan", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.5614, lon=121.8822,
  summary="The fishing bay on Basilan's western shore, with coral flats, stilt villages and a sardine fleet, facing the open Sulu Sea.",
  fee_label="PHP 50 Community Fee", fee_min=50,
  signal_label="4G Smart; patchy Globe", signal_good=True,
  difficulty="Moderate", duration="Full day", gradient="from-cyan-800 to-emerald-800",
  traffic=30, ret=32, peak=DRY,
  story=(
      "Maluso sits on the western coast of Basilan facing the open Sulu Sea, and its bay is one of the significant small-pelagic fishing grounds of the region -- the sardines canned in Zamboanga come substantially from water like this. Sama and Yakan stilt villages line the shore.",
      "There is no visitor economy here at all: a municipal wharf, a market when the boats land, reef flats that nobody dives, and communities that will receive a guest arranged through the municipality. It is listed because it exists and because the coast is genuinely beautiful.",
      "Dry season, and only with a local host. Confirm the road and the current advisory with the municipality on the day."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), then fast craft to Isabela City and the west coast road",
      "PHP 50 community fee; boat hire PHP 600 - 1,500; homestay PHP 400 - 800.",
      "Cash only. Withdraw in Isabela City; cash-out in Maluso is unreliable."
  ),
  legs=[
      ("Fast craft, Zamboanga port to Isabela City", "45 mins", "PHP 200 - 350", 200, 350),
      ("Escorted van, Isabela City to Maluso", "1.5 - 2 hrs", "PHP 600 - 1,200", 600, 1200),
  ],
  rules=pack("reef", "market", "island", extra=[
      ADVISORY_COORDINATE,
      ADVISORY_BARMM,
      "Do not travel the Basilan coast road without a local host and clearance. This is not a place to improvise.",
  ]),
  phrases=say("sinama"),
  guides=[
      ("Basilan Provincial Tourism Office", "Coast access, homestays and current advisories", "Provincial Capitol, Isabela City, Basilan", 1),
  ])

D("basilan-rubber-plantations", "Basilan Rubber and the Latex Trade",
  muncity=sumisip, province="basilan", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=6.5331, lon=121.9500,
  summary="The plantations that made Basilan the rubber province of the Philippines, where tapping starts before dawn and the latex is still sheeted by hand.",
  fee_label="PHP 100 Community Fee", fee_min=100,
  signal_label="Weak signal on the plantations", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-950 to-amber-900",
  traffic=25, ret=28, peak=YEAR,
  story=(
      "Basilan produces most of the Philippines' natural rubber, and the plantations across Sumisip, Tipo-Tipo and Lantawan are the backbone of the island's economy. Tapping begins around four in the morning when the latex runs best, and smallholders sheet and air-dry it themselves before selling to the consolidators.",
      "The industry has been through land disputes, conflict and price collapses, and the smallholder cooperatives are the part of it worth seeing. Basilan is also, quietly, the source of some very good coffee.",
      "Any month. Arrive before dawn for the tapping. This must go through the municipality and a cooperative -- do not turn up."
  ),
  logistics=(
      "Zamboanga International Airport (ZAM), then fast craft to Isabela City and the interior road",
      "PHP 100 community fee; cooperative visit by arrangement PHP 500 - 1,500 per group; rubber sheet and coffee sold directly.",
      "Cash only, small bills. Withdraw in Isabela City."
  ),
  legs=[
      ("Fast craft, Zamboanga port to Isabela City", "45 mins", "PHP 200 - 350", 200, 350),
      ("Escorted van, Isabela City to the Sumisip plantation barangays", "1 - 1.5 hrs", "PHP 800 - 1,500", 800, 1500),
  ],
  rules=pack("farm", "ancestral", extra=[
      ADVISORY_COORDINATE,
      ADVISORY_BARMM,
      "Do not travel into the Basilan interior without a local host and clearance. This is not a place to improvise.",
  ]),
  phrases=say("yakan"),
  guides=[
      ("Basilan Provincial Tourism and Rubber Cooperatives", "Plantation visits, cooperative introductions and clearances", "Provincial Capitol, Isabela City, Basilan", 1),
  ])

# ========================================================= LANAO DEL SUR =====

D("lake-lanao", "Lake Lanao",
  muncity=marawi, province="lanao-del-sur", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=7.8500, lon=124.2500,
  summary="The second largest and deepest lake in the Philippines, an ancient tectonic lake at 700 metres that is the centre of the Maranao world.",
  fee_label="Free", fee_min=0,
  signal_label="4G Smart and Globe around Marawi", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-slate-800 to-cyan-900",
  traffic=240, ret=40, peak=DRY,
  story=(
      "Lake Lanao fills a tectonic basin at about 700 metres above sea level, some 340 square kilometres across and over 100 metres deep -- one of only around twenty ancient lakes on earth. It drains through the Agus river system, which generates a large share of Mindanao's electricity.",
      "The Maranao are named for it: people of the lake. Their towns ring the shore, the darangen epic is set around it, and the torogan houses and brass casting of the lake towns are the region's great art traditions. The lake is also under real pressure -- the endemic cyprinid fishes are mostly gone and the water hyacinth is winning.",
      "Dry season. Marawi and the lake towns are visitable but need a local host and current advice; arrange through the provincial government."
  ),
  logistics=(
      "Laguindingan Airport (CGY) via Iligan, or Cagayan de Oro overland",
      "No entrance fee at the lake. Boat hire on the shore PHP 500 - 1,500; local guide PHP 800 - 1,500 for the day.",
      "Cash. ATMs in Marawi and Iligan; GCash patchy around the lake towns."
  ),
  legs=[
      ("Flight to Laguindingan Airport (CGY), then van to Iligan", "1.5 - 2 hrs", "PHP 250 - 400", 250, 400),
      ("Van, Iligan to Marawi City and the lake shore", "1.5 - 2 hrs", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("lake", "mosque", extra=[
      ADVISORY_COORDINATE,
      ADVISORY_BARMM,
      "Dress modestly throughout the lake towns -- covered shoulders and knees, and a headscarf for women in and near the mosques.",
  ]),
  phrases=say("maranao"),
  guides=[
      ("Lanao del Sur Provincial Tourism Office", "Local hosts, lake boat arrangements and current advisories", "Provincial Capitol, Marawi City, Lanao del Sur", 1),
  ])

D("marawi-city", "Marawi City and the Ground Zero Rebuild",
  muncity=marawi, province="lanao-del-sur", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=8.0000, lon=124.2928,
  summary="The Islamic City of Marawi, where the 2017 siege flattened the old commercial core and the rebuilding is still unfinished.",
  fee_label="Free (escort required)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-stone-900 to-emerald-950",
  traffic=110, ret=26, peak=DRY,
  story=(
      "Marawi is the only city in the Philippines officially titled Islamic, the seat of Lanao del Sur and the home of Mindanao State University. From May to October 2017 it was the site of the longest urban battle in modern Philippine history; the fighting destroyed the dense old commercial core on the lakeshore, now called Ground Zero or the Most Affected Area, and displaced the entire population.",
      "Rebuilding has been slow and contested, and many families are still not back on their own lots. Visiting is possible and the city wants it to be -- but as a city, with a host, not as disaster tourism. The grand mosque, the university, the lakeshore and the brass and textile trade are what there is to see.",
      "Dry season, with an escort and an introduction arranged in advance through the provincial government."
  ),
  logistics=(
      "Laguindingan Airport (CGY), then Iligan and the Marawi road",
      "No fees. Local escort and guide PHP 1,000 - 2,000 for the day through the provincial tourism office; lodging in Marawi is limited, Iligan is the usual base.",
      "Cash. ATMs in Marawi; card acceptance is minimal."
  ),
  legs=[
      ("Flight to Laguindingan Airport (CGY), then van to Iligan", "1.5 - 2 hrs", "PHP 250 - 400", 250, 400),
      ("Van or escorted vehicle, Iligan to Marawi City", "1.5 - 2 hrs", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("heritage-town", "mosque", "wartime", extra=[
      "Ground Zero is where people lost their homes and their families. Do not take souvenir photographs in the ruins, and do not photograph residents without asking.",
      ADVISORY_COORDINATE,
      ADVISORY_BARMM,
  ]),
  phrases=say("maranao"),
  guides=[
      ("Lanao del Sur Provincial Tourism Office", "Escorts, city introductions and advisories", "Provincial Capitol, Marawi City, Lanao del Sur", 1),
  ])

D("tugaya-brassware", "Tugaya Brass and Okir Carving",
  muncity=tugaya, province="lanao-del-sur", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=7.8606, lon=124.1197,
  summary="The lakeside town where almost every household works brass, wood or textile, and where Maranao okir carving and the kulintang gongs are still made by hand.",
  fee_label="PHP 100 Community Fee", fee_min=100,
  signal_label="4G Smart; patchy Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-amber-900 to-emerald-950",
  traffic=55, ret=40, peak=DRY,
  story=(
      "Tugaya on the western shore of Lake Lanao is the craft town of the Maranao: lost-wax brass casting, gong and kulintang making, okir woodcarving, and weaving, practised in nearly every household. It has been declared a cultural heritage town for exactly this reason.",
      "Okir is the Maranao curvilinear ornament -- the sarimanok bird, the naga serpent, the pako rabong fern frond -- and Tugaya is where it is still cut properly. The brass gandingan and agung sets that supply ensembles across Mindanao are cast here.",
      "Dry season, arranged ahead through the municipality so the foundries and workshops are running."
  ),
  logistics=(
      "Laguindingan Airport (CGY), then Iligan, Marawi and the lake road",
      "PHP 100 community fee; workshop demonstrations by arrangement; brass, gongs and carving sold directly, with real prices -- a full agung is substantial.",
      "Cash only, and bring enough. ATMs in Marawi."
  ),
  legs=[
      ("Van, Iligan to Marawi City", "1.5 - 2 hrs", "PHP 150 - 250", 150, 250),
      ("Van or jeep around the lake to Tugaya", "1 - 1.5 hrs", "PHP 100 - 200", 100, 200),
  ],
  rules=pack("ancestral", "weaving", "heritage-town", extra=[
      "The foundries pour molten brass. Stand where the caster tells you and keep children back.",
      "Buy from the maker. A cast gong is weeks of work and it is priced that way.",
      ADVISORY_COORDINATE, ADVISORY_BARMM,
  ]),
  phrases=say("maranao"),
  guides=[
      ("Tugaya Municipal Tourism and Crafts Association", "Foundry and workshop visits, direct sales", "Tugaya Municipal Hall, Lanao del Sur", 1),
  ])

D("torogan-houses-lanao", "The Torogan Houses of the Lanao Lakeshore",
  muncity=bacolod_kal, province="lanao-del-sur", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=7.8867, lon=124.0575,
  summary="The great carved ancestral houses of the Maranao datu, with their flared panolong beams, of which only a handful still stand.",
  fee_label="PHP 100 Entrance", fee_min=100,
  signal_label="Weak signal", signal_good=False,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-amber-900 to-stone-900",
  traffic=40, ret=28, peak=DRY,
  story=(
      "A torogan is the ancestral house of a Maranao datu -- a single great raised hall on massive tree-trunk posts, its facade carried outward on panolong beams carved with okir naga and pako rabong. It was a residence, a court and a statement of rank, and building one required the whole community.",
      "Fewer than a dozen survive around Lake Lanao, the best known being the Kawayan Torogan in Bacolod-Kalawi, declared a National Cultural Treasure. They are privately owned by the descendant families and their upkeep is a continuing struggle.",
      "Dry season. Access depends entirely on the owning family; arrange through the provincial tourism office."
  ),
  logistics=(
      "Laguindingan Airport (CGY), then Iligan, Marawi and the lake road",
      "PHP 100 entrance or a donation to the owning family; local guide PHP 500 - 1,000.",
      "Cash only, small bills. ATMs in Marawi."
  ),
  legs=[
      ("Van, Iligan to Marawi City", "1.5 - 2 hrs", "PHP 150 - 250", 150, 250),
      ("Van or jeep around the lake to Bacolod-Kalawi", "1 - 1.5 hrs", "PHP 100 - 200", 100, 200),
  ],
  rules=pack("heritage-town", "ancestral", extra=[
      "A torogan is a family's ancestral house, not a museum. Ask the family before entering, photographing, or stepping onto the floor.",
      ADVISORY_COORDINATE, ADVISORY_BARMM,
  ]),
  phrases=say("maranao"),
  guides=[
      ("Lanao del Sur Provincial Tourism Office", "Family introductions and torogan access", "Provincial Capitol, Marawi City, Lanao del Sur", 1),
  ])

D("balindong-malong-weaving", "Balindong Malong and Langkit Weaving",
  muncity=balindong, province="lanao-del-sur", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=7.8408, lon=124.1931,
  summary="A lake town where the Maranao malong landap and its woven langkit bands are still made on the loom rather than printed.",
  fee_label="PHP 100 Community Fee", fee_min=100,
  signal_label="Weak signal", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-rose-900 to-emerald-950",
  traffic=35, ret=34, peak=DRY,
  story=(
      "The malong is the Maranao tube garment, and the malong landap is its formal form: panels joined by langkit, narrow woven bands carrying okir motifs in contrasting colour. The langkit is the difficult part and it is woven separately, strip by strip.",
      "Balindong on the lake's western shore is one of the towns where this is still done on backstrap and pedal looms, against a market now mostly filled by printed imitations. The weavers can show you in ten seconds why the difference matters.",
      "Dry season, arranged ahead through the municipality."
  ),
  logistics=(
      "Laguindingan Airport (CGY), then Iligan, Marawi and the lake road",
      "PHP 100 community fee; a woven malong landap is priced in thousands and worth it; langkit bands sold separately.",
      "Cash only. ATMs in Marawi."
  ),
  legs=[
      ("Van, Iligan to Marawi City", "1.5 - 2 hrs", "PHP 150 - 250", 150, 250),
      ("Van or jeep around the lake to Balindong", "45 - 75 mins", "PHP 80 - 180", 80, 180),
  ],
  rules=pack("weaving", "ancestral", extra=[
      "Never step over a loom or across stretched warp threads.",
      ADVISORY_COORDINATE, ADVISORY_BARMM,
  ]),
  phrases=say("maranao"),
  guides=[
      ("Balindong Weavers and Municipal Tourism Desk", "Loom visits and direct malong sales", "Balindong Municipal Hall, Lanao del Sur", 1),
  ])

D("wao-highlands", "Wao Highlands and the Vegetable Terraces",
  muncity=wao, province="lanao-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.6797, lon=124.7161,
  summary="An upland farming town on the Bukidnon border, cool and green, the quiet corner of Lanao del Sur with a mixed Maranao, Cebuano and Ilonggo population.",
  fee_label="Free", fee_min=0,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-lime-900 to-emerald-800",
  traffic=30, ret=36, peak=DRY,
  story=(
      "Wao sits at around 500 to 800 metres on the eastern edge of Lanao del Sur, against Bukidnon, and is a resettlement town from the 1960s -- Maranao, Cebuano, Ilonggo and Higaonon farming alongside each other. The climate grows vegetables, coffee and rubber.",
      "It is geographically cut off from the rest of the province and reached more easily from Bukidnon than from Marawi, which is partly why it has stayed quiet. The highland farms and the weekly market are the reason to come.",
      "Dry season. Approach from Valencia or Kibawe in Bukidnon rather than across the province."
  ),
  logistics=(
      "Laguindingan Airport (CGY) or Cagayan de Oro, then Bukidnon and the Wao road",
      "No fees. Farm visits by arrangement; homestay PHP 500 - 900; vegetables and coffee at the town market.",
      "Cash. ATMs and GCash in Wao poblacion."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Valencia or Kibawe, Bukidnon", "3 - 4 hrs", "PHP 250 - 400", 250, 400),
      ("Van or jeep, Bukidnon to Wao", "1.5 - 2 hrs", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("farm", "market", extra=[ADVISORY_BARMM]),
  phrases=say("maranao"),
  guides=[
      ("Wao Municipal Tourism Desk", "Farm visits, homestays and road conditions", "Wao Municipal Hall, Lanao del Sur", 1),
  ])

D("butig-uplands", "Butig and the Southern Lanao Uplands",
  muncity=butig, province="lanao-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.7042, lon=124.2886,
  summary="Mountain country south of Lake Lanao, with waterfalls and forest, and a hard recent history that still governs when it can be visited.",
  fee_label="Free (escort required)", fee_min=0,
  signal_label="No signal in the uplands", signal_good=False,
  difficulty="Strenuous", duration="Full day", gradient="from-green-950 to-stone-900",
  traffic=12, ret=14, peak=DRY,
  story=(
      "Butig lies in the mountains south of Lake Lanao -- steep forested country with waterfalls, cold rivers and Maranao farming barangays on the slopes. The range is the watershed for much of the southern lake basin.",
      "Butig saw heavy fighting in 2016 and in the years around the Marawi siege, and parts of the municipality were cleared and rebuilt. It is listed here because it exists and the uplands are genuinely fine, not because it is ready for visitors: nothing here should be attempted without the municipality, the province and the security forces all in the loop.",
      "Dry season only, and only if the municipality says yes. Ask first and accept the answer."
  ),
  logistics=(
      "Laguindingan Airport (CGY), then Iligan, Marawi and the southern lake road",
      "No fees. Escort and guides arranged through the provincial government; expect PHP 1,500 - 3,000 for the day.",
      "Cash only. Withdraw in Marawi or Iligan."
  ),
  legs=[
      ("Van, Iligan to Marawi City", "1.5 - 2 hrs", "PHP 150 - 250", 150, 250),
      ("Escorted vehicle, Marawi to Butig", "2 - 3 hrs", "PHP 1,500 - 3,000 per day", 1500, 3000),
  ],
  rules=pack("mountain", "waterfall", "ancestral", extra=[
      ADVISORY_COORDINATE,
      ADVISORY_BARMM,
      "Do not go without clearance from the municipality, the province and the security forces. If any of them says no, that is the answer.",
  ]),
  phrases=say("maranao"),
  guides=[
      ("Lanao del Sur Provincial Tourism Office", "Clearances, escorts and upland guides", "Provincial Capitol, Marawi City, Lanao del Sur", 1),
  ])

# ================================================= MAGUINDANAO DEL NORTE =====

D("pink-mosque-datu-saudi", "Masjid Dimaukom, the Pink Mosque",
  muncity=datu_odin, province="maguindanao-del-norte", region=R,
  tier="Hidden Gem", category="Faith & Pilgrimage",
  lat=7.0300, lon=124.4200,
  summary="A mosque painted entirely pink, built by Muslim and Christian labour together as a deliberate statement about peace in central Mindanao.",
  fee_label="Free (donation)", fee_min=0,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-rose-800 to-emerald-950",
  traffic=130, ret=42, peak=YEAR,
  story=(
      "Masjid Dimaukom was completed in 2014 and painted pink at the instruction of the mayor who built it, a colour chosen to stand for peace. Muslim and Christian workers built it side by side, which in central Maguindanao at that moment was the entire point.",
      "It became unexpectedly well known and is now the one site in the Maguindanao interior that outside visitors reliably reach. It remains a working village mosque with a madrasah attached.",
      "Outside the five daily prayers; mid-morning or mid-afternoon. Not on Friday. Confirm the route with the LGU on the day."
  ),
  logistics=(
      "Awang / Cotabato Airport (CBO), then the inland highway",
      "Free with a donation box. Headscarves available at the entrance. Local guide PHP 500 - 1,000.",
      "Cash only. Withdraw in Cotabato City."
  ),
  legs=[
      ("Flight to Awang / Cotabato Airport (CBO)", "Varies", "Varies by carrier", 0, 0),
      ("Van or escorted vehicle, Cotabato City inland to the mosque", "1 - 1.5 hrs", "PHP 400 - 1,000", 400, 1000),
  ],
  rules=pack("mosque", extra=[ADVISORY_COORDINATE, ADVISORY_BARMM]),
  phrases=say("maguindanaon"),
  guides=[
      ("Maguindanao del Norte Provincial Tourism Office", "Route confirmation, escorts and mosque orientation", "Provincial Capitol, Datu Odin Sinsuat, Maguindanao del Norte", 1),
  ])

D("timako-hill-parang", "Timako Hill and the Illana Bay Coast, Parang",
  muncity=parang, province="maguindanao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.3747, lon=124.2706,
  summary="A hill above Parang with the whole of Illana Bay below it, and a coast of grey-sand coves on the way up from Cotabato.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Moderate", duration="Half day", gradient="from-cyan-900 to-emerald-900",
  traffic=45, ret=40, peak=DRY,
  story=(
      "Timako Hill rises behind Parang on the Illana Bay coast north of Cotabato City, and the climb takes about an hour to a view across the whole bay to the Zamboanga peninsula. Parang itself is an old port town and was the Spanish and American approach to the Maguindanao interior.",
      "The coast road from Cotabato runs past small coves and fishing barangays, and the bay is a working fishery. There is almost no visitor infrastructure -- a barangay gate, a path, and the view.",
      "Dry season, early morning before the heat. Confirm the road with the LGU."
  ),
  logistics=(
      "Awang / Cotabato Airport (CBO), then the coast road north to Parang",
      "PHP 30 barangay fee; local guide PHP 300 - 600; habal-habal to the trailhead PHP 100 - 200.",
      "Cash only. ATMs in Cotabato City and Parang poblacion."
  ),
  legs=[
      ("Van or jeep, Cotabato City to Parang", "1 - 1.5 hrs", "PHP 100 - 180", 100, 180),
      ("Habal-habal to the trailhead, then climb", "15 mins + 1 hr", "PHP 100 - 200", 100, 200),
  ],
  rules=pack("mountain", "reef", extra=[ADVISORY_COORDINATE, ADVISORY_BARMM]),
  phrases=say("maguindanaon"),
  guides=[
      ("Parang Municipal Tourism Desk", "Trail access, guides and coast road conditions", "Parang Municipal Hall, Maguindanao del Norte", 1),
  ])

D("barira-upland-falls", "Barira Falls and the Northern Maguindanao Uplands",
  muncity=barira, province="maguindanao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.4292, lon=124.2306,
  summary="Waterfalls and cold rivers in the hills where Maguindanao meets Lanao del Sur, in a municipality that almost nobody visits.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="No signal in the uplands", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-950 to-teal-800",
  traffic=20, ret=26, peak="6,7,8,9,10,11,12",
  story=(
      "Barira sits in the hills at the northern edge of Maguindanao del Norte against the Lanao border, and the streams coming off that upland make a series of falls and swimming pools used by the barangays. It is Iranun and Maranao country.",
      "Nothing here is developed. What exists is a gate, a path and the river, and the point of listing it is that the interior of this province has real landscape no visitor circuit has ever touched.",
      "July to December for water. Arrange through the municipality and go with a local."
  ),
  logistics=(
      "Awang / Cotabato Airport (CBO), then the inland road north to Barira",
      "PHP 30 barangay fee; local guide PHP 300 - 600; no facilities.",
      "Cash only, small bills. Withdraw in Cotabato City."
  ),
  legs=[
      ("Van or jeep, Cotabato City to Barira", "1.5 - 2 hrs", "PHP 150 - 250", 150, 250),
      ("Habal-habal and walk to the falls", "20 mins + 30 mins", "PHP 120 - 250", 120, 250),
  ],
  rules=pack("waterfall", "ancestral", extra=[ADVISORY_COORDINATE, ADVISORY_BARMM]),
  phrases=say("maguindanaon"),
  guides=[
      ("Barira Municipal Tourism Desk", "Falls access, local guides and advisories", "Barira Municipal Hall, Maguindanao del Norte", 1),
  ])

D("sultan-kudarat-coast-mag", "Sultan Kudarat Coast and the Iranun Boatbuilders",
  muncity=sultan_kuda, province="maguindanao-del-norte", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=7.2050, lon=124.2300,
  summary="The Illana Bay shore of the municipality named for the great sultan, where Iranun families still build wooden boats on the beach.",
  fee_label="PHP 50 Community Fee", fee_min=50,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-cyan-900 to-amber-900",
  traffic=25, ret=30, peak=DRY,
  story=(
      "The municipality carries the name of Sultan Muhammad Dipatuan Kudarat, who ruled the Maguindanao sultanate from the 1620s to the 1670s and held off the Spanish for half a century from the Pulangi river basin -- the most formidable opponent Spain met in these islands.",
      "The coast here is Iranun, the seafaring people of Illana Bay, and wooden boats are still shaped on the sand by eye without plans. The bay's name itself comes from them.",
      "Dry season mornings, arranged through the municipality so a boatbuilder is working."
  ),
  logistics=(
      "Awang / Cotabato Airport (CBO), then the coast road",
      "PHP 50 community fee; boatyard visit by arrangement; boat hire in the bay PHP 600 - 1,200.",
      "Cash only. ATMs in Cotabato City."
  ),
  legs=[
      ("Van or jeep, Cotabato City to Sultan Kudarat, Maguindanao", "45 - 70 mins", "PHP 80 - 150", 80, 150),
      ("Tricycle to the coastal barangay boatyards", "15 mins", "PHP 40 - 90", 40, 90),
  ],
  rules=pack("heritage-town", "reef", "ancestral", extra=[ADVISORY_COORDINATE, ADVISORY_BARMM]),
  phrases=say("maguindanaon"),
  guides=[
      ("Sultan Kudarat Municipal Tourism Desk", "Boatyard introductions and bay trips", "Sultan Kudarat Municipal Hall, Maguindanao del Norte", 1),
  ])

# ================================================== MAGUINDANAO DEL SUR =====

D("liguasan-marsh", "Liguasan Marsh",
  muncity=datu_piang, province="maguindanao-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.9500, lon=124.5000,
  summary="The great inland wetland of the Pulangi basin, 220,000 hectares of water, reed and floating field, and the richest waterbird ground in Mindanao.",
  fee_label="PHP 100 + boat", fee_min=100,
  signal_label="Weak signal on the marsh", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-emerald-950 to-amber-900",
  traffic=35, ret=30, peak=DRY,
  story=(
      "Liguasan Marsh fills the lower Pulangi basin across Maguindanao, Sultan Kudarat and Cotabato -- a vast complex of permanent and seasonal wetland, reed beds, lakes and channels covering roughly 220,000 hectares. It is the largest freshwater marsh in Mindanao and holds the country's biggest remaining Philippine duck population.",
      "It is also a working landscape: Maguindanaon and Iranun communities fish it, farm its margins, and move by boat. There is natural gas under it, which has made it politically complicated for decades, and the Bangsamoro government is still working out what its protection looks like.",
      "Dry season, early morning for birds. This must be arranged through the municipality and a local boatman; do not improvise a trip into the marsh."
  ),
  logistics=(
      "Awang / Cotabato Airport (CBO), then the Pulangi road inland",
      "PHP 100 community fee; boat with boatman PHP 800 - 1,800 for the morning; guide PHP 500 - 1,000.",
      "Cash only, small bills. Withdraw in Cotabato City."
  ),
  legs=[
      ("Van, Cotabato City to Datu Piang", "1.5 - 2 hrs", "PHP 150 - 250", 150, 250),
      ("Local boat into the marsh channels with a boatman", "3 - 4 hrs", "PHP 800 - 1,800", 800, 1800),
  ],
  rules=pack("marsh", "sanctuary", extra=[
      "Do not buy wild duck, eggs or any marsh wildlife. The duck population here is nationally important.",
      ADVISORY_COORDINATE, ADVISORY_BARMM,
  ]),
  phrases=say("maguindanaon"),
  guides=[
      ("Datu Piang Municipal Tourism and Marsh Boatmen", "Marsh boat trips, bird guiding and community clearance", "Datu Piang Municipal Hall, Maguindanao del Sur", 1),
  ])

D("inaul-weaving-buluan", "Inaul Weaving of Maguindanao",
  muncity=buluan, province="maguindanao-del-sur", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=6.7222, lon=124.7944,
  summary="The handwoven Maguindanaon malong, inaul, in deep reds and golds on pedal looms, with a provincial festival in February built entirely around it.",
  fee_label="PHP 100 Community Fee", fee_min=100,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-rose-900 to-amber-800",
  traffic=50, ret=44, peak=YEAR, festival=(2, "Inaul Festival"),
  story=(
      "Inaul means woven in Maguindanaon, and it is the province's malong -- cotton and silk in deep red, maroon, gold and green, with the colour historically marking rank and the cloth worn by both men and women. The weaving is done on a pedal loom, and a single malong takes weeks.",
      "The craft nearly disappeared and has been deliberately revived; the provincial Inaul Festival each February exists to give the weavers a market. Buluan, Datu Paglas and the towns around the lake are where the looms are.",
      "February for the festival; any month for the looms, arranged through the municipality."
  ),
  logistics=(
      "Awang / Cotabato Airport (CBO), or General Santos (GES) via Tacurong",
      "PHP 100 community fee; a full inaul malong runs PHP 2,500 - 8,000 depending on silk content and pattern; table pieces much less.",
      "Cash. GCash accepted by some cooperatives; ATMs in Buluan and Tacurong."
  ),
  legs=[
      ("Van, Cotabato City or Tacurong to Buluan", "2 - 3 hrs", "PHP 180 - 300", 180, 300),
      ("Tricycle to the weaving barangay", "15 mins", "PHP 40 - 90", 40, 90),
  ],
  rules=pack("weaving", extra=[
      "Never step over a loom or across stretched warp threads.",
      "Buy from the cooperative or the weaver. The printed malong in the market is not inaul and the weavers will tell you so.",
      ADVISORY_BARMM,
  ]),
  phrases=say("maguindanaon"),
  guides=[
      ("Maguindanao del Sur Inaul Weavers Cooperative", "Loom demonstrations and direct inaul sales", "Buluan Municipal Hall, Maguindanao del Sur", 1),
  ])

D("lake-buluan-maguindanao", "Lake Buluan, Maguindanao Shore",
  muncity=buluan, province="maguindanao-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.7000, lon=124.8300,
  summary="The Maguindanao side of the lake shared with Sultan Kudarat, worked by fish pens and a dawn landing that sells the night's catch.",
  fee_label="PHP 30 + boat", fee_min=30,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-cyan-900 to-emerald-800",
  traffic=40, ret=48, peak=DRY,
  story=(
      "Lake Buluan straddles Maguindanao del Sur and Sultan Kudarat and drains into the Liguasan complex. It is a shallow productive lake with fish pens, tilapia and mudfish, and a landing where the catch comes in before dawn.",
      "The Maguindanao shore at Buluan is quieter than the Sultan Kudarat side, and boats will take you out among the pens. The lake and the marsh are one system, which is why what happens here matters downstream.",
      "Dry season. Be at the landing by 5:30 AM for the catch and the market."
  ),
  logistics=(
      "Awang / Cotabato Airport (CBO), or General Santos (GES) via Tacurong",
      "PHP 30 barangay fee; boat PHP 500 - 1,000 for the morning; fish bought at landing prices.",
      "Cash. ATMs in Buluan and Tacurong."
  ),
  legs=[
      ("Van, Cotabato City or Tacurong to Buluan", "2 - 3 hrs", "PHP 180 - 300", 180, 300),
      ("Tricycle to the lake landing, then a boat among the pens", "15 mins + 1 hr", "PHP 500 - 1,000", 500, 1000),
  ],
  rules=pack("lake", "market", extra=[ADVISORY_BARMM]),
  phrases=say("maguindanaon"),
  guides=[
      ("Buluan Lake Fisherfolk Association", "Landing visits, boats and fish pen tours", "Buluan Municipal Hall, Maguindanao del Sur", 1),
  ])

D("pulangi-river-maguindanao", "The Pulangi River and the Maguindanao Sultanate Country",
  muncity=sultan_sabar, province="maguindanao-del-sur", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=6.8700, lon=124.6200,
  summary="The river the Maguindanao sultanate was built on, still the road through the interior, travelled by narrow motor boats between riverside towns.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="Weak signal along the river", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-emerald-950 to-amber-900",
  traffic=20, ret=24, peak=DRY,
  story=(
      "The Rio Grande de Mindanao -- the Pulangi -- is the longest river in Mindanao and the artery of the Maguindanao sultanate, which from the sixteenth century governed the basin and the coast from Cotabato. Sultan Kudarat's power rested on controlling this water.",
      "It is still how much of the interior moves: narrow motorised boats running between riverside barangays where there is no usable road. Travelling a stretch of it with a local boatman is the most direct way to understand how this region is actually organised.",
      "Dry season. Arrange through the municipality; river levels and security both decide whether a trip happens."
  ),
  logistics=(
      "Awang / Cotabato Airport (CBO), then the Pulangi road inland",
      "PHP 50 community fee; boat with boatman PHP 1,000 - 2,000 for a day stretch; guide PHP 500 - 1,000.",
      "Cash only, small bills. Withdraw in Cotabato City."
  ),
  legs=[
      ("Van, Cotabato City to a Pulangi riverside town", "1.5 - 2.5 hrs", "PHP 150 - 280", 150, 280),
      ("Motor boat along the river with a local boatman", "3 - 5 hrs", "PHP 1,000 - 2,000", 1000, 2000),
  ],
  rules=pack("heritage-town", "marsh", "ancestral", extra=[
      "Wear the life vest the boatman gives you. The Pulangi runs fast and deep in places.",
      ADVISORY_COORDINATE, ADVISORY_BARMM,
  ]),
  phrases=say("maguindanaon"),
  guides=[
      ("Maguindanao del Sur Provincial Tourism Office", "River boat arrangement, guides and clearances", "Provincial Capitol, Buluan, Maguindanao del Sur", 1),
  ])

D("shariff-aguak-heritage", "Shariff Aguak and the Shariff Kabunsuan Legacy",
  muncity=shariff_aguak, province="maguindanao-del-sur", region=R,
  tier="Hidden Gem", category="Faith & Pilgrimage",
  lat=6.8639, lon=124.4425,
  summary="The old provincial seat, named for the lineage of the missionary who brought Islam to mainland Mindanao, with the mosques and royal houses that followed.",
  fee_label="Free (escort required)", fee_min=0,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-amber-900 to-emerald-950",
  traffic=18, ret=20, peak=YEAR,
  story=(
      "Shariff Aguak -- formerly Maganoy -- takes its name from the lineage of Shariff Mohammed Kabungsuwan, the Johore-born missionary who arrived at the mouth of the Pulangi around 1515 and from whom the Maguindanao sultanate traced its descent. Islam reached mainland Mindanao through this river.",
      "The town was the provincial capital until the province split in 2022 and carries the mosques, madrasah and datu houses of that history. It also carries the memory of the 2009 Maguindanao massacre, which happened on the road out of here, and that is part of what any honest visit acknowledges.",
      "Weekday mornings, with an escort and an introduction through the provincial government."
  ),
  logistics=(
      "Awang / Cotabato Airport (CBO), then the inland highway",
      "No fees. Escort and local guide PHP 800 - 1,500 for the day through the provincial tourism office.",
      "Cash only. Withdraw in Cotabato City."
  ),
  legs=[
      ("Flight to Awang / Cotabato Airport (CBO)", "Varies", "Varies by carrier", 0, 0),
      ("Escorted van, Cotabato City to Shariff Aguak", "1.5 - 2 hrs", "PHP 800 - 1,500 per day", 800, 1500),
  ],
  rules=pack("mosque", "heritage-town", extra=[
      ADVISORY_COORDINATE,
      ADVISORY_BARMM,
      "Do not raise the 2009 massacre with strangers or photograph the Ampatuan road site. Follow your host entirely.",
  ]),
  phrases=say("maguindanaon"),
  guides=[
      ("Maguindanao del Sur Provincial Tourism Office", "Escorts, introductions and historical interpretation", "Provincial Capitol, Buluan, Maguindanao del Sur", 1),
  ])

# ============================================================ TAWI-TAWI =====

D("bud-bongao", "Bud Bongao",
  muncity=bongao, province="tawi-tawi", region=R,
  tier="Famous Icon", category="Faith & Pilgrimage",
  lat=5.0392, lon=119.7731,
  summary="The sacred mountain of Tawi-Tawi, climbed by Muslims and Christians alike, with macaques on the trail and the whole archipelago from the top.",
  fee_label="Free (guide PHP 300)", fee_min=0,
  signal_label="4G Smart; no signal near the summit", signal_good=True,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-900 to-cyan-800",
  traffic=180, ret=62, peak=YEAR,
  story=(
      "Bud Bongao rises 314 metres straight out of the sea beside Bongao town and is the holy mountain of Tawi-Tawi. Near the summit are the tampat, the graves of early Islamic missionaries, and pilgrims -- Sama, Tausug, and Christians too -- climb to pray there.",
      "Long-tailed macaques line the trail and are fed bananas by climbers as part of the custom. The view from the top takes in Bongao, Sanga-Sanga, Simunul where the first mosque in the Philippines was built in 1380, and on a clear day the chain running south towards Sabah.",
      "Early morning, any month. Buy bananas at the foot of the trail; the macaques expect them."
  ),
  logistics=(
      "Sanga-Sanga Airport (TWT), Bongao -- flights via Zamboanga",
      "No entrance fee. Local guide PHP 300 - 500; bananas PHP 50 at the trailhead; tricycle to the trailhead PHP 50 - 100.",
      "Cash. ATMs and GCash in Bongao poblacion."
  ),
  legs=[
      ("Flight, Zamboanga to Sanga-Sanga Airport (TWT), Bongao", "1 hr", "Varies by carrier", 0, 0),
      ("Tricycle to the Bud Bongao trailhead", "10 - 15 mins", "PHP 50 - 100", 50, 100),
      ("Climb to the tampat and the summit", "1.5 - 2 hrs up", "Guide PHP 300 - 500", 300, 500),
  ],
  rules=pack("mountain", "mosque", extra=[
      "The tampat near the summit are graves and a place of prayer. Lower your voice, do not sit on them, and ask before photographing anyone praying.",
      "Feed the macaques only the bananas sold at the trailhead, and do not hold food above your head or tease them.",
      "Dress modestly for the climb -- covered shoulders and knees. This is a pilgrimage, not a hike.",
  ]),
  phrases=say("sinama"),
  guides=[
      ("Bud Bongao Trail Guides Association", "Pilgrimage guiding, tampat etiquette and trail safety", "Bongao Municipal Tourism Office, Tawi-Tawi", 1),
  ])

D("sheik-karimul-makhdum-mosque", "Sheik Karimul Makhdum Mosque, Simunul",
  muncity=simunul, province="tawi-tawi", region=R,
  tier="Famous Icon", category="Faith & Pilgrimage",
  lat=4.8653, lon=119.8286,
  summary="The site of the first mosque in the Philippines, founded in 1380, with four of its original hardwood pillars still standing.",
  fee_label="Free (donation)", fee_min=0,
  signal_label="4G Smart on Simunul", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-amber-900 to-emerald-950",
  traffic=120, ret=36, peak=YEAR,
  story=(
      "In 1380 the Arab missionary Sheik Karimul Makhdum reached Simunul island and built a mosque there -- the first in the Philippines, 141 years before Magellan arrived in Cebu. Four of its original ipil hardwood pillars survive in the present structure, which has been rebuilt around them.",
      "The mosque is a declared National Historical Landmark and the Makhdum's grave is on the island. Simunul is Sama, reached by pumpboat from Bongao, and the mosque is the single most historically consequential building in Muslim Mindanao.",
      "Outside the five daily prayers, not on Friday. Boats from Bongao run in the morning; check the return time before you go."
  ),
  logistics=(
      "Sanga-Sanga Airport (TWT), Bongao, then pumpboat to Simunul",
      "Free with a donation box. Headscarves available. Pumpboat Bongao to Simunul PHP 150 - 250 each way, or PHP 2,500 - 4,000 to charter.",
      "Cash only on Simunul. Withdraw in Bongao."
  ),
  legs=[
      ("Flight, Zamboanga to Sanga-Sanga Airport (TWT), Bongao", "1 hr", "Varies by carrier", 0, 0),
      ("Pumpboat, Bongao to Simunul island", "1 - 1.5 hrs", "PHP 150 - 250", 150, 250),
      ("Tricycle on Simunul to the mosque", "15 mins", "PHP 40 - 80", 40, 80),
  ],
  rules=pack("mosque", "heritage-town", extra=[
      "The four original pillars are 1380 hardwood. Do not touch, lean on or carve them.",
      "Remove shoes before the prayer hall; women cover hair, shoulders and knees.",
      "Confirm your return boat before leaving Bongao. Crossings stop in bad weather.",
  ]),
  phrases=say("sinama"),
  guides=[
      ("Simunul Mosque Caretakers and Municipal Tourism", "Mosque history, pillar interpretation and prayer times", "Simunul Municipal Hall, Tawi-Tawi", 1),
  ])

D("sitangkai-stilt-town", "Sitangkai, the Village on Stilts",
  muncity=sitangkai, province="tawi-tawi", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=4.6667, lon=119.3889,
  summary="A whole town built on stilts over a coral reef at the southern end of the Philippines, where the streets are water and every house has a boat.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="4G Smart; patchy", signal_good=True,
  difficulty="Moderate", duration="2 days", gradient="from-cyan-800 to-amber-800",
  traffic=50, ret=40, peak=DRY,
  story=(
      "Sitangkai is built entirely over a shallow reef flat in the Sibutu group, the southernmost municipality in the Philippines -- houses on piles, plank walkways, and channels instead of roads, which is why it has been called the Venice of the South for a century. It is Sama Dilaut and Sama Deya, and seaweed farming is the living.",
      "The reef around it is among the most productive in the country, and the town is closer to Sabah than to any Philippine city. Getting there is two boats and most of a day from Bongao, which is why almost nobody does.",
      "March to June for the crossing. Stay overnight -- a day trip from Bongao is not realistic."
  ),
  logistics=(
      "Sanga-Sanga Airport (TWT), Bongao, then boat via Sibutu",
      "PHP 50 community fee; Bongao to Sitangkai boat PHP 400 - 700 each way; homestay PHP 500 - 1,000; local boat around the channels PHP 300 - 600.",
      "Cash only, and bring all of it. Cash-out in Sitangkai is unreliable."
  ),
  legs=[
      ("Flight, Zamboanga to Sanga-Sanga Airport (TWT), Bongao", "1 hr", "Varies by carrier", 0, 0),
      ("Passenger boat, Bongao to Sitangkai via Sibutu", "4 - 6 hrs", "PHP 400 - 700", 400, 700),
      ("Local boat through the town channels", "1 - 2 hrs", "PHP 300 - 600", 300, 600),
  ],
  rules=pack("island", "reef", "heritage-town", extra=[
      "The channels are the town's streets and the walkways pass people's doorways. Ask before photographing a house or a family.",
      "Do not buy turtle shell, giant clam or any marine curio. Much of it is illegal and all of it is destructive here.",
      ADVISORY_COORDINATE, ADVISORY_BARMM,
  ]),
  phrases=say("sinama"),
  guides=[
      ("Sitangkai Municipal Tourism Desk", "Boat schedules, homestays and channel tours", "Sitangkai Municipal Hall, Tawi-Tawi", 1),
  ])

D("boloboc-cave-bongao", "Boloboc Cave, Bongao",
  muncity=bongao, province="tawi-tawi", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=5.0550, lon=119.8000,
  summary="A limestone cave on the flank of Bud Bongao with a cold freshwater pool at the bottom, used by the town long before anyone called it a sight.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="Weak signal in the cave", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-stone-800 to-cyan-900",
  traffic=55, ret=44, peak=YEAR,
  story=(
      "Boloboc is a limestone cave in the hills of Bongao, entered down a stair and a short scramble to a chamber holding a clear, cold freshwater pool. The water is what mattered first -- the cave was a source for the surrounding barangays, and swimming in it is a local habit rather than an attraction.",
      "The chamber has formations and a low second passage that floods, and the municipality now collects a fee and keeps a caretaker at the mouth. It pairs naturally with Bud Bongao, a few kilometres away on the same hill mass.",
      "Any month. Mornings, with the caretaker, and bring a torch of your own."
  ),
  logistics=(
      "Sanga-Sanga Airport (TWT), Bongao",
      "PHP 50 entrance; caretaker guide PHP 200 - 400; tricycle from Bongao poblacion PHP 80 - 150.",
      "Cash only at the cave. ATMs and GCash in Bongao poblacion."
  ),
  legs=[
      ("Flight, Zamboanga to Sanga-Sanga Airport (TWT), Bongao", "1 hr", "Varies by carrier", 0, 0),
      ("Tricycle, Bongao poblacion to the Boloboc Cave mouth", "15 - 25 mins", "PHP 80 - 150", 80, 150),
  ],
  rules=pack("cave", "springs", extra=[
      "Go in with the caretaker. The lower passage floods and the rock is slick.",
      "No soap, shampoo or sunscreen in the pool. Barangays below still draw from this water.",
  ]),
  phrases=say("sinama"),
  guides=[
      ("Boloboc Cave Caretakers, Bongao", "Cave entry, guiding and pool safety", "Bongao Municipal Tourism Office, Tawi-Tawi", 1),
  ])

D("panampangan-sandbar", "Panampangan Island Sandbar",
  muncity=panglima, province="tawi-tawi", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=5.2167, lon=120.0500,
  summary="The longest sandbar in the Philippines, over three kilometres of white sand standing out of open turquoise water off Tawi-Tawi.",
  fee_label="PHP 100 + boat", fee_min=100,
  signal_label="No signal on the sandbar", signal_good=False,
  difficulty="Easy", duration="Full day", gradient="from-cyan-700 to-emerald-700",
  traffic=130, ret=58, peak=DRY,
  story=(
      "Panampangan, with neighbouring Basibuli, carries a sandbar measured at more than three kilometres at low tide -- the longest in the Philippines -- running out from a small island into water with nothing else in it. The reef around it is intact and the visibility is extraordinary.",
      "It is in Panglima Sugala, about an hour and a half by boat from Bongao, and the municipality collects a fee and keeps it clean. There are no facilities beyond a few huts, which is most of the appeal.",
      "March to June, on a morning low tide -- check the tide table, because at high water most of the sandbar is gone."
  ),
  logistics=(
      "Sanga-Sanga Airport (TWT), Bongao, then boat charter",
      "PHP 100 environmental fee; boat charter from Bongao PHP 3,000 - 5,000 for up to 10; hut PHP 300 - 500; camping allowed with permission.",
      "Cash only. Withdraw in Bongao and bring water and food."
  ),
  legs=[
      ("Flight, Zamboanga to Sanga-Sanga Airport (TWT), Bongao", "1 hr", "Varies by carrier", 0, 0),
      ("Chartered pumpboat, Bongao to Panampangan Island", "1.5 - 2 hrs", "PHP 3,000 - 5,000 (up to 10 pax)", 3000, 5000),
  ],
  rules=pack("island", "reef", extra=[
      "Carry every piece of your rubbish back to Bongao. There is no collection out here.",
      "Check the tide table before chartering. At high tide there is almost nothing to stand on.",
  ]),
  phrases=say("sinama"),
  guides=[
      ("Panglima Sugala Municipal Tourism and Boat Operators", "Sandbar charters, tide advice and fees", "Panglima Sugala Municipal Hall, Tawi-Tawi", 1),
  ])

D("sama-dilaut-tawi-tawi", "The Sama Dilaut of Tawi-Tawi",
  muncity=bongao, province="tawi-tawi", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=5.0290, lon=119.7430,
  summary="The sea people of the Sulu archipelago, who lived aboard boats within living memory, and the pandan mat weaving and free-diving that remain.",
  fee_label="PHP 100 Community Fee", fee_min=100,
  signal_label="4G Smart in Bongao", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-cyan-900 to-amber-900",
  traffic=60, ret=42, peak=YEAR, festival=(9, "Regatta de Bongao"),
  story=(
      "The Sama Dilaut -- called Badjao by outsiders, a name many reject -- are the boat-dwelling people of this archipelago, who until the mid-twentieth century lived largely aboard lepa houseboats and still hold the most sophisticated free-diving and reef knowledge in the country. Most now live in stilt villages around Bongao and Sitangkai.",
      "What is made here is extraordinary: tepo pandan mats woven in bright geometric colour, lepa boats carved and painted, and the igal dance performed to kulintangan. The Regatta de Bongao brings the painted lepa out every September.",
      "Any month, through the municipal tourism office. September for the Regatta de Bongao and the lepa fleet."
  ),
  logistics=(
      "Sanga-Sanga Airport (TWT), Bongao",
      "PHP 100 community fee; tepo mats PHP 800 - 3,500 direct from the weaver; cultural programme by arrangement PHP 2,000 - 4,000 per group.",
      "Cash. ATMs and GCash in Bongao poblacion."
  ),
  legs=[
      ("Flight, Zamboanga to Sanga-Sanga Airport (TWT), Bongao", "1 hr", "Varies by carrier", 0, 0),
      ("Tricycle to the Sama Dilaut stilt villages around Bongao", "10 - 20 mins", "PHP 40 - 90", 40, 90),
  ],
  rules=pack("ancestral", "weaving", "heritage-town", extra=[
      "Do not hand money or sweets to children. If you want to give, give through the community association.",
      "Badjao is an outsider's name. Say Sama Dilaut.",
      "Ask before photographing people, houses or boats. These are homes.",
  ]),
  phrases=say("sinama"),
  guides=[
      ("Bongao Municipal Tourism Office and Sama Dilaut Associations", "Community visits, tepo weaving and Regatta de Bongao", "Bongao Municipal Tourism Office, Tawi-Tawi", 1),
  ])

D("sibutu-seaweed-farms", "Sibutu Seaweed Farms",
  muncity=sibutu, province="tawi-tawi", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=4.7667, lon=119.4833,
  summary="The seaweed grounds of the far south, where Tawi-Tawi grows most of the country's carrageenan seaweed on lines strung across the reef flats.",
  fee_label="PHP 50 Community Fee", fee_min=50,
  signal_label="Weak signal", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-emerald-800 to-cyan-800",
  traffic=20, ret=30, peak=DRY,
  story=(
      "Tawi-Tawi produces the great majority of the Philippines' farmed seaweed, and the Philippines is one of the world's main sources of carrageenan. Around Sibutu and Sitangkai the reef flats are gridded with lines of Eucheuma and Kappaphycus, tended from small boats and dried on platforms over the water.",
      "It is the economy of the far south: Sama families working the lines, buyers coming through, and prices set a long way away. Seeing it explains more about this province than any beach does.",
      "Dry season, mornings when the lines are being worked. Arrange through the municipality."
  ),
  logistics=(
      "Sanga-Sanga Airport (TWT), Bongao, then boat to Sibutu",
      "PHP 50 community fee; boat from Bongao PHP 300 - 600 each way; local boat among the lines PHP 300 - 600; homestay PHP 500 - 900.",
      "Cash only. Withdraw in Bongao."
  ),
  legs=[
      ("Flight, Zamboanga to Sanga-Sanga Airport (TWT), Bongao", "1 hr", "Varies by carrier", 0, 0),
      ("Passenger boat, Bongao to Sibutu", "3 - 4 hrs", "PHP 300 - 600", 300, 600),
      ("Local boat among the seaweed lines", "1 - 2 hrs", "PHP 300 - 600", 300, 600),
  ],
  rules=pack("reef", "market", "farm", extra=[
      "Do not walk on or cut the seaweed lines. That is somebody's crop and their year's income.",
      ADVISORY_COORDINATE, ADVISORY_BARMM,
  ]),
  phrases=say("sinama"),
  guides=[
      ("Sibutu Seaweed Growers and Municipal Tourism", "Farm visits, boats and homestays", "Sibutu Municipal Hall, Tawi-Tawi", 1),
  ])

# ======================================================== COTABATO CITY =====

D("grand-mosque-tamontaka", "Sultan Haji Hassanal Bolkiah Grand Mosque and Tamontaka Church",
  muncity=cotabato, province="cotabato-city", region=R,
  tier="Famous Icon", category="Faith & Pilgrimage",
  lat=7.1907, lon=124.2310,
  summary="The largest mosque in the Philippines, golden-domed above the Tamontaka river, a short ride from one of the oldest churches in Mindanao.",
  fee_label="Free (ID required)", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-amber-800 to-emerald-950",
  traffic=360, ret=48, peak=YEAR,
  story=(
      "Funded by Sultan Haji Hassanal Bolkiah of Brunei and completed in 2011, the Grand Mosque in Barangay Kalanganan is the largest in the Philippines -- a 5,000-capacity prayer hall under a gold-leafed dome, with four minarets standing over the Tamontaka river flats.",
      "It is a deliberate statement of the old Brunei-Sulu-Maguindanao connection, the sea route by which Islam reached these islands in the fourteenth century, long before Spain arrived. Fifteen minutes away stands the Tamontaka Church of 1872, among the oldest in Mindanao, built by Jesuits at the river mouth -- the two together are the clearest picture of Cotabato's layered history.",
      "Outside the five daily prayers, roughly 9:00 to 11:00 AM or 2:00 to 4:00 PM. Avoid Friday congregational prayer."
  ),
  logistics=(
      "Awang Airport / Cotabato Airport (CBO), Datu Odin Sinsuat",
      "Free admission; a government-issued ID is presented at the gate. Headscarves and abaya are available to borrow at the entrance. Shoes are left outside the hall.",
      "Cash for tricycles and the stalls. ATMs, GCash and card in Cotabato City."
  ),
  legs=[
      ("Flight to Awang / Cotabato Airport (CBO)", "Varies", "Varies by carrier", 0, 0),
      ("Tricycle or van, Cotabato City to Brgy. Kalanganan", "20 - 25 mins", "PHP 100 - 200", 100, 200),
      ("Tricycle onward to Tamontaka Church", "15 mins", "PHP 60 - 120", 60, 120),
  ],
  rules=pack("mosque", "church", extra=[
      "Remove your shoes before the prayer hall and leave them on the racks.",
      "Women cover hair, shoulders and knees; men wear long trousers. Borrowed garments are at the entrance.",
      "Do not photograph people at prayer, and silence your phone inside the hall.",
      "Friday noon is the congregational prayer. Come another day or another hour.",
  ]),
  phrases=say("maguindanaon"),
  guides=[
      ("Grand Mosque Administration Office", "Visitor orientation, garments and prayer times", "Brgy. Kalanganan, Cotabato City", 1),
      ("Cotabato City Tourism Office", "Grand Mosque and Tamontaka heritage circuit", "Cotabato City Hall", 1),
  ])

D("cotabato-city-market", "Cotabato City Public Market and the Pulangi Wharf",
  muncity=cotabato, province="cotabato-city", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=7.2228, lon=124.2464,
  summary="The trade centre of the Bangsamoro, where inaul and malong hang beside river fish, pastil and tiyula itum, at the mouth of the Rio Grande.",
  fee_label="Free", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-amber-900 to-emerald-900",
  traffic=170, ret=72, peak=YEAR,
  story=(
      "Cotabato City sits at the mouth of the Rio Grande de Mindanao and has been the commercial centre of the Maguindanao basin since the sultanate. It is the seat of the Bangsamoro government while remaining, geographically, an independent city not part of any province.",
      "The market is where the region's food is: pastil, rice and shredded chicken in banana leaf; tiyula itum, the dark beef soup with burnt coconut; palapa, the fiery sakurab shallot relish; river fish from the Pulangi; and inaul and malong on the dry goods side.",
      "Mornings. Eat pastil at a stall for breakfast; it is what the city runs on."
  ),
  logistics=(
      "Awang / Cotabato Airport (CBO), 25 minutes to the city market",
      "No entrance. Pastil PHP 20 - 40; tiyula itum PHP 120 - 250; inaul malong PHP 2,500 upward on the dry goods side.",
      "Cash in the market; card, GCash and ATMs in the city centre."
  ),
  legs=[
      ("Flight to Awang / Cotabato Airport (CBO)", "Varies", "Varies by carrier", 0, 0),
      ("Van or tricycle, airport to the Cotabato City public market", "25 - 35 mins", "PHP 60 - 200", 60, 200),
  ],
  rules=pack("market", extra=[
      "This is a predominantly Muslim city. Do not bring pork products into the market, and dress modestly.",
      "During Ramadan, eat and drink out of sight in daylight hours.",
  ]),
  phrases=say("maguindanaon"),
  guides=[
      ("Cotabato City Tourism Office", "Market food walks and inaul sourcing", "Cotabato City Hall", 1),
  ])

D("pedro-colina-hill", "Pedro Colina Hill (PC Hill), Cotabato City",
  muncity=cotabato, province="cotabato-city", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=7.2117, lon=124.2497,
  summary="The fortified hill at the heart of Cotabato City, held in turn by the Maguindanao sultanate, Spain, America and Japan, with the whole delta from the top.",
  fee_label="Free", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-stone-800 to-emerald-900",
  traffic=110, ret=50, peak=YEAR,
  story=(
      "Pedro Colina Hill stands in the middle of Cotabato City and has been the key to the Pulangi delta for four centuries: a Maguindanao kota, then a Spanish fort from 1860, then an American and later a Japanese position. Whoever held the hill held the river mouth.",
      "The summit now carries government installations, a shrine and a viewpoint over the delta, the city and Illana Bay. It is the shortest route to understanding why Cotabato is where it is.",
      "Late afternoon for the light over the delta. Access to parts of the summit depends on what is installed there -- ask at the base."
  ),
  logistics=(
      "Awang / Cotabato Airport (CBO), 25 minutes to the city",
      "Free. Tricycle to the hill road PHP 40 - 90; no entrance fee, though some summit areas are restricted.",
      "Card, GCash and ATMs in the city centre."
  ),
  legs=[
      ("Flight to Awang / Cotabato Airport (CBO)", "Varies", "Varies by carrier", 0, 0),
      ("Tricycle or van, Cotabato City centre to PC Hill", "10 - 20 mins", "PHP 40 - 150", 40, 150),
  ],
  rules=pack("heritage-town", "wartime", extra=[
      "Parts of the summit are government and security installations. Do not photograph them and follow any instruction you are given.",
  ]),
  phrases=say("maguindanaon"),
  guides=[
      ("Cotabato City Tourism Office", "PC Hill access, history and city orientation", "Cotabato City Hall", 1),
  ])

D("bangsamoro-government-center", "Bangsamoro Government Center and the Shariff Kabunsuan Complex",
  muncity=cotabato, province="cotabato-city", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=7.2008, lon=124.2561,
  summary="The seat of the Bangsamoro autonomous government and the cultural complex beside it, where the region tells its own history in its own words.",
  fee_label="Free", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-emerald-900 to-amber-800",
  traffic=90, ret=38, peak=YEAR, festival=(12, "Shariff Kabunsuan Festival"),
  story=(
      "The Bangsamoro Autonomous Region was established in 2019 under the Bangsamoro Organic Law, replacing the ARMM, and Cotabato City is its seat. The government centre and the Shariff Kabunsuan Cultural Complex on the riverside are where that arrangement is physically located.",
      "The complex holds exhibits on Bangsamoro history, the sultanates, the long conflict and the peace process, and hosts the Shariff Kabunsuan Festival each December, which marks the missionary's arrival on the Pulangi with a river parade of decorated boats.",
      "Weekday office hours for the complex; December for the Shariff Kabunsuan Festival and the river parade."
  ),
  logistics=(
      "Awang / Cotabato Airport (CBO), 25 minutes to the riverside complex",
      "Free admission. Guided orientation on request; festival events in December are free to attend.",
      "Card, GCash and ATMs in the city centre."
  ),
  legs=[
      ("Flight to Awang / Cotabato Airport (CBO)", "Varies", "Varies by carrier", 0, 0),
      ("Van or tricycle, airport to the riverside complex", "25 - 35 mins", "PHP 60 - 200", 60, 200),
  ],
  rules=pack("museum", "heritage-town", extra=[
      "The government centre is a working seat of government. Stay in the public areas and expect a bag check.",
  ]),
  phrases=say("maguindanaon"),
  guides=[
      ("Bangsamoro Ministry of Trade, Investments and Tourism", "Complex orientation and festival programme", "Bangsamoro Government Center, Cotabato City", 1),
      ("Cotabato City Tourism Office", "City heritage circuit", "Cotabato City Hall", 1),
  ])
