"""Northern Mindanao (X): Bukidnon, Camiguin, Lanao del Norte,
Misamis Occidental, Misamis Oriental, Cagayan de Oro, Iligan City.

The arrival coast and the highlands behind it. Waterfalls, white water,
seven volcanoes on one small island, and the Kaamulan gathering.
"""

from model import D, muncity, pack, say

R = "northern-mindanao"

mambajao     = muncity("mambajao", "Mambajao", "camiguin")
catarman_cam = muncity("catarman-camiguin", "Catarman", "camiguin")
mahinog      = muncity("mahinog", "Mahinog", "camiguin")
guinsiliban  = muncity("guinsiliban", "Guinsiliban", "camiguin")

malaybalay   = muncity("malaybalay", "Malaybalay City", "bukidnon", "City")
manolo       = muncity("manolo-fortich", "Manolo Fortich", "bukidnon")
lantapan     = muncity("lantapan", "Lantapan", "bukidnon")
valencia_bk  = muncity("valencia-bukidnon", "Valencia City", "bukidnon", "City")
impasugong   = muncity("impasugong", "Impasugong", "bukidnon")
pangantucan  = muncity("pangantucan", "Pangantucan", "bukidnon")

cdo          = muncity("cagayan-de-oro-lgu", "Cagayan de Oro City", "cagayan-de-oro", "City")

el_salvador  = muncity("el-salvador", "El Salvador City", "misamis-oriental", "City")
initao       = muncity("initao", "Initao", "misamis-oriental")
medina       = muncity("medina", "Medina", "misamis-oriental")
balingasag   = muncity("balingasag", "Balingasag", "misamis-oriental")
jasaan       = muncity("jasaan", "Jasaan", "misamis-oriental")
gingoog      = muncity("gingoog", "Gingoog City", "misamis-oriental", "City")

iligan       = muncity("iligan-lgu", "Iligan City", "iligan-city", "City")

lala         = muncity("lala", "Lala", "lanao-del-norte")
kolambugan   = muncity("kolambugan", "Kolambugan", "lanao-del-norte")
nunungan     = muncity("nunungan", "Nunungan", "lanao-del-norte")
tubod_ldn    = muncity("tubod-lanao-del-norte", "Tubod", "lanao-del-norte")

ozamiz       = muncity("ozamiz", "Ozamiz City", "misamis-occidental", "City")
don_vic      = muncity("don-victoriano", "Don Victoriano Chiongbian", "misamis-occidental")
tangub       = muncity("tangub", "Tangub City", "misamis-occidental", "City")
baliangao    = muncity("baliangao", "Baliangao", "misamis-occidental")
sinacaban    = muncity("sinacaban", "Sinacaban", "misamis-occidental")

DRY = "1,2,3,4,5,6,11,12"
YEAR = "1,2,3,4,5,6,7,8,9,10,11,12"
WET = "6,7,8,9,10,11,12"

# ============================================================ CAMIGUIN ======

D("camiguin-sunken-cemetery", "Sunken Cemetery and Old Guiob Church Ruins",
  muncity=catarman_cam, province="camiguin", region=R,
  tier="Famous Icon", category="Heritage & History",
  lat=9.1636, lon=124.6319,
  summary="Coral-stone Spanish ruins and a seaside volcanic cross marking the 1871 eruption of Mount Vulcan that put a town's cemetery under the sea.",
  fee_label="PHP 50 Heritage Pass", fee_min=50,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-slate-800 to-emerald-900",
  traffic=620, ret=46, peak=DRY,
  story=(
      "In 1871 the violent birth and eruption of Mount Vulcan submerged the old capital town of Bonbon in Catarman beneath the Bohol Sea, sinking the town's cemetery and toppling the sixteenth-century coral-stone Guiob Church. The eruption continued for years and reshaped the whole north-west of the island.",
      "In 1982 a large white cross was erected on the lava-encrusted reef to mark the resting place below. Giant clams and coral gardens now grow directly over the submerged tombstones, and the Guiob ruins -- roofless coral-stone walls under old acacia trees -- are a short walk inland.",
      "Late afternoon, 4:30 to 5:45 PM, when the sunset silhouettes the cross against the open sea."
  ),
  logistics=(
      "Camiguin Airport (CGM) or the Balingoan - Benoni ferry",
      "PHP 50 environmental and heritage fee covering the Sunken Cemetery and the Guiob Ruins; PHP 150 outrigger boat to the cross.",
      "ATMs and GCash are available in Mambajao; bring cash for the boatmen in Bonbon."
  ),
  legs=[
      ("Multicab or motorela, Mambajao to Catarman", "35 - 45 mins", "PHP 50 - 70", 50, 70),
      ("Outrigger boat, Bonbon shore to the Sunken Cross", "5 mins", "PHP 150 roundtrip", 150, 150),
  ],
  rules=pack("church", "reef", extra=[
      "The site is a consecrated memorial for Camiguin ancestors. Keep the tone you would keep at a cemetery.",
      "Do not stand or climb on the coral-stone walls of Old Guiob Church.",
      "Reef-safe sunscreen if you are snorkelling over the submerged markers.",
  ]),
  phrases=say("kinamiging"),
  guides=[
      ("Bonbon Reef and Boatmen Association", "Snorkelling and historical boat guiding", "Brgy. Bonbon, Catarman, Camiguin", 1),
      ("Camiguin Island Heritage Guild", "Volcanic and Spanish-era architecture tours", "Mambajao Tourism Center", 1),
  ])

D("white-island-camiguin", "White Island Sandbar",
  muncity=mambajao, province="camiguin", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=9.2628, lon=124.6914,
  summary="A bare horseshoe of white sand a kilometre off Mambajao with Hibok-Hibok and Vulcan standing behind it, and no shade of any kind.",
  fee_label="PHP 50 + boat PHP 550", fee_min=50,
  signal_label="4G Smart from the mainland", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-cyan-800 to-slate-700",
  traffic=680, ret=62, peak=DRY,
  story=(
      "White Island is pure coral sand with no vegetation, no structures and no permanent shape -- the bar shifts and changes length with the season. It exists because the reef platform off Agoho catches sand that the currents sweep off the island's north coast.",
      "The view back at Camiguin is the point: Hibok-Hibok, Vulcan and the Mambajao coast lined up in one frame. Boats are run on a rotation by the Agoho and Yumbing boatmen's associations at a posted municipal tariff, and umbrella rental is the one concession to the complete absence of shade.",
      "Sunrise to 8:00 AM. By ten the sand is too hot to stand on barefoot and the bar is crowded."
  ),
  logistics=(
      "Camiguin Airport (CGM) or the Balingoan - Benoni ferry, then Mambajao",
      "PHP 50 environmental fee; PHP 550 boat roundtrip for up to 6 pax; PHP 100 umbrella rental on the bar.",
      "Cash at the boat desk. ATMs and GCash in Mambajao, 10 minutes away."
  ),
  legs=[
      ("Motorela or multicab, Mambajao to Brgy. Agoho or Yumbing", "10 - 15 mins", "PHP 30 - 60", 30, 60),
      ("Outrigger boat to White Island and back", "10 mins each way", "PHP 550 (up to 6 pax)", 550, 550),
  ],
  rules=pack("island", "reef", extra=[
      "There is no shade, no toilet and no water on the bar. Rent an umbrella or go early.",
      "Do not take sand. It is the island, and the bar is already shrinking.",
  ]),
  phrases=say("kinamiging"),
  guides=[
      ("Agoho and Yumbing Boatmen Associations", "Rotational White Island transfers at municipal tariff", "Brgy. Agoho boat desk, Mambajao", 1),
  ])

D("katibawasan-falls", "Katibawasan Falls",
  muncity=mambajao, province="camiguin", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=9.2089, lon=124.7342,
  summary="A single 76-metre ribbon of water dropping off a mossy rock face into a cold basin, a fifteen-minute drive up from Mambajao.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="Weak signal at the basin", signal_good=False,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-emerald-950 to-teal-700",
  traffic=520, ret=50, peak=YEAR,
  story=(
      "Katibawasan falls 76 metres in one clean drop off a wall of volcanic rock hung with ferns and orchids, into a basin of boulders. The water comes off the Mount Timpoong - Hibok-Hibok massif and it is cold enough to take your breath.",
      "The site is a municipal park with steps, railings and a small market of local products -- pastel, lanzones in season, and Camiguin's sweet coconut candies. It is the easiest of the island's waterfalls to reach.",
      "Any time of year; the flow holds up in the dry season. Mornings for the light hitting the top of the drop."
  ),
  logistics=(
      "Camiguin Airport (CGM) or the Benoni ferry, then Mambajao",
      "PHP 50 entrance; PHP 150 - 250 cottage; local products sold at the gate stalls.",
      "Cash at the gate; ATMs and GCash in Mambajao."
  ),
  legs=[
      ("Motorela or multicab, Mambajao to Katibawasan", "15 - 20 mins", "PHP 60 - 120", 60, 120),
      ("Walk down the stone steps to the basin", "5 mins", "Free", 0, 0),
  ],
  rules=pack("waterfall", extra=[
      "The basin boulders are slick with algae year round. Slow on the last few steps.",
  ]),
  phrases=say("kinamiging"),
  guides=[
      ("Katibawasan Falls Park Staff", "Park entry, cottages and basin safety watch", "Brgy. Pandan, Mambajao, Camiguin", 1),
  ])

D("ardent-hot-spring", "Ardent Hibok-Hibok Hot Spring",
  muncity=mambajao, province="camiguin", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=9.2158, lon=124.6861,
  summary="Geothermal pools fed straight off Hibok-Hibok's flank, running around 40 C, best at night when the forest around them goes quiet.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="Weak signal at the pools", signal_good=False,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-amber-900 to-emerald-900",
  traffic=480, ret=74, peak=YEAR,
  story=(
      "Ardent's water comes out of the ground at the base of Hibok-Hibok, the island's only historically active volcano, and is channelled through a series of stepped pools that cool as they descend. The source is hot enough to need the cooling.",
      "Hibok-Hibok's 1951 eruption killed around 500 people and led to the founding of the Philippine Institute of Volcanology; the hot spring is the benign face of the same system. The complex is municipally run with a barangay staff.",
      "After dark, from 7:00 PM, when the air is cool and the pools are at their best. Open late."
  ),
  logistics=(
      "Camiguin Airport (CGM) or the Benoni ferry, then Mambajao",
      "PHP 30 entrance; PHP 200 - 500 cottage; towel rental PHP 50.",
      "Cash at the gate; ATMs and GCash in Mambajao, 15 minutes away."
  ),
  legs=[
      ("Motorela or multicab, Mambajao to Ardent, Brgy. Tagdo", "15 - 20 mins", "PHP 60 - 120", 60, 120),
  ],
  rules=pack("hotspring"),
  phrases=say("kinamiging"),
  guides=[
      ("Ardent Hot Spring Complex Staff", "Pool temperatures, cottages and night access", "Brgy. Tagdo, Mambajao, Camiguin", 1),
  ])

D("sto-nino-cold-spring", "Santo Nino Cold Spring",
  muncity=catarman_cam, province="camiguin", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.1700, lon=124.6700,
  summary="A two-metre-deep spring pool in Catarman where cold water pushes up through the sand floor hard enough to feel against your feet.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-cyan-900 to-emerald-800",
  traffic=280, ret=66, peak=YEAR,
  story=(
      "The pool is fed from below: springs rise through a sandy bottom at a rate you can feel, keeping the water at about 20 C regardless of the weather. The original spring is said to have appeared after the Mount Vulcan upheaval rearranged the island's hydrology.",
      "It is Catarman's own swimming place, with concrete pools, cottages and a row of carinderias behind. On a Sunday it is full of island families, and on a weekday morning you may have it to yourself.",
      "Mid-morning on a weekday. It is cold regardless of season -- go when the air is warm."
  ),
  logistics=(
      "Camiguin Airport (CGM) or the Benoni ferry, then Catarman",
      "PHP 30 entrance; PHP 200 - 400 cottage; food from the on-site carinderias.",
      "Cash at the gate; ATMs in Mambajao."
  ),
  legs=[
      ("Multicab or motorela, Mambajao to Catarman", "35 - 45 mins", "PHP 50 - 80", 50, 80),
      ("Habal-habal to the Santo Nino spring", "10 mins", "PHP 40 - 70", 40, 70),
  ],
  rules=pack("springs"),
  phrases=say("kinamiging"),
  guides=[
      ("Santo Nino Cold Spring Staff, Catarman", "Pool entry, cottages and swim safety", "Brgy. Santo Nino, Catarman, Camiguin", 1),
  ])

D("mount-hibok-hibok", "Mount Hibok-Hibok",
  muncity=mambajao, province="camiguin", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=9.2031, lon=124.6733,
  summary="Camiguin's active volcano, a steep day climb to a crater rim at 1,332 metres with the whole island and the Bohol Sea underneath.",
  fee_label="PHP 150 Permit + guide", fee_min=150,
  signal_label="No signal above the treeline", signal_good=False,
  difficulty="Strenuous", duration="Full day", gradient="from-stone-900 to-emerald-900",
  traffic=160, ret=30, peak="2,3,4,5",
  story=(
      "Hibok-Hibok stands 1,332 metres over Mambajao and is the only one of Camiguin's volcanoes to have erupted in living memory. The 1951 eruption produced a pyroclastic flow that killed around 500 people in Mambajao and led directly to the creation of what is now PHIVOLCS.",
      "The climb is short but unrelentingly steep, through forest to a crater rim with a small lake and solfatara vents. Guides are mandatory and come from the Mambajao barangays; PHIVOLCS maintains a monitoring station on the flank.",
      "February to May, starting at 4:00 AM. The summit clouds in by mid-morning and the rim is exposed."
  ),
  logistics=(
      "Camiguin Airport (CGM) or the Benoni ferry, then Mambajao",
      "PHP 150 LGU permit; PHP 1,000 - 1,500 mandatory guide per group of 5; registration at the Mambajao tourism office.",
      "Cash only at the jump-off. ATMs in Mambajao."
  ),
  legs=[
      ("Motorela, Mambajao to the Ardent-side jump-off", "20 mins", "PHP 60 - 120", 60, 120),
      ("Guided climb to the crater rim and back", "7 - 9 hrs", "Guide PHP 1,000 - 1,500 per group", 1000, 1500),
  ],
  rules=pack("mountain", extra=[
      "Guides are mandatory and the LGU enforces it. The trail forks and people have been lost on it.",
      "Stay upwind of the solfatara vents on the rim.",
      "Check the PHIVOLCS alert level before booking; the climb closes when it is raised.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Mambajao Accredited Volcano Guides", "Mandatory Hibok-Hibok summit guiding and registration", "Mambajao Tourism Center, Camiguin", 1),
  ])

D("tuasan-falls", "Tuasan Falls",
  muncity=catarman_cam, province="camiguin", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.1833, lon=124.6500,
  summary="A wide, powerful waterfall in Catarman's interior reached by a rough road and a short river scramble, with a basin cold enough to hurt.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="No signal at the falls", signal_good=False,
  difficulty="Moderate", duration="2 - 3 hours", gradient="from-emerald-950 to-cyan-800",
  traffic=180, ret=52, peak=WET,
  story=(
      "Tuasan is squatter and wider than Katibawasan, dropping maybe 25 metres over a broad lip into a boulder basin. The volume is far greater, and after rain the spray fills the whole gorge.",
      "The access road up from Catarman is rough and the last stretch is a river walk, which is why it gets a fraction of Katibawasan's visitors. The barangay collects the fee and keeps the path cut.",
      "July to December for volume. Do not go in if the water is brown -- the catchment is small and it rises fast."
  ),
  logistics=(
      "Camiguin Airport (CGM) or the Benoni ferry, then Catarman",
      "PHP 30 barangay entrance; PHP 150 - 250 habal-habal to the trailhead; no cottages.",
      "Cash only; ATMs in Mambajao."
  ),
  legs=[
      ("Multicab, Mambajao to Catarman", "35 - 45 mins", "PHP 50 - 80", 50, 80),
      ("Habal-habal up the rough road, then a river walk", "20 mins + 15 mins", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("waterfall", extra=[
      "The basin is directly under the drop and the undertow is strong. Swim at the edges, not the centre.",
  ]),
  phrases=say("kinamiging"),
  guides=[
      ("Brgy. Mainit Caretakers, Catarman", "Trail maintenance and basin safety watch", "Catarman Municipal Tourism Desk, Camiguin", 1),
  ])

D("mantigue-island", "Mantigue Island Nature Park",
  muncity=mahinog, province="camiguin", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.1631, lon=124.8003,
  summary="A four-hectare wooded island off Mahinog with a white beach on one side, a wall of coral on the other, and a marine sanctuary around all of it.",
  fee_label="PHP 60 + boat PHP 550", fee_min=60,
  signal_label="Weak signal on the island", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-cyan-800 to-emerald-700",
  traffic=400, ret=58, peak=DRY,
  story=(
      "Mantigue, also called Magsaysay Island, is a small forested island about 3 km off Camiguin's east coast with a white sand spit, a short forest trail and a reef that drops into a wall on the far side. The sanctuary zone is strictly enforced.",
      "A handful of families live on the island; the rest of it is nature park. The boat crossing from Brgy. San Roque is run by the local boatmen's association, and the Bantay Dagat patrol the sanctuary.",
      "March to June on a calm morning. The crossing is open water and gets choppy by afternoon."
  ),
  logistics=(
      "Camiguin Airport (CGM) or the Benoni ferry, then Mahinog",
      "PHP 60 environmental fee; PHP 550 boat roundtrip for up to 6 pax; PHP 100 snorkel rental; PHP 250 cottage.",
      "Cash only at the boat desk and on the island."
  ),
  legs=[
      ("Multicab, Mambajao to Brgy. San Roque, Mahinog", "30 - 40 mins", "PHP 50 - 80", 50, 80),
      ("Outrigger boat to Mantigue Island", "15 mins", "PHP 550 (up to 6 pax)", 550, 550),
  ],
  rules=pack("island", "reef", extra=[
      "The sanctuary zone is closed to swimming and fishing and it is marked with buoys. Snorkel outside it.",
      "The island's households are not part of the park. Keep to the public beach and trail.",
  ]),
  phrases=say("kinamiging"),
  guides=[
      ("San Roque Boatmen Association, Mahinog", "Island transfers and sanctuary snorkel guiding", "Brgy. San Roque, Mahinog, Camiguin", 1),
  ])

D("walkway-old-volcano", "Walkway to the Old Volcano and Stations of the Cross",
  muncity=mambajao, province="camiguin", region=R,
  tier="Hidden Gem", category="Faith & Pilgrimage",
  lat=9.2014, lon=124.6978,
  summary="A stepped pilgrimage path up Mount Vulcan's flank past fourteen life-sized Stations to a view over the sunken town the volcano buried.",
  fee_label="PHP 20 Entrance", fee_min=20,
  signal_label="4G Smart on the lower path", signal_good=True,
  difficulty="Moderate", duration="2 - 3 hours", gradient="from-stone-800 to-emerald-900",
  traffic=240, ret=44, peak="2,3,4,12",
  story=(
      "The walkway climbs the flank of Mount Vulcan -- the volcano that rose in 1871 and buried Bonbon -- past fourteen life-sized concrete Stations of the Cross to a summit cross and a view of the coast and the Sunken Cemetery below.",
      "It is one of the busiest Holy Week pilgrimages in Northern Mindanao, with thousands walking it on Good Friday. Outside Lent it is a quiet, steep, well-made stair with an excellent view.",
      "Early morning for shade and cool. Holy Week if the pilgrimage itself is the point; it is crowded from before dawn."
  ),
  logistics=(
      "Camiguin Airport (CGM) or the Benoni ferry, then Mambajao",
      "PHP 20 entrance and maintenance; no guide charge; stalls at the base in Lent.",
      "Cash at the gate; ATMs in Mambajao."
  ),
  legs=[
      ("Motorela or multicab, Mambajao to the Walkway base, Brgy. Bonbon side", "20 mins", "PHP 60 - 100", 60, 100),
      ("Climb the Stations to the summit cross", "45 - 60 mins", "Free", 0, 0),
  ],
  rules=pack("church", "mountain", extra=[
      "During Lent this is an active pilgrimage with people praying at each Station. Pass quietly and do not photograph faces.",
      "There is no shade on the upper stair. Carry water.",
  ]),
  phrases=say("kinamiging"),
  guides=[
      ("Mambajao Tourism Center", "Walkway access, Lenten schedules and conditions", "Mambajao Tourism Center, Camiguin", 1),
  ])

D("bura-soda-pool", "Bura Soda Water Pool",
  muncity=catarman_cam, province="camiguin", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.1500, lon=124.6667,
  summary="A swimming pool filled from a natural carbonated spring, the only one of its kind in the Philippines, in a Catarman barangay nobody visits.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="Weak signal", signal_good=False,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-cyan-900 to-stone-800",
  traffic=110, ret=60, peak=YEAR,
  story=(
      "The spring at Bura comes out of the ground naturally carbonated -- a product of volcanic CO2 dissolving into groundwater -- and the barangay built a pool to hold it. The water fizzes faintly and tastes of minerals, and people drink it as well as swim in it.",
      "Camiguin's volcanic plumbing produces hot springs, cold springs and this, within a few kilometres of each other. Bura is the least visited of them, which is most of its charm.",
      "Any time. It is a small pool, so a weekday is better than a Sunday."
  ),
  logistics=(
      "Camiguin Airport (CGM) or the Benoni ferry, then Catarman",
      "PHP 30 entrance; PHP 150 cottage; bottled soda water sold by the barangay.",
      "Cash only; ATMs in Mambajao."
  ),
  legs=[
      ("Multicab, Mambajao to Catarman", "35 - 45 mins", "PHP 50 - 80", 50, 80),
      ("Habal-habal to Brgy. Bura", "15 mins", "PHP 50 - 90", 50, 90),
  ],
  rules=pack("springs"),
  phrases=say("kinamiging"),
  guides=[
      ("Brgy. Bura Soda Pool Caretakers", "Pool entry and spring information", "Brgy. Bura, Catarman, Camiguin", 1),
  ])

D("camiguin-lanzones-festival", "Camiguin Lanzones Festival",
  muncity=mambajao, province="camiguin", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=9.2500, lon=124.7158,
  summary="The October harvest festival for the fruit Camiguin is genuinely famous for, with street dancing in lanzones-leaf costume and fruit sold by the sack.",
  fee_label="Free", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-amber-800 to-emerald-900",
  traffic=300, ret=72, peak="10", festival=(10, "Lanzones Festival"),
  story=(
      "Camiguin's volcanic soil produces lanzones that the rest of the country buys at a premium, and the festival in the third week of October marks the harvest. Dancers wear costumes built from lanzones leaves and fruit clusters, and the whole island smells of it.",
      "The festival dates to 1979 and is the island's one genuinely crowded week. Farms open for picking, the Mambajao streets fill, and the fruit sells by the sack at farm prices rather than mainland prices.",
      "The third week of October. Book a room months ahead -- Camiguin has limited accommodation and it sells out."
  ),
  logistics=(
      "Camiguin Airport (CGM) or the Balingoan - Benoni ferry",
      "Street events free; farm picking visits PHP 100 - 200; lanzones roughly PHP 60 - 120 per kilo at farm gate in season.",
      "Cash for the fruit; ATMs in Mambajao run dry during the festival, so withdraw on the mainland."
  ),
  legs=[
      ("Ferry, Balingoan, Misamis Oriental to Benoni, Camiguin", "1 hr", "PHP 200 - 280", 200, 280),
      ("Multicab or motorela, Benoni to Mambajao", "40 mins", "PHP 60 - 100", 60, 100),
  ],
  rules=pack("market", "farm", extra=[
      "Buy at the farm or the festival stalls rather than from resellers at the port.",
  ]),
  phrases=say("kinamiging"),
  guides=[
      ("Camiguin Provincial Tourism Office", "Festival programme, farm visits and accommodation list", "Provincial Capitol, Mambajao, Camiguin", 1),
      ("Mambajao Lanzones Growers", "Farm-gate picking and direct sales", "Mambajao upland barangays, Camiguin", 0),
  ])

D("giant-clam-sanctuary-guinsiliban", "Kabila Giant Clam Sanctuary, Guinsiliban",
  muncity=guinsiliban, province="camiguin", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.1000, lon=124.7833,
  summary="A community-run nursery on Camiguin's south coast growing seven species of giant clam for reef restocking, snorkelled from the beach.",
  fee_label="PHP 60 + guide", fee_min=60,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-cyan-800 to-emerald-800",
  traffic=130, ret=48, peak=DRY,
  story=(
      "The sanctuary at Kabila in Guinsiliban grows giant clams -- including the largest species, Tridacna gigas -- from spat to planting size, then seeds them onto reefs around the island. Several of the clams in the pens are decades old and over a metre across.",
      "Giant clams were fished out across much of the Philippines for meat and shell, and nurseries like this one, run with the barangay and a research partnership, are how reefs get them back. The guides are the people who tend the pens.",
      "Any calm dry-season morning, at mid to high tide so the pens are in enough water to snorkel over."
  ),
  logistics=(
      "Camiguin Airport (CGM) or the Benoni ferry, then Guinsiliban",
      "PHP 60 environmental fee; PHP 200 - 300 guide; PHP 100 snorkel and vest rental.",
      "Cash only; ATMs in Mambajao."
  ),
  legs=[
      ("Multicab, Mambajao to Guinsiliban via Benoni", "50 - 60 mins", "PHP 70 - 110", 70, 110),
      ("Habal-habal to the Kabila sanctuary beach", "10 mins", "PHP 40 - 70", 40, 70),
  ],
  rules=pack("reef", "sanctuary", extra=[
      "Do not stand on, touch or try to open a clam. The mantle tissue bruises and the animal can die of it.",
      "Float over the pens; do not kick down into them.",
  ]),
  phrases=say("kinamiging"),
  guides=[
      ("Kabila Giant Clam Sanctuary Keepers", "Nursery guiding and restocking interpretation", "Brgy. Cabuan, Guinsiliban, Camiguin", 1),
  ])

# ============================================================ BUKIDNON ======

D("kaamulan-festival", "Kaamulan Festival, Malaybalay",
  muncity=malaybalay, province="bukidnon", region=R,
  tier="Famous Icon", category="Indigenous Culture",
  lat=8.1575, lon=125.1278,
  summary="The only ethnic festival in the Philippines staged by the seven indigenous peoples of a province themselves, not a choreographed version of them.",
  fee_label="Free (grandstand PHP 100 - 500)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-amber-800 to-emerald-900",
  traffic=620, ret=70, peak="2,3", festival=(3, "Kaamulan Festival"),
  story=(
      "Kaamulan comes from the Binukid amul, to gather, and the word describes a real institution: the assembly called for a datuship ritual, a wedding, a peace pact or a thanksgiving. The provincial festival, held across February and March, is built on that rather than invented for tourism.",
      "Seven peoples take part -- the Bukidnon, Higaonon, Talaandig, Manobo, Matigsalug, Tigwahanon and Umayamnon -- and the street presentation, the ritual grounds and the regalia are theirs to run. It is the one festival in the country where the performers are the culture bearers and the dances are not re-choreographed for a parade.",
      "Late February to the third week of March; the street pageant is the final weekend. Malaybalay fills, so book early."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then bus to Malaybalay via Cagayan de Oro",
      "Street and ritual-ground events are free; grandstand seats PHP 100 - 500. Craft and food stalls at the Kaamulan grounds are pay-as-you-go.",
      "ATMs, card and GCash in Malaybalay City; carry cash for stalls."
  ),
  legs=[
      ("Van or bus, Laguindingan Airport to Cagayan de Oro", "1 hr", "PHP 200 - 250", 200, 250),
      ("Bus or van, Cagayan de Oro to Malaybalay City", "2 - 2.5 hrs", "PHP 180 - 260", 180, 260),
  ],
  rules=pack("ancestral", "market", extra=[
      "The regalia and the rituals are not costume. Ask before photographing a datu or a ritual, and do not touch headdresses, weapons or heirlooms.",
      "Buy crafts at the community stalls rather than from resellers outside the grounds.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Bukidnon Provincial Tourism Office", "Festival programme, ritual-ground etiquette and accredited guides", "Provincial Capitol, Malaybalay City", 1),
      ("Talaandig Community of Songco, Lantapan", "Soil painting, music and cultural interpretation", "Brgy. Songco, Lantapan, Bukidnon", 1),
  ])

D("dahilayan-adventure-park", "Dahilayan Adventure Park, Manolo Fortich",
  muncity=manolo, province="bukidnon", region=R,
  tier="Famous Icon", category="Adventure & Sport",
  lat=8.3167, lon=124.8667,
  summary="A pine-ridge adventure park at 1,200 metres with what was once Asia's longest dual zipline, a drop tower and genuinely cold weather.",
  fee_label="PHP 100 Entrance", fee_min=100,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-emerald-900 to-slate-800",
  traffic=560, ret=62, peak=YEAR,
  story=(
      "Dahilayan sits at about 1,200 metres on the slope of Mount Kitanglad in Manolo Fortich, in pine and grass country that feels nothing like the rest of Mindanao. The park built a 840-metre dual zipline that held the Asian length record, and has added a drop zone, a four-track luge and rope courses since.",
      "The ridge is Higaonon ancestral land, and Manolo Fortich's upland barangays supply most of the staff. The surrounding farms grow lettuce, strawberries and cut flowers for the Cagayan de Oro market.",
      "Any month -- it is above the heat. December to February for the coldest mornings, when it drops near 15 C."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro and up to Dahilayan",
      "PHP 100 entrance; zipline PHP 500 - 900 per run; drop zone PHP 500; luge PHP 350; package rates available.",
      "Card and GCash at the park desk; cash for transport."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Camp Phillips, Manolo Fortich", "1 - 1.5 hrs", "PHP 100 - 150", 100, 150),
      ("Habal-habal or van, Camp Phillips to Dahilayan", "40 - 50 mins uphill", "PHP 250 - 500", 250, 500),
  ],
  rules=pack("mountain", extra=[
      "Weight, height and health limits on the rides are enforced. Declare conditions honestly at the desk.",
      "Bring a warm layer. People consistently underestimate 1,200 metres.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Dahilayan Adventure Park Staff", "Ride operation, safety briefing and packages", "Brgy. Dahilayan, Manolo Fortich, Bukidnon", 1),
  ])

D("mount-kitanglad", "Mount Kitanglad Range Natural Park",
  muncity=lantapan, province="bukidnon", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=8.1167, lon=124.9167,
  summary="An ASEAN Heritage Park and the fourth-highest peak in the country, a sacred mountain where the climb requires a Talaandig and Higaonon ritual, not just a permit.",
  fee_label="PHP 300 Permit + guide", fee_min=300,
  signal_label="No signal on the mountain", signal_good=False,
  difficulty="Expedition", duration="2 - 3 days", gradient="from-green-950 to-emerald-800",
  traffic=220, ret=28, peak="2,3,4,5",
  story=(
      "Kitanglad rises to 2,899 metres, the fourth-highest mountain in the Philippines, and the range around it is an ASEAN Heritage Park holding mossy forest, pitcher plants and a confirmed Philippine Eagle population. The name comes from a Binukid story of a tanglad -- lemongrass -- stalk left standing above a flood that covered everything else.",
      "The mountain is sacred to the Talaandig, Higaonon and Bukidnon peoples, and climbing it properly begins with a panalawahig ritual conducted by a datu, asking permission of the spirits of the mountain. The park is co-managed by the tribal councils and the DENR, and this is not optional ceremony -- it is the access condition.",
      "February to May. Permits and the ritual must be arranged in advance through the PAMB and the tribal council."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro and Malaybalay",
      "PHP 300 park permit; guide PHP 2,000 - 3,500 per group; porters PHP 800 - 1,000 per day; ritual offering contribution as advised by the datu.",
      "Cash only past Malaybalay. Withdraw in Malaybalay or Cagayan de Oro."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Malaybalay City", "2 - 2.5 hrs", "PHP 180 - 260", 180, 260),
      ("Van or habal-habal to the Lantapan or Intavas jump-off", "1 - 1.5 hrs", "PHP 250 - 500", 250, 500),
      ("Guided climb to the summit and back", "2 - 3 days", "Guide PHP 2,000 - 3,500 per group", 2000, 3500),
  ],
  rules=pack("mountain", "ancestral", "sanctuary", extra=[
      "The permission ritual with a datu is a condition of entry, arranged before the climb. Treat it as such.",
      "There are areas the guides will not take you into and will not explain. Accept that.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Mount Kitanglad PAMB and Tribal Council Guides", "Permits, panalawahig ritual and accredited summit guiding", "PAMB Office, Malaybalay City, Bukidnon", 1),
      ("Talaandig Guides of Songco, Lantapan", "Jump-off guiding, porters and cultural briefing", "Brgy. Songco, Lantapan, Bukidnon", 1),
  ])

D("mount-dulang-dulang", "Mount Dulang-Dulang",
  muncity=lantapan, province="bukidnon", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=8.1083, lon=124.9333,
  summary="The second-highest mountain in the Philippines at 2,938 metres, a short brutal climb through the densest moss forest in the country, and sacred ground throughout.",
  fee_label="PHP 300 Permit + guide", fee_min=300,
  signal_label="No signal on the mountain", signal_good=False,
  difficulty="Expedition", duration="2 days", gradient="from-green-950 to-stone-800",
  traffic=140, ret=26, peak="2,3,4,5",
  story=(
      "Dulang-Dulang is 2,938 metres, second only to Apo, and sits next to Kitanglad in the same range -- the two are often climbed as a traverse called D2K. The approach from Lantapan is steep and short, almost entirely inside moss forest so dense and wet that climbers call the upper section the enchanted forest.",
      "It is sacred to the Talaandig, whose ritual ground sits near the summit, and the climb requires the same datu-led permission as Kitanglad. The summit area is a ritual site and is treated as one: no shouting, no litter, nothing moved.",
      "February to May. The moss forest is permanently soaked; expect to be wet from the first hour regardless."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro, Malaybalay and Lantapan",
      "PHP 300 park permit; guide PHP 2,000 - 3,000 per group; porters PHP 800 - 1,000 per day; ritual contribution as advised.",
      "Cash only. Withdraw in Malaybalay."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Malaybalay City", "2 - 2.5 hrs", "PHP 180 - 260", 180, 260),
      ("Van to Lantapan and habal-habal to the Lupiagan jump-off", "1 - 1.5 hrs", "PHP 250 - 450", 250, 450),
      ("Guided climb to the summit and back", "2 days", "Guide PHP 2,000 - 3,000 per group", 2000, 3000),
  ],
  rules=pack("mountain", "ancestral", extra=[
      "The summit is a Talaandig ritual site. Do not shout, do not move stones or offerings, and do not camp on it.",
      "The moss forest holds water like a sponge. Pack everything in dry bags and expect leeches.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Talaandig Guides of Lantapan", "Datu permission, summit guiding and porters", "Brgy. Lupiagan, Lantapan, Bukidnon", 1),
      ("Mount Kitanglad Range PAMB", "Permits and the D2K traverse clearance", "PAMB Office, Malaybalay City", 1),
  ])

D("lake-apo-valencia", "Lake Apo, Valencia",
  muncity=valencia_bk, province="bukidnon", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.9300, lon=125.0300,
  summary="A quiet crater lake in a bowl of farmland outside Valencia, paddled on rafts, with a rim walk and no motors allowed on the water.",
  fee_label="PHP 30 + raft PHP 150", fee_min=30,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-emerald-900 to-slate-800",
  traffic=130, ret=58, peak=DRY,
  story=(
      "Lake Apo fills a volcanic crater at about 650 metres outside Valencia City, roughly 24 hectares of still green water in a ring of hills. Motors are banned, so the only craft are bamboo rafts and paddle boats, and the quiet is the attraction.",
      "The lake is managed by the barangay with the city, and the rim trail passes through smallholder corn and vegetable farms. Tilapia culture in the lake is limited deliberately to keep the water clear.",
      "Early morning, when the mist sits on the water and the hills reflect. Dry season for the rim walk."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro, Malaybalay and Valencia",
      "PHP 30 entrance; PHP 150 bamboo raft; PHP 200 cottage; PHP 150 kayak where available.",
      "Cash only at the lake; ATMs and GCash in Valencia City."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Valencia City via Malaybalay", "3 - 3.5 hrs", "PHP 240 - 330", 240, 330),
      ("Habal-habal, Valencia to Brgy. Guinoyuran and the lake", "25 - 35 mins", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("lake", extra=[
      "No motors on the water, including drones low over it; the ban is what keeps the lake quiet.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Lake Apo Barangay Caretakers, Valencia", "Raft hire, rim trail and lake rules", "Brgy. Guinoyuran, Valencia City, Bukidnon", 1),
  ])

D("monastery-transfiguration", "Monastery of the Transfiguration, Malaybalay",
  muncity=malaybalay, province="bukidnon", region=R,
  tier="Hidden Gem", category="Faith & Pilgrimage",
  lat=8.0969, lon=125.1167,
  summary="A Benedictine monastery outside Malaybalay whose pyramid church was designed by Leandro Locsin, with monks who grow and roast the coffee they sell at the gate.",
  fee_label="Free (donation)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-stone-800 to-emerald-900",
  traffic=200, ret=56, peak=YEAR,
  story=(
      "The Monastery of the Transfiguration was founded in 1983 and its church -- a stepped concrete pyramid on a hillside -- was designed by Leandro Locsin, the National Artist for Architecture who also did the Cultural Center of the Philippines. It is the most significant piece of modern architecture in Mindanao.",
      "The community of Benedictine monks farms the hillside, and the monastery's Monk's Blend coffee and its peanut and fruit products are sold at the gift shop. Visitors are welcome at the hours of prayer, which is the intended way to see the building.",
      "Weekday mornings. Check the posted hours for Lauds, Mass and Vespers -- the church is best experienced during one."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro and Malaybalay",
      "Free admission with a donation box; coffee, jams and baked goods sold at the gift shop at fixed prices.",
      "Cash and GCash at the gift shop; ATMs in Malaybalay City."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Malaybalay City", "2 - 2.5 hrs", "PHP 180 - 260", 180, 260),
      ("Tricycle or habal-habal to the monastery gate, Brgy. San Jose", "20 mins", "PHP 80 - 150", 80, 150),
  ],
  rules=pack("church", extra=[
      "The monastery is an enclosure. The church, grounds and shop are open; the living quarters are not.",
      "Silence is kept in the church. No flash and no phone calls inside.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Monastery of the Transfiguration Guest Office", "Visiting hours, prayer schedule and retreat bookings", "Brgy. San Jose, Malaybalay City, Bukidnon", 1),
  ])

D("nasuli-spring", "Nasuli Spring",
  muncity=malaybalay, province="bukidnon", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.0500, lon=125.1333,
  summary="A deep blue spring pool in Malaybalay with water so clear the bottom at five metres looks within reach, and cold enough to cut a visit short.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="Weak signal at the pool", signal_good=False,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-cyan-900 to-emerald-800",
  traffic=170, ret=64, peak=YEAR,
  story=(
      "Nasuli is a limestone spring rising into a natural basin in Malaybalay, the water a deep clear blue and sitting at around 20 C year round. The visibility is the thing -- you can count stones on the bottom from the surface.",
      "The site was long associated with the SIL linguistics centre based in Nasuli, and it is now run as a swimming and picnic area with the barangay. The spring feeds the Manupali river system.",
      "Mid-morning on a warm day. The cold is serious; most people last twenty minutes at a time."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro and Malaybalay",
      "PHP 50 entrance; PHP 200 - 400 cottage; life vest rental PHP 50.",
      "Cash only at the gate; ATMs in Malaybalay City."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Malaybalay City", "2 - 2.5 hrs", "PHP 180 - 260", 180, 260),
      ("Habal-habal or jeep to Brgy. Nasuli", "20 - 30 mins", "PHP 100 - 180", 100, 180),
  ],
  rules=pack("springs", extra=[
      "The basin is deep and the cold causes cramp quickly. Wear a vest if you are not a strong swimmer.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Nasuli Spring Caretakers, Malaybalay", "Pool entry, vests and cottage booking", "Brgy. Nasuli, Malaybalay City, Bukidnon", 1),
  ])

D("mount-kalatungan", "Mount Kalatungan Range Natural Park",
  muncity=pangantucan, province="bukidnon", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=7.9558, lon=124.8064,
  summary="The fifth-highest peak in the Philippines, climbed from Pangantucan through Manobo-Talaandig land, with a grass ridge and far fewer people than Kitanglad.",
  fee_label="PHP 250 Permit + guide", fee_min=250,
  signal_label="No signal on the mountain", signal_good=False,
  difficulty="Expedition", duration="2 - 3 days", gradient="from-emerald-950 to-stone-800",
  traffic=70, ret=24, peak="2,3,4,5",
  story=(
      "Kalatungan tops out at about 2,880 metres, fifth highest in the country, in a range that runs south-west from the Kitanglad massif. The upper section is grass ridge and dwarf forest with long open views, a different mountain from Kitanglad's permanent moss.",
      "The range is ancestral domain of Manobo and Talaandig communities and a declared natural park. Access runs through the tribal council and the DENR, and the guides are from the Pangantucan and Talakag barangays on the approach.",
      "February to May. The grass ridge is exposed to wind and the traverse is long."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro and Valencia or Pangantucan",
      "PHP 250 park permit; guide PHP 2,000 - 3,000 per group; porters PHP 800 per day; tribal council courtesy fee as set.",
      "Cash only. Withdraw in Valencia or Malaybalay."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Pangantucan via Valencia", "4 - 5 hrs", "PHP 300 - 400", 300, 400),
      ("Habal-habal to the upland jump-off barangay", "45 - 60 mins", "PHP 300 - 500", 300, 500),
      ("Guided climb and return", "2 - 3 days", "Guide PHP 2,000 - 3,000 per group", 2000, 3000),
  ],
  rules=pack("mountain", "ancestral"),
  phrases=say("cebuano-trail"),
  guides=[
      ("Kalatungan Range PAMB and Tribal Guides", "Permits, council clearance and summit guiding", "PAMB Office, Malaybalay City, Bukidnon", 1),
  ])

D("impasugong-communal-ranch", "Impasugong Communal Ranch and Mount Palaopao",
  muncity=impasugong, province="bukidnon", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=8.3072, lon=125.0169,
  summary="Rolling grass ranch land in Impasugong with horse riding, a short hike up Mount Palaopao, and a view across the whole Bukidnon plateau.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Moderate", duration="Half day", gradient="from-lime-900 to-emerald-800",
  traffic=110, ret=52, peak=DRY,
  story=(
      "The communal ranch at Impasugong is municipal grazing land on the Bukidnon plateau -- open grass ridges at around 700 metres with cattle, horses and almost nothing built. Horse riding here is working-ranch riding rather than a pony circuit.",
      "Mount Palaopao above it is a short steep hill walk with limestone caves on its flank and a view over the Sumilao and Impasugong plateau. The land is Higaonon ancestral territory and the ranch is run with the barangays.",
      "Dry season mornings. The grass is high and the ridge is exposed to sun from mid-morning."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro and Impasugong",
      "PHP 50 entrance; horse riding PHP 150 - 300 per hour with a handler; PHP 200 - 400 guide for Palaopao.",
      "Cash only at the ranch; ATMs in Malaybalay or Cagayan de Oro."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Impasugong", "1.5 - 2 hrs", "PHP 130 - 190", 130, 190),
      ("Habal-habal to the communal ranch and the Palaopao trailhead", "25 mins", "PHP 120 - 200", 120, 200),
  ],
  rules=pack("mountain", "farm", "ancestral", extra=[
      "This is working grazing land. Close every gate you open and keep clear of cattle with calves.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Impasugong Communal Ranch Handlers", "Horse riding with handlers and Palaopao trail guiding", "Impasugong Municipal Tourism Office, Bukidnon", 1),
  ])

D("camp-phillips-pineapple", "Camp Phillips and the Bukidnon Pineapple Plateau",
  muncity=manolo, province="bukidnon", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=8.3500, lon=124.8333,
  summary="The company town and the pineapple plateau behind it, where rows run to the horizon on the road up to Dahilayan.",
  fee_label="Free (viewpoints)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-lime-900 to-amber-800",
  traffic=160, ret=48, peak=YEAR,
  story=(
      "Camp Phillips was built from the 1920s as the headquarters of the plantation that became Del Monte Philippines, and it is still a company town -- a golf course, a clubhouse, workers' housing and a cannery, laid out on the plateau at around 600 metres.",
      "The pineapple fields around it run to the horizon in geometric rows and are the single most photographed agricultural landscape in Mindanao. The roadside viewpoints are public; the fields themselves are private property and worked.",
      "Any month. Early morning light down the rows, and the plateau is cool enough to walk in."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro toward Manolo Fortich",
      "Free at the roadside viewpoints. Plantation tours are arranged by the company and not always available; fruit and juice sold at the roadside stalls.",
      "Cash for the stalls; GCash and ATMs in Manolo Fortich and Cagayan de Oro."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Camp Phillips, Manolo Fortich", "1 - 1.5 hrs", "PHP 100 - 150", 100, 150),
  ],
  rules=pack("farm", extra=[
      "The fields are private and in production. Photograph from the roadside; do not walk into the rows.",
      "Pineapple leaves cut. If a grower lets you in, wear sleeves and closed shoes.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Manolo Fortich Municipal Tourism Office", "Viewpoint locations and plantation tour referrals", "Manolo Fortich Municipal Hall, Bukidnon", 1),
  ])

# ======================================= CAGAYAN DE ORO AND MISAMIS ORIENTAL =

D("cdo-white-water-rafting", "Cagayan de Oro River White-Water Rafting",
  muncity=cdo, province="cagayan-de-oro", region=R,
  tier="Famous Icon", category="Adventure & Sport",
  lat=8.3353, lon=124.6042,
  summary="The country's most reliable commercial white water, fourteen to twenty-one rapids down the Cagayan de Oro river, runnable all year.",
  fee_label="PHP 800 - 1,200 per person", fee_min=800,
  signal_label="No signal in the gorge", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-cyan-900 to-emerald-800",
  traffic=620, ret=76, peak=YEAR,
  story=(
      "The Cagayan de Oro river drops out of the Bukidnon plateau through a gorge of class II to IV rapids, and because it is fed by a large upland catchment it runs all year -- unusual in the Philippines, and the reason CDO became the rafting capital of the south.",
      "Commercial rafting started here in the 1990s and the guides are a local professional corps, many of them from the river barangays. The standard course is 14 rapids; the long course runs 21 and takes most of a day.",
      "Any month. June to November has the biggest water; the dry months are better for first-timers."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), 1 hour to Cagayan de Oro",
      "PHP 800 - 1,200 per person for the 14-rapid course including helmet, vest, guide and transfers; long course PHP 1,500 - 2,000; photos extra.",
      "Card and GCash with the established operators; cash at the put-in."
  ),
  legs=[
      ("Van or taxi, Laguindingan Airport to Cagayan de Oro", "1 hr", "PHP 200 - 500", 200, 500),
      ("Operator transfer, Cagayan de Oro to the Mambuaya or Cabula put-in", "45 - 60 mins", "Included in the package", 0, 0),
  ],
  rules=pack("surf", extra=[
      "Helmet and vest stay on from put-in to take-out. The guides will not negotiate this.",
      "Tell the operator honestly if you cannot swim; there is a course and a seat for that.",
      "Rafting is suspended when the river is in flood. A cancelled trip is the operator doing its job.",
      "Nothing loose on the boat -- phones, sunglasses and slippers end up in the river.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Cagayan de Oro Accredited Rafting Operators", "Guided 14 and 21-rapid courses with safety kayakers", "Cagayan de Oro City Tourism Office", 1),
      ("Mambuaya River Barangay Guides", "Local river guiding and put-in logistics", "Brgy. Mambuaya, Cagayan de Oro", 1),
  ])

D("macahambus-cave", "Macahambus Cave and Gorge",
  muncity=cdo, province="cagayan-de-oro", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=8.3100, lon=124.6250,
  summary="A cave and gorge above the Cagayan river where Filipino irregulars ambushed an American column in 1900, now with a canopy walk and a zipline over the drop.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="Weak signal at the gorge", signal_good=False,
  difficulty="Moderate", duration="2 - 3 hours", gradient="from-stone-900 to-emerald-800",
  traffic=190, ret=44, peak=DRY,
  story=(
      "On 4 June 1900 Filipino forces under Cristobal Vicente Elera ambushed an American detachment at Macahambus Hill during the Philippine-American War -- one of the few clear Filipino victories of that campaign in Mindanao, and the reason the site is a national historical marker rather than just a cave.",
      "The cave itself runs back into the limestone above the Cagayan river gorge, and the adventure park built around it adds a canopy walk and a zipline across the ravine. The gorge below is the same river the rafts come down.",
      "Dry season. The cave floor is slick after rain and the gorge path is narrow."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro and the Bukidnon road",
      "PHP 50 entrance; cave guide PHP 150 - 250; canopy walk PHP 100; zipline PHP 250 - 350.",
      "Cash only at the gate; card and GCash in Cagayan de Oro."
  ),
  legs=[
      ("Jeepney or van, Cagayan de Oro to Brgy. Lumbia and the Macahambus road", "35 - 45 mins", "PHP 50 - 100", 50, 100),
      ("Habal-habal to the cave and adventure park gate", "15 mins", "PHP 60 - 100", 60, 100),
  ],
  rules=pack("cave", "wartime", extra=[
      "The gorge rim is unfenced in places. Stay on the marked path.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Macahambus Adventure Park Guides", "Cave guiding, canopy walk and historical interpretation", "Brgy. Lumbia, Cagayan de Oro", 1),
  ])

D("gaston-park-cathedral-cdo", "Gaston Park and Saint Augustine Cathedral",
  muncity=cdo, province="cagayan-de-oro", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=8.4789, lon=124.6464,
  summary="The old plaza at the centre of Cagayan de Oro, with the cathedral on one side and the Spanish-era fort site on the other, free and walkable.",
  fee_label="Free", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-stone-800 to-emerald-900",
  traffic=170, ret=58, peak=YEAR,
  story=(
      "Gaston Park is the city's original plaza, laid out opposite the Saint Augustine Metropolitan Cathedral. The cathedral's present building dates from after the Second World War -- the earlier church was destroyed in 1945 -- but the parish goes back to the 1600s and the Augustinian Recollect mission.",
      "Across the plaza is the site of the Spanish Fort San Jose, and the surrounding streets hold the city's older houses and the Divisoria spine. A short walk covers the whole colonial-era core.",
      "Early morning or late afternoon. Sunday morning if you want the plaza at its most alive."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), 1 hour to the city centre",
      "Free. The cathedral is open through the day; the city tourism office runs free guided heritage walks on schedule.",
      "Card, GCash and ATMs all around the plaza."
  ),
  legs=[
      ("Van or taxi, Laguindingan Airport to Cagayan de Oro city centre", "1 hr", "PHP 200 - 500", 200, 500),
      ("Walk the plaza, cathedral and Divisoria heritage spine", "1 - 2 hrs", "Free", 0, 0),
  ],
  rules=pack("church", "heritage-town"),
  phrases=say("cebuano"),
  guides=[
      ("Cagayan de Oro City Tourism Office", "Free scheduled heritage walks and guide referrals", "City Hall of Cagayan de Oro", 1),
  ])

D("divisoria-night-market-cdo", "Divisoria Night Market and the Cagayan de Oro Food Streets",
  muncity=cdo, province="cagayan-de-oro", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=8.4811, lon=124.6497,
  summary="The best eating street in Northern Mindanao: a nightly market along the Divisoria strip with grilled everything, sinuglaw, and Kagay-anon sweets.",
  fee_label="Free (food pay-as-you-go)", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-amber-900 to-stone-800",
  traffic=350, ret=88, peak=YEAR,
  story=(
      "Divisoria is the long central plaza strip of Cagayan de Oro, and from early evening the night market fills it: grilled pork and chicken by the stick, sinuglaw -- grilled pork belly with kinilaw -- fresh lumpia, and the local sweets of binaki and pastel.",
      "The market is a vendors' association arrangement with the city, and prices are posted and low. It is the cheapest serious eating in the region and the single most reliable thing to do in CDO on any evening.",
      "From 6:00 PM, every night. Friday and Saturday are busiest; Tuesday is the pleasant one."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), 1 hour to Divisoria",
      "No entrance. Food by the stick and the plate, roughly PHP 15 - 150 an item.",
      "Cash in small notes moves fastest; many stalls now take GCash."
  ),
  legs=[
      ("Jeepney or taxi to Divisoria, Cagayan de Oro", "10 - 25 mins", "PHP 15 - 150", 15, 150),
  ],
  rules=pack("market", extra=[
      "Prices are posted. Haggling at a PHP 20 stick is not how this works.",
  ]),
  phrases=say("cebuano-pm"),
  guides=[
      ("Divisoria Vendors Association", "Stall directory and posted pricing", "Divisoria, Cagayan de Oro", 0),
      ("Cagayan de Oro City Tourism Office", "Guided food walks of the Divisoria strip", "City Hall of Cagayan de Oro", 1),
  ])

D("mapawa-nature-park", "Mapawa Nature Park",
  muncity=cdo, province="cagayan-de-oro", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.3794, lon=124.6569,
  summary="A 2,500-hectare private ranch and forest reserve above Cagayan de Oro with a trek to Anahaw Falls, canyoneering and horses.",
  fee_label="PHP 150 Entrance", fee_min=150,
  signal_label="Weak signal in the valley", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-emerald-950 to-lime-800",
  traffic=200, ret=56, peak=DRY,
  story=(
      "Mapawa is a privately held ranch and forest reserve in the hills of Barangay Cugman above the city, about 2,500 hectares of secondary forest, river and grass. The main draw is a two-hour trek up the river to Anahaw Falls, with canyoneering and rappelling on the same system.",
      "The reserve is one of the few large blocks of intact catchment left above Cagayan de Oro, which is why the city's flood history keeps it in the news. Guides are from the surrounding barangays.",
      "Dry season for the canyoneering. The river rises quickly and the park closes the route when it does."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro and up to Brgy. Cugman",
      "PHP 150 entrance; guided trek to Anahaw Falls PHP 400 - 600; canyoneering PHP 1,200 - 1,800; horse riding PHP 300.",
      "Card and GCash at the gate on most days; carry cash as backup."
  ),
  legs=[
      ("Jeepney or taxi, Cagayan de Oro to Brgy. Cugman", "30 mins", "PHP 50 - 200", 50, 200),
      ("Habal-habal or park shuttle up to the Mapawa gate", "30 mins", "PHP 150 - 300", 150, 300),
  ],
  rules=pack("waterfall", "mountain", extra=[
      "Canyoneering is guide-only and the park cancels on rising water. Do not argue with that call.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Mapawa Nature Park Guides", "Falls trekking, canyoneering and rappelling", "Brgy. Cugman, Cagayan de Oro", 1),
  ])

D("divine-mercy-shrine", "Divine Mercy Shrine, El Salvador",
  muncity=el_salvador, province="misamis-oriental", region=R,
  tier="Famous Icon", category="Faith & Pilgrimage",
  lat=8.5667, lon=124.5167,
  summary="A fifty-foot statue of the Divine Mercy on a hill over the Macajalar Bay coast, drawing pilgrims from across the Philippines every Divine Mercy Sunday.",
  fee_label="Free (donation)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-sky-900 to-stone-800",
  traffic=400, ret=62, peak="3,4",
  story=(
      "The shrine at El Salvador was built around a reported apparition in the 1980s and is now the national centre of Divine Mercy devotion in the Philippines. The statue stands about fifty feet on a hilltop, arms out, facing Macajalar Bay, with a chapel and an adoration hall below.",
      "On Divine Mercy Sunday, the week after Easter, the hill holds tens of thousands of pilgrims; buses come from across Mindanao and the Visayas. The rest of the year it is quiet, open and free.",
      "Any weekday for quiet. Divine Mercy Sunday if the devotion is the reason you came -- arrive the night before."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), 30 minutes to El Salvador",
      "Free admission with a donation box; candles and devotional items sold at the gate; parking PHP 50.",
      "Cash at the stalls; ATMs and GCash in El Salvador and Cagayan de Oro."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to El Salvador City", "40 - 50 mins", "PHP 50 - 80", 50, 80),
      ("Tricycle or habal-habal to the shrine hill", "15 mins", "PHP 50 - 100", 50, 100),
  ],
  rules=pack("church", extra=[
      "Modest dress is expected on the hill, shoulders and knees covered.",
      "The adoration chapel is silent. Phones off, not on silent.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Divine Mercy Shrine Pastoral Office", "Devotion schedules, Divine Mercy Sunday logistics", "Brgy. Divine Mercy Hills, El Salvador City", 1),
  ])

D("initao-libertad-caves", "Initao-Libertad Protected Landscape and Seascape",
  muncity=initao, province="misamis-oriental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.5000, lon=124.3167,
  summary="A coastal limestone forest west of Cagayan de Oro with caves, a bat colony, a short beach and a protected reef, almost nobody in it.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-stone-800 to-emerald-800",
  traffic=90, ret=44, peak=DRY,
  story=(
      "The protected landscape covers about 1,400 hectares of coastal limestone forest and seascape along the Macajalar Bay shore in Initao and Libertad -- one of the last stands of lowland karst forest on this coast, with caves, a bat colony and a short public beach.",
      "The DENR runs it with the two municipalities and it is used mostly by school groups and local families. The reef offshore is a protected zone and the forest trails are short and well cut.",
      "Dry season weekdays. Low tide for the shore platform, late afternoon for the bat fly-out."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), 30 minutes to Initao",
      "PHP 50 entrance; PHP 150 - 250 cave guide; PHP 200 cottage; camping PHP 150 per pitch.",
      "Cash only at the gate; GCash in Initao poblacion."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Initao", "1 - 1.25 hrs", "PHP 80 - 120", 80, 120),
      ("Tricycle to the protected landscape gate", "10 mins", "PHP 40 - 70", 40, 70),
  ],
  rules=pack("cave", "sanctuary", "reef", extra=[
      "Do not shine lamps or shout into the bat chamber. The colony is the reason the forest is protected.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("DENR Initao-Libertad Park Rangers", "Cave guiding, forest trails and bat fly-out timing", "Initao-Libertad Protected Landscape Office", 1),
  ])

D("duka-bay-medina", "Duka Bay and the Medina Coast",
  muncity=medina, province="misamis-oriental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.9167, lon=125.0167,
  summary="A sheltered bay on the far eastern Misamis Oriental coast with a coral garden, a giant clam nursery and a beach almost nobody drives to.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-emerald-700",
  traffic=80, ret=50, peak=DRY,
  story=(
      "Duka Bay curls in behind a headland in Medina, far enough east of Cagayan de Oro that the day-trip traffic never arrives. The reef inside the bay has a coral garden and a giant clam nursery, and the water stays flat.",
      "Medina's other draw is the Duka and Gingoog coast's waterfalls inland. The bay operations are small and family-run, and the clam nursery is a barangay-and-DENR arrangement.",
      "March to June for visibility. The bay is usable most of the year because of the headland."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro and east to Medina",
      "PHP 50 environmental fee; PHP 600 - 1,200 boat to the coral garden and clam nursery; PHP 300 - 600 cottage.",
      "Cash only; GCash in Medina poblacion."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Medina", "2.5 - 3 hrs", "PHP 180 - 260", 180, 260),
      ("Tricycle and boat to Duka Bay reef", "15 mins + 15 mins", "PHP 600 - 1,200", 600, 1200),
  ],
  rules=pack("reef", "island", "sanctuary"),
  phrases=say("cebuano"),
  guides=[
      ("Duka Bay Boat Operators, Medina", "Reef and clam nursery boats with snorkel guiding", "Medina Municipal Tourism Desk, Misamis Oriental", 1),
  ])

D("mount-balatukan", "Mount Balatukan Range Natural Park",
  muncity=balingasag, province="misamis-oriental", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=8.8000, lon=124.9000,
  summary="A big wet mossy range on the Misamis Oriental - Agusan border, declared a natural park in 2018, with almost no climbing traffic.",
  fee_label="PHP 200 Permit + guide", fee_min=200,
  signal_label="No signal on the range", signal_good=False,
  difficulty="Expedition", duration="2 - 3 days", gradient="from-green-950 to-emerald-900",
  traffic=40, ret=22, peak="2,3,4,5",
  story=(
      "Balatukan rises to about 2,450 metres behind Balingasag and Gingoog, a long forested range that was declared a natural park in 2018. The upper forest is heavy moss and the range is the watershed for most of eastern Misamis Oriental.",
      "There is barely any climbing infrastructure: a handful of guides from the upland barangays, a DENR register and no fixed camps. Higaonon communities hold ancestral domain across much of the range.",
      "February to May. Outside that the moss forest is saturated and the ridge is in permanent cloud."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro and Balingasag",
      "PHP 200 DENR permit; guide PHP 1,500 - 2,500 per group; porters PHP 800 per day; tribal council courtesy as advised.",
      "Cash only. Withdraw in Cagayan de Oro or Balingasag."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Balingasag", "1.5 hrs", "PHP 100 - 150", 100, 150),
      ("Habal-habal to the upland jump-off", "1 - 1.5 hrs", "PHP 400 - 600", 400, 600),
      ("Guided climb and return", "2 - 3 days", "Guide PHP 1,500 - 2,500 per group", 1500, 2500),
  ],
  rules=pack("mountain", "ancestral", "sanctuary"),
  phrases=say("cebuano-trail"),
  guides=[
      ("DENR Balatukan Range Park Office", "Permits, route briefing and guide referral", "DENR CENRO Gingoog, Misamis Oriental", 1),
  ])

D("sagpulon-falls-jasaan", "Sagpulon Falls, Jasaan",
  muncity=jasaan, province="misamis-oriental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.6333, lon=124.7500,
  summary="A three-tier waterfall in Jasaan's interior with a cold basin, a short walk from the road, and a Jesuit-era stone church in the town below.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="Weak signal at the falls", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-emerald-900 to-teal-700",
  traffic=110, ret=50, peak=WET,
  story=(
      "Sagpulon drops in three tiers through a narrow forested gorge above Jasaan, with a swimmable basin at the lowest. It is the town's own picnic ground, developed with cottages and a staircase.",
      "Jasaan poblacion below holds the Immaculate Conception Church, a Jesuit-era coral-stone building from the 1800s and a declared national historical landmark -- worth the stop on the way up or down.",
      "July to December for volume. Weekday mornings for quiet."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro and east to Jasaan",
      "PHP 30 entrance; PHP 200 - 350 cottage; no guide fee.",
      "Cash only at the falls; GCash and ATMs in Jasaan poblacion."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Jasaan", "1 - 1.25 hrs", "PHP 70 - 110", 70, 110),
      ("Habal-habal to the Sagpulon falls gate", "20 mins", "PHP 80 - 140", 80, 140),
  ],
  rules=pack("waterfall", extra=[
      "The upper tiers have no safe exit from the water. Swim in the lowest basin only.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Jasaan Municipal Tourism Office", "Falls access, cottages and the heritage church", "Jasaan Municipal Hall, Misamis Oriental", 1),
  ])

D("agay-ayan-falls-gingoog", "Agay-ayan Falls and the Gingoog Highlands",
  muncity=gingoog, province="misamis-oriental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.8667, lon=125.1167,
  summary="A tall waterfall in Gingoog's uplands with a cold basin and a cool highland barangay above it, on the back road into Bukidnon.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="Weak signal in the uplands", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-950 to-teal-800",
  traffic=75, ret=46, peak=WET,
  story=(
      "Agay-ayan drops off the Gingoog uplands into a cold plunge pool, reached on a habal-habal ride up a rough road and a short walk. The barangay above it sits high enough to grow vegetables and feel cold at night.",
      "Gingoog is a large city by area with a mountainous interior that almost nobody explores -- Bal-as rock formation, several more falls, and the back route toward the Balatukan range. The falls are the easiest entry point.",
      "July to December for flow. The access road is poor and worse after rain."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Cagayan de Oro and east to Gingoog City",
      "PHP 30 barangay entrance; PHP 200 - 300 habal-habal to the trailhead; PHP 150 table.",
      "Cash only; ATMs and GCash in Gingoog City."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Gingoog City", "2.5 - 3 hrs", "PHP 180 - 250", 180, 250),
      ("Habal-habal up to the Agay-ayan trailhead and walk", "35 mins + 15 mins", "PHP 200 - 300", 200, 300),
  ],
  rules=pack("waterfall"),
  phrases=say("cebuano-trail"),
  guides=[
      ("Gingoog City Tourism Office", "Upland falls access, road conditions and guides", "Gingoog City Hall, Misamis Oriental", 1),
  ])

# ======================================================== ILIGAN CITY =======

D("maria-cristina-falls", "Maria Cristina Falls",
  muncity=iligan, province="iligan-city", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=8.1833, lon=124.2500,
  summary="The twin 98-metre falls on the Agus river that generate power for much of Mindanao, viewed from a bridge inside the hydroelectric complex.",
  fee_label="PHP 75 Entrance", fee_min=75,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-cyan-900 to-emerald-800",
  traffic=560, ret=42, peak=WET,
  story=(
      "Maria Cristina drops about 98 metres in two parallel columns split by a rock -- which is why it is called the twin falls -- carrying the outflow of Lake Lanao down the Agus river. The Agus VI hydroelectric plant at its base is one of the main generators for the Mindanao grid.",
      "That is also the catch: the falls are inside a National Power Corporation facility, and the water is diverted for generation on weekdays. On scheduled days the gates are opened and the falls run at full volume, which is when to come.",
      "Check with the Iligan tourism office for the full-flow schedule -- usually weekends and holidays. Mornings for the rainbow in the spray."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then bus to Iligan City",
      "PHP 75 entrance to the NPC complex and Maria Cristina park; PHP 50 parking; tram to the view bridge PHP 30.",
      "Cash at the gate; card, GCash and ATMs in Iligan City."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Iligan City", "1.5 - 2 hrs", "PHP 160 - 220", 160, 220),
      ("Jeepney or tricycle to the NPC complex gate, Brgy. Ditucalan", "25 - 35 mins", "PHP 50 - 120", 50, 120),
  ],
  rules=pack("waterfall", extra=[
      "This is inside an operating power facility. Stay on the public route and do not photograph the plant equipment.",
      "The flow is managed. If the gates are closed the falls are a trickle, and no one at the gate can change that.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Iligan City Tourism Office", "Full-flow schedules and waterfall circuit guiding", "Iligan City Hall, Lanao del Norte", 1),
  ])

D("tinago-falls-iligan", "Tinago Falls",
  muncity=iligan, province="iligan-city", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=8.1333, lon=124.2667,
  summary="A hidden 73-metre fall at the bottom of a 500-step ravine descent, pouring into a deep blue basin with a cave behind the curtain.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="No signal in the ravine", signal_good=False,
  difficulty="Moderate", duration="2 - 3 hours", gradient="from-cyan-950 to-emerald-800",
  traffic=520, ret=58, peak=YEAR,
  story=(
      "Tinago means hidden in Cebuano, and the falls earn it: nothing is visible from the road, and you reach them down a staircase of around five hundred steps cut into the ravine wall. The 73-metre curtain lands in a deep blue basin with a small cave -- the enchanted cave -- behind the falling water.",
      "The falls sit on the Iligan - Linamon boundary and are managed as a municipal park, with bamboo rafts that take you under the curtain and a staff of barangay wardens. The stair back up is the part nobody warns you about.",
      "Any month -- the flow is reliable. Go early; the basin is small and fills up by mid-morning on weekends."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then bus to Iligan City",
      "PHP 50 entrance; PHP 100 - 150 bamboo raft under the falls; PHP 50 life vest; PHP 250 cottage.",
      "Cash only at the gate; ATMs and GCash in Iligan City."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Iligan City", "1.5 - 2 hrs", "PHP 160 - 220", 160, 220),
      ("Jeepney and habal-habal to the Tinago Falls gate", "30 - 40 mins", "PHP 100 - 200", 100, 200),
      ("Descend roughly 500 steps to the basin", "15 mins down, 25 mins up", "Free", 0, 0),
  ],
  rules=pack("waterfall", extra=[
      "Five hundred steps down means five hundred back up in heat. Do not attempt it with a heart or knee problem.",
      "Life vests are required on the raft that goes under the curtain.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Tinago Falls Park Wardens", "Stair safety, raft operation and vests", "Brgy. Ditucalan / Linamon boundary, Iligan City", 1),
  ])

D("mimbalut-falls", "Mimbalut Falls",
  muncity=iligan, province="iligan-city", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.1667, lon=124.2833,
  summary="A broad curtain fall ten minutes off the Iligan highway with a shallow basin, the easiest of the city's twenty-odd waterfalls to reach.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-emerald-900 to-teal-700",
  traffic=200, ret=52, peak=WET,
  story=(
      "Mimbalut is a wide low fall on a tributary above Iligan, with a shallow boulder basin and cottages built along the bank. It is the one you can do in an hour if you are passing through.",
      "Iligan calls itself the City of Majestic Waterfalls and has more than twenty named falls inside its boundaries, most on the Agus and its tributaries. Mimbalut was heavily damaged by Tropical Storm Sendong in 2011 and was rebuilt afterwards.",
      "July to December for volume. It thins noticeably in April and May."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then bus to Iligan City",
      "PHP 30 entrance; PHP 200 - 350 cottage; no guide fee.",
      "Cash only at the gate; ATMs and GCash in Iligan City."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Iligan City", "1.5 - 2 hrs", "PHP 160 - 220", 160, 220),
      ("Jeepney or tricycle to Brgy. Buru-un and the falls", "20 - 30 mins", "PHP 50 - 100", 50, 100),
  ],
  rules=pack("waterfall"),
  phrases=say("cebuano"),
  guides=[
      ("Mimbalut Falls Caretakers", "Cottages and basin safety watch", "Brgy. Buru-un, Iligan City", 1),
  ])

D("timoga-cold-springs", "Timoga Cold Springs",
  muncity=iligan, province="iligan-city", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.1833, lon=124.2167,
  summary="A row of spring-fed swimming pools on the Iligan coast road, filled continuously from underground springs and cold enough to be a shock.",
  fee_label="PHP 50 - 100 Entrance", fee_min=50,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-cyan-900 to-emerald-800",
  traffic=260, ret=74, peak=YEAR,
  story=(
      "The springs at Timoga rise from the limestone along the Iligan Bay shore and feed a line of pools built right beside the highway, each flushed continuously by its own spring. The water is around 22 C and perfectly clear.",
      "Timoga is Iligan's and Lanao del Norte's communal swimming place -- families, school outings, the lot -- and the pools are run by several small operators side by side, which keeps the price down.",
      "Weekday mornings for quiet; weekends for the full local experience. It never runs out of water."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then bus to Iligan City",
      "PHP 50 - 100 entrance depending on the pool; PHP 200 - 500 cottage; food from the on-site carinderias.",
      "Cash at the gates; ATMs and GCash in Iligan City."
  ),
  legs=[
      ("Bus or van, Cagayan de Oro to Iligan City", "1.5 - 2 hrs", "PHP 160 - 220", 160, 220),
      ("Jeepney along the coast road to Timoga, Brgy. Buru-un", "15 - 25 mins", "PHP 20 - 60", 20, 60),
  ],
  rules=pack("springs"),
  phrases=say("cebuano"),
  guides=[
      ("Timoga Pool Operators Association", "Pool entry, cottages and lifeguard watch", "Timoga, Brgy. Buru-un, Iligan City", 1),
  ])

# ===================================================== LANAO DEL NORTE ======

D("mount-inayawan", "Mount Inayawan Range Natural Park",
  muncity=lala, province="lanao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.9239, lon=123.7897,
  summary="A declared natural park on the Lanao del Norte - Zamboanga border holding one of the last big lowland-to-montane forest blocks in the region, with almost no visitor traffic.",
  fee_label="PHP 100 Permit", fee_min=100,
  signal_label="No signal in the forest", signal_good=False,
  difficulty="Strenuous", duration="2 days", gradient="from-green-950 to-emerald-800",
  traffic=30, ret=22, peak="2,3,4,5",
  story=(
      "The Inayawan range straddles the boundary between Lanao del Norte and the Zamboanga peninsula and was declared a natural park to protect a continuous forest gradient from lowland dipterocarp up to montane -- a sequence that has been cut almost everywhere else in Mindanao.",
      "Subanen communities hold ancestral domain across much of the range, and the park is co-managed with them and the DENR. There is no tourism infrastructure: a register, a guide, and a long walk.",
      "February to May. Arrange everything through the DENR office in advance; turning up is not a plan here."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then bus to Tubod or Lala, Lanao del Norte",
      "PHP 100 DENR permit; guide PHP 1,200 - 2,000 per group; porters by arrangement; no facilities in the park.",
      "Cash only. Withdraw in Iligan or Tubod."
  ),
  legs=[
      ("Bus, Cagayan de Oro or Iligan to Lala, Lanao del Norte", "3 - 4 hrs", "PHP 220 - 320", 220, 320),
      ("Habal-habal to the upland jump-off barangay", "1 hr", "PHP 300 - 500", 300, 500),
      ("Guided trek into the range", "2 days", "Guide PHP 1,200 - 2,000 per group", 1200, 2000),
  ],
  rules=pack("mountain", "ancestral", "sanctuary"),
  phrases=say("cebuano-trail"),
  guides=[
      ("DENR CENRO Tubod, Lanao del Norte", "Permits, route briefing and Subanen guide referral", "CENRO Tubod, Lanao del Norte", 1),
  ])

D("kolambugan-panguil-bay", "Kolambugan Waterfront and Panguil Bay",
  muncity=kolambugan, province="lanao-del-norte", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=8.1167, lon=123.8833,
  summary="A working ferry town on Panguil Bay with a baywalk, a seafood market, and the best crab and shell catch on this side of Mindanao.",
  fee_label="Free (food pay-as-you-go)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-cyan-900 to-amber-800",
  traffic=70, ret=58, peak=YEAR,
  story=(
      "Kolambugan sits on Panguil Bay, the long inlet between Lanao del Norte, Misamis Occidental and Zamboanga del Sur, and has been the ferry crossing to Ozamiz for generations. The bay's shellfish and crab beds supply the whole area.",
      "The baywalk and the market are what there is -- mud crab, blue swimmer, oysters, and the small shells locals call punaw, eaten at the waterfront carinderias. The Panguil Bay Bridge at Tubod has taken much of the ferry traffic, which has made the town quieter.",
      "Early morning when the boats land, or late afternoon for the sunset over the bay."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Iligan and the Lanao del Norte coast road",
      "No entrance. Seafood by weight at market prices, roughly PHP 200 - 600 per kilo depending on the catch; cooked at the waterfront carinderias for a small fee.",
      "Cash. GCash in Kolambugan poblacion."
  ),
  legs=[
      ("Bus or van, Iligan City to Kolambugan", "1.5 - 2 hrs", "PHP 100 - 160", 100, 160),
  ],
  rules=pack("market", extra=[
      "Buy at the landing rather than from a reseller, and ask what is in season -- the crab beds are rested in rotation.",
  ]),
  phrases=say("cebuano-pm"),
  guides=[
      ("Kolambugan Municipal Tourism Desk", "Market hours, boat landings and carinderia referrals", "Kolambugan Municipal Hall, Lanao del Norte", 1),
  ])

D("panguil-bay-bridge", "Panguil Bay Bridge, Tubod",
  muncity=tubod_ldn, province="lanao-del-norte", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=8.0528, lon=123.7906,
  summary="The longest bridge in Mindanao, a 3.17-kilometre crossing of Panguil Bay that replaced a ferry and cut a two-hour trip to seven minutes.",
  fee_label="Free (toll-free)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 hour", gradient="from-sky-900 to-slate-800",
  traffic=90, ret=50, peak=YEAR,
  story=(
      "The Panguil Bay Bridge opened in 2024, running 3.17 kilometres across the bay from Tangub in Misamis Occidental to Tubod in Lanao del Norte -- the longest bridge in Mindanao and the second longest in the Philippines. It replaced a ferry crossing that took the better part of two hours.",
      "For the towns on either side it is less a landmark than a structural change: Ozamiz and Iligan are now within a short drive of each other, and the ferry economy at Kolambugan and Ozamiz has had to adjust. The viewing areas at either approach are the public access.",
      "Late afternoon from the Tubod approach for the light across the bay."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Iligan and the coast road to Tubod",
      "Toll-free to cross. No entrance fee at the viewing areas; stalls at the approaches.",
      "Cash for the stalls; GCash and ATMs in Tubod and Tangub."
  ),
  legs=[
      ("Bus or van, Iligan City to Tubod, Lanao del Norte", "1.5 - 2 hrs", "PHP 100 - 150", 100, 150),
      ("Tricycle to the bridge approach viewing area", "10 mins", "PHP 40 - 70", 40, 70),
  ],
  rules=pack("heritage-town", extra=[
      "The bridge deck is a national highway. Stop only at the designated viewing areas, not on the span.",
      "Walking or cycling the span is not permitted.",
  ]),
  phrases=say("cebuano-pm"),
  guides=[
      ("Tubod Municipal Tourism Desk", "Viewing area access and crossing information", "Tubod Municipal Hall, Lanao del Norte", 1),
  ])

D("lake-nunungan", "Lake Nunungan",
  muncity=nunungan, province="lanao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.7369, lon=123.9906,
  summary="A small upland lake in a remote Maranao municipality in the Lanao del Norte interior, seen by almost no outsiders.",
  fee_label="PHP 50 Community Fee", fee_min=50,
  signal_label="No signal at the lake", signal_good=False,
  difficulty="Strenuous", duration="Full day", gradient="from-emerald-950 to-slate-800",
  traffic=25, ret=26, peak=DRY,
  story=(
      "Nunungan is an interior municipality of Lanao del Norte, mostly Maranao, reached on a long mountain road from Kapatagan. The lake sits in the uplands above the poblacion, small, cold and completely undeveloped.",
      "This is one of the least-visited municipalities in Northern Mindanao and the reasons are road access and, periodically, security. Visits must be arranged with the municipal government, and the honest advice is to confirm conditions the week you intend to travel.",
      "Dry season only, and only after clearing the trip with the LGU and the local police."
  ),
  logistics=(
      "Laguindingan International Airport (CGY), then Iligan, Kapatagan and the interior road",
      "PHP 50 community fee; local guide PHP 500 - 800; no facilities at the lake.",
      "Cash only. The nearest dependable ATM is in Kapatagan or Tubod."
  ),
  legs=[
      ("Bus or van, Iligan City to Kapatagan, Lanao del Norte", "2.5 - 3 hrs", "PHP 180 - 250", 180, 250),
      ("Habal-habal or 4x4 up the interior road to Nunungan", "2 - 3 hrs on rough road", "PHP 600 - 1,200", 600, 1200),
  ],
  rules=pack("lake", "ancestral", extra=[
      "Coordinate with the Nunungan municipal government and the PNP station before travelling. Access is sometimes closed at short notice and the LGU is the only reliable source on the day.",
      "This is a predominantly Maranao Muslim municipality. Dress modestly and do not bring alcohol.",
  ]),
  phrases=say("maranao"),
  guides=[
      ("Nunungan Municipal Government", "Access clearance, local guides and current conditions", "Nunungan Municipal Hall, Lanao del Norte", 1),
  ])

# ==================================================== MISAMIS OCCIDENTAL ====

D("fort-santiago-ozamiz", "Fort Santiago and the Cotta Shrine, Ozamiz",
  muncity=ozamiz, province="misamis-occidental", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=8.1456, lon=123.8406,
  summary="A 1750s Spanish coral-stone fort on Panguil Bay built against Moro raiders, with a shrine to the Immaculate Conception inside its walls.",
  fee_label="PHP 20 Entrance", fee_min=20,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-stone-800 to-emerald-900",
  traffic=130, ret=38, peak=YEAR,
  story=(
      "Fort Santiago -- locally the Cotta -- was built by the Jesuits and Spanish forces from around 1756 of coral stone, as a defensive post on Panguil Bay against raids from the Sulu and Maguindanao sultanates. Its bastions, walls and the old cannon are largely intact.",
      "Inside the walls is a shrine to the Immaculate Conception, built in the 1950s and in active devotional use, which makes the fort a working religious site as well as a monument. Ozamiz was Misamis town, the original seat of the whole Misamis province.",
      "Late afternoon, when the light comes off the bay onto the coral stone."
  ),
  logistics=(
      "Ozamiz Airport (OZC), 15 minutes to the fort; or via the Panguil Bay Bridge from Tubod",
      "PHP 20 entrance; guided interpretation on request at the desk; parking free.",
      "Cash at the gate; card, GCash and ATMs in Ozamiz City."
  ),
  legs=[
      ("Flight to Ozamiz Airport (OZC), or bus via the Panguil Bay Bridge", "Varies", "Varies", 0, 0),
      ("Tricycle, Ozamiz City centre to the Cotta", "10 mins", "PHP 30 - 60", 30, 60),
  ],
  rules=pack("church", "heritage-town", extra=[
      "The coral-stone walls are original and friable. Do not climb on the bastions or the cannon.",
      "The shrine inside is in devotional use. Keep clear during services.",
  ]),
  phrases=say("cebuano-pm"),
  guides=[
      ("Ozamiz City Tourism Office", "Fort interpretation and city heritage circuit", "Ozamiz City Hall, Misamis Occidental", 1),
  ])

D("mount-malindang", "Mount Malindang Range Natural Park and Lake Duminagat",
  muncity=don_vic, province="misamis-occidental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.3167, lon=123.6333,
  summary="An ASEAN Heritage Park of montane and mossy forest behind Ozamiz, with a sacred Subanen crater lake at 1,200 metres at the heart of it.",
  fee_label="PHP 200 Permit + guide", fee_min=200,
  signal_label="No signal in the park", signal_good=False,
  difficulty="Expedition", duration="2 - 3 days", gradient="from-green-950 to-emerald-800",
  traffic=50, ret=24, peak="2,3,4,5",
  story=(
      "The Malindang range rises to about 2,400 metres behind the Misamis Occidental coast and is an ASEAN Heritage Park, holding a forest gradient from lowland through montane to mossy with a long list of endemic species. Lake Duminagat sits in a crater at roughly 1,200 metres inside it.",
      "The lake is sacred to the Subanen, who hold ancestral domain over much of the range and regard it as a dwelling place of spirits; access requires their agreement as well as a DENR permit. Don Victoriano, the upland municipality, is the jump-off and is itself cold vegetable country.",
      "February to May. Arrange the permit and the Subanen clearance well in advance."
  ),
  logistics=(
      "Ozamiz Airport (OZC), then up to Don Victoriano Chiongbian",
      "PHP 200 DENR permit; guide PHP 1,500 - 2,500 per group; porters PHP 800 per day; Subanen council courtesy as advised.",
      "Cash only past Ozamiz. Withdraw in Ozamiz City."
  ),
  legs=[
      ("Flight to Ozamiz (OZC) or bus via the Panguil Bay Bridge", "Varies", "Varies", 0, 0),
      ("Van or habal-habal, Ozamiz to Don Victoriano", "2 - 2.5 hrs uphill", "PHP 200 - 400", 200, 400),
      ("Guided trek to Lake Duminagat and back", "2 - 3 days", "Guide PHP 1,500 - 2,500 per group", 1500, 2500),
  ],
  rules=pack("mountain", "lake", "ancestral", "sanctuary", extra=[
      "Lake Duminagat is a Subanen sacred site. Do not swim in it, do not camp on the rim and follow the ritual the guides observe on arrival.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Mount Malindang PAMB and Subanen Guides", "Permits, council clearance and trek guiding", "DENR PAMB Office, Oroquieta City", 1),
  ])

D("hoyohoy-highland-tangub", "Hoyohoy Highland Adventure Park, Tangub",
  muncity=tangub, province="misamis-occidental", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=8.0900, lon=123.7800,
  summary="A hillside park above Tangub with a long zipline, a sky bridge, and a view down the whole length of Panguil Bay.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-emerald-900 to-sky-900",
  traffic=100, ret=54, peak=DRY,
  story=(
      "Hoyohoy sits on the ridge above Tangub City, looking down on Panguil Bay and the new bridge. The city developed it as an adventure park -- zipline, sky bridge, a cable car and a flower garden -- and it is the best viewpoint in the province.",
      "Tangub brands itself the City of Christmas Symbols and lights the whole poblacion through December, which makes the ridge view at night during that season genuinely unusual.",
      "Dry season afternoons for the bay view; December evenings if you want the Christmas lighting below."
  ),
  logistics=(
      "Ozamiz Airport (OZC), 45 minutes to Tangub; or via the Panguil Bay Bridge",
      "PHP 50 entrance; zipline PHP 300 - 500; sky bridge PHP 100; cable car PHP 200.",
      "Cash at the gate; GCash and ATMs in Tangub City."
  ),
  legs=[
      ("Bus or van, Ozamiz City to Tangub City", "45 - 60 mins", "PHP 60 - 100", 60, 100),
      ("Habal-habal up to the Hoyohoy ridge", "20 - 25 mins", "PHP 100 - 180", 100, 180),
  ],
  rules=pack("mountain", extra=[
      "Weight and health limits on the zipline and cable car are enforced at the desk.",
  ]),
  phrases=say("cebuano-pm"),
  guides=[
      ("Hoyohoy Highland Park Staff", "Ride operation and viewpoint access", "Brgy. Hoyohoy, Tangub City, Misamis Occidental", 1),
  ])

D("baliangao-wetland-park", "Baliangao Protected Landscape and Seascape",
  muncity=baliangao, province="misamis-occidental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.6667, lon=123.7333,
  summary="A mangrove and reef reserve at the north-west tip of Misamis Occidental, with a boardwalk through the mangroves and a protected lagoon behind.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-green-950 to-cyan-800",
  traffic=65, ret=44, peak=DRY,
  story=(
      "The Baliangao reserve covers mangrove, lagoon and reef at the province's north-western corner facing the Sulu Sea, and it protects one of the better remaining mangrove stands on this coast along with a seagrass and coral system offshore.",
      "A boardwalk runs out through the mangroves to a view platform and the lagoon behind holds a fish sanctuary that the barangay patrols. Baliangao is far from anywhere and sees few visitors.",
      "Dry season, high tide for the boardwalk and the lagoon, early morning for birds."
  ),
  logistics=(
      "Ozamiz Airport (OZC) or Dipolog Airport (DPL), then the coast road to Baliangao",
      "PHP 50 entrance; PHP 300 - 600 boat to the lagoon and reef; PHP 200 cottage.",
      "Cash only; GCash in Baliangao poblacion."
  ),
  legs=[
      ("Bus or van, Ozamiz or Oroquieta to Baliangao", "2 - 3 hrs", "PHP 150 - 250", 150, 250),
      ("Tricycle to the wetland park boardwalk", "15 mins", "PHP 50 - 80", 50, 80),
  ],
  rules=pack("marsh", "reef", "sanctuary"),
  phrases=say("cebuano"),
  guides=[
      ("Baliangao Protected Area Rangers", "Boardwalk guiding, lagoon boats and bird identification", "Baliangao Municipal Hall, Misamis Occidental", 1),
  ])

D("misocc-aquamarine-park", "Misamis Occidental Aquamarine Park, Sinacaban",
  muncity=sinacaban, province="misamis-occidental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.1550, lon=123.7689,
  summary="A provincial marine park on Panguil Bay with sea pens, a giant clam nursery and a short reef you can snorkel from the walkway.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-cyan-800 to-emerald-800",
  traffic=95, ret=48, peak=DRY,
  story=(
      "The provincial government built the Aquamarine Park on the Sinacaban shore as a combination of marine sanctuary, clam and fish nursery and public park -- walkways over the water, pens holding rescued and cultured species, and a restocking programme for the bay's reefs.",
      "Panguil Bay has been under heavy fishing pressure for decades, and the park is part of the provincial effort to rebuild it. The staff are from the coastal barangays and the interpretation is straightforward about how depleted the bay is.",
      "Any dry-season day at high tide; mornings for the clearest water over the pens."
  ),
  logistics=(
      "Ozamiz Airport (OZC), 20 minutes to Sinacaban",
      "PHP 50 entrance; PHP 100 snorkel rental; PHP 200 - 400 cottage; boat to the sanctuary PHP 400 - 700.",
      "Cash at the gate; GCash and ATMs in Ozamiz City."
  ),
  legs=[
      ("Bus or van, Ozamiz City to Sinacaban", "20 - 30 mins", "PHP 30 - 60", 30, 60),
      ("Tricycle to the Aquamarine Park gate", "10 mins", "PHP 30 - 60", 30, 60),
  ],
  rules=pack("reef", "sanctuary", extra=[
      "Do not touch or lift anything in the pens. Several of the animals are rescues under rehabilitation.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Misamis Occidental Aquamarine Park Staff", "Nursery interpretation, snorkel guiding and restocking programme", "Brgy. Sinonoc, Sinacaban, Misamis Occidental", 1),
  ])
