"""Davao Region (XI): Davao City, the three Davaos, Davao de Oro,
Davao Occidental, Davao Oriental.

Built around the Davao Gulf, crowned by Mount Apo, and holding the country's
first UNESCO natural World Heritage Site.
"""

from model import D, muncity, pack, say

R = "davao-region"

davao_city   = muncity("davao-city-lgu", "Davao City", "davao-city", "City")

samal        = muncity("samal", "Island Garden City of Samal", "davao-del-norte", "City")
tagum        = muncity("tagum", "Tagum City", "davao-del-norte", "City")
panabo       = muncity("panabo", "Panabo City", "davao-del-norte", "City")

maragusan    = muncity("maragusan", "Maragusan", "davao-de-oro")
monkayo      = muncity("monkayo", "Monkayo", "davao-de-oro")
maco         = muncity("maco", "Maco", "davao-de-oro")
mabini_do    = muncity("mabini-davao-de-oro", "Mabini", "davao-de-oro")

sta_cruz_ds  = muncity("santa-cruz-davao-del-sur", "Santa Cruz", "davao-del-sur")
digos        = muncity("digos", "Digos City", "davao-del-sur", "City")
bansalan     = muncity("bansalan", "Bansalan", "davao-del-sur")
sta_maria_ds = muncity("santa-maria-davao-del-sur", "Santa Maria", "davao-del-sur")

san_isidro_do = muncity("san-isidro-davao-oriental", "San Isidro", "davao-oriental")
cateel       = muncity("cateel", "Cateel", "davao-oriental")
mati         = muncity("mati", "Mati City", "davao-oriental", "City")
caraga_do    = muncity("caraga-davao-oriental", "Caraga", "davao-oriental")
gov_generoso = muncity("governor-generoso", "Governor Generoso", "davao-oriental")
baganga      = muncity("baganga", "Baganga", "davao-oriental")

sarangani_do = muncity("sarangani-davao-occidental", "Sarangani", "davao-occidental")
malita       = muncity("malita", "Malita", "davao-occidental")
jose_abad    = muncity("jose-abad-santos", "Jose Abad Santos", "davao-occidental")

DRY = "1,2,3,4,5,6,11,12"
YEAR = "1,2,3,4,5,6,7,8,9,10,11,12"

# ========================================================== DAVAO CITY ======

D("philippine-eagle-center", "Philippine Eagle Center, Malagos",
  muncity=davao_city, province="davao-city", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=7.1856, lon=125.4136,
  summary="The only place on earth breeding the Philippine Eagle in captivity, in eight hectares of Malagos forest on the slopes of Mount Apo.",
  fee_label="PHP 150 Entrance", fee_min=150,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-green-950 to-emerald-800",
  traffic=700, ret=44, peak=YEAR,
  story=(
      "The centre began in 1987 as a field station of the Philippine Eagle Foundation and achieved the first captive breeding of the species in 1992 -- a bird named Pag-asa, hope. The eagle is the largest in the world by wing surface, needs thousands of hectares per pair, and is critically endangered, with perhaps 400 breeding pairs left in the wild.",
      "The forest around the centre is on the Mount Apo range, within the traditional territory of Bagobo-Tagabawa communities who call the eagle banog and have their own protocols about it. The foundation's forest guard network is largely drawn from upland communities across Mindanao.",
      "Mid-morning, 9:00 to 11:00 AM, when the birds are active and the heat has not yet pushed them to the back of the enclosures."
  ),
  logistics=(
      "Francisco Bangoy International Airport, Davao City (DVO)",
      "PHP 150 adult entrance, PHP 100 student; guided tour included at posted times; the adjacent Malagos Garden Resort charges separately.",
      "Card and GCash accepted at the gate; ATMs in Calinan, 20 minutes away."
  ),
  legs=[
      ("Jeepney or van, Davao City (Bankerohan or Annil) to Calinan", "1 hr", "PHP 60 - 90", 60, 90),
      ("Tricycle or habal-habal, Calinan to Malagos", "20 mins", "PHP 100 - 150", 100, 150),
  ],
  rules=pack("sanctuary", extra=[
      "No flash photography at the eagle enclosures and no tapping the mesh. These are nesting birds with long memories.",
      "Do not bring pets. Raptors react to them and so do the breeding pairs.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Philippine Eagle Foundation Interpreters", "Conservation guiding and breeding-programme talks", "Philippine Eagle Center, Brgy. Malagos", 1),
      ("Calinan Habal-habal Operators", "Transfers between Calinan junction and Malagos", "Calinan public market dispatch", 1),
  ])

D("kadayawan-davao", "Kadayawan sa Dabaw",
  muncity=davao_city, province="davao-city", region=R,
  tier="Famous Icon", category="Indigenous Culture",
  lat=7.0817, lon=125.6239,
  summary="Davao's August thanksgiving festival, built around the eleven indigenous peoples of the city and a fruit harvest that is genuinely the point.",
  fee_label="Free (most events)", fee_min=0,
  signal_label="4G/5G Smart, Globe, DITO", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-amber-800 to-emerald-900",
  traffic=950, ret=80, peak="8", festival=(8, "Kadayawan sa Dabaw"),
  story=(
      "Kadayawan comes from the Dabawenyo greeting madayaw, good or valuable. The modern festival grew out of a 1986 city programme and was built on older harvest thanksgiving practices; it is held in the third week of August, when durian, mangosteen, marang and lanzones all come in at once.",
      "The city recognises eleven indigenous groups -- the Bagobo-Tagabawa, Bagobo-Klata, Obu Manuvu, Ata, Matigsalug, Ovu Manuvu, Maranao, Maguindanaon, Iranun, Kagan and Sama -- and the Indak-Indak street dancing, the Hiyas pageant and the tribal villages at Magsaysay Park are organised with their councils rather than about them.",
      "The third week of August. Book accommodation two months out; the city fills."
  ),
  logistics=(
      "Francisco Bangoy International Airport, Davao City (DVO)",
      "Street events are free. Ticketed grandstand seats for Indak-Indak PHP 300 - 1,000; the fruit and craft stalls at Magsaysay Park are pay-as-you-go.",
      "Card, GCash and ATMs everywhere in the city; carry cash for the fruit stalls."
  ),
  legs=[
      ("Taxi, Grab or jeepney from the airport to the city centre", "20 - 30 mins", "PHP 200 - 350", 200, 350),
      ("Walk the Roxas - San Pedro - Magsaysay Park festival route", "Full day", "Free", 0, 0),
  ],
  rules=pack("market", extra=[
      "The tribal villages are hosted by the communities themselves. Ask before photographing a performer in regalia and buy from the village stall rather than a reseller.",
      "Durian is banned in most hotels, taxis and malls. Eat it at the stall.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Davao City Tourism Operations Office", "Festival schedules, routes and accredited guides", "City Hall of Davao, San Pedro Street", 1),
      ("Kadayawan Tribal Villages (Magsaysay Park)", "Eleven-tribe cultural villages and craft stalls", "Magsaysay Park, Davao City", 1),
  ])

D("eden-nature-park", "Eden Nature Park, Toril",
  muncity=davao_city, province="davao-city", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=7.0167, lon=125.3833,
  summary="A reforested mountain estate 900 metres above Davao, where a logged-over grassland was replanted into 80 hectares of pine and flowers.",
  fee_label="PHP 250 Day Tour", fee_min=250,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-emerald-900 to-lime-800",
  traffic=520, ret=58, peak=YEAR,
  story=(
      "Eden was bare cogon grass left behind by logging when replanting began in the 1970s. What stands now is a deliberate reforestation: rows of Benguet pine, a fern garden, vegetable terraces and a canopy of species that were put there one at a time.",
      "It sits on the lower slopes of the Mount Apo range above Toril, and the garden staff and guides are from the surrounding barangays. The estate is also a working flower and vegetable farm supplying Davao's markets.",
      "Mornings for the cloud sitting below the park; December to February for the coldest, clearest air."
  ),
  logistics=(
      "Francisco Bangoy International Airport, Davao City (DVO), 1 hr 15 mins to the gate",
      "PHP 250 day tour with guided shuttle; PHP 150 entrance only; zipline, sky cycle and sky swing charged separately at PHP 150 - 450 each.",
      "Card and GCash accepted at the main desk."
  ),
  legs=[
      ("Jeepney or van, Davao City to Toril junction", "40 mins", "PHP 30 - 50", 30, 50),
      ("Habal-habal or van, Toril to the Eden gate", "30 - 40 mins uphill", "PHP 250 - 400", 250, 400),
  ],
  rules=pack("farm", extra=[
      "The flower beds and vegetable terraces are production plots. Stay on the paths.",
      "It is 900 metres up and genuinely cold at night. Bring a layer.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Eden Nature Park Guides", "Shuttle-guided estate and reforestation tours", "Brgy. Eden, Toril, Davao City", 1),
  ])

D("bankerohan-durian-market", "Bankerohan Public Market and the Durian Stalls",
  muncity=davao_city, province="davao-city", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=7.0661, lon=125.6031,
  summary="Davao's main wet market at dawn, and the roadside durian row where you are shown how to choose, open and eat one properly.",
  fee_label="Free (fruit by the kilo)", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-amber-900 to-stone-800",
  traffic=280, ret=86, peak="8,9,10,11",
  story=(
      "Bankerohan is the city's oldest and largest public market, sprawling over several blocks by the Davao river. The durian vendors on Magsaysay Avenue and inside the fruit section will cut a fruit open for you to taste before you commit, which is the local etiquette and the only way to buy well.",
      "The market is the city's food supply rather than an attraction: fish from the gulf before 6 AM, highland vegetables from Bukidnon and Kapatagan, and the whole fruit calendar of the region. Varieties worth asking for are Puyat, Arancillo and Duyaya.",
      "Between 5:00 and 7:00 AM for the fish and the vegetable trucks. Durian peaks August to October."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), 20 minutes to Bankerohan",
      "No entrance fee. Durian roughly PHP 80 - 200 per kilo depending on variety and season; opened and eaten at the stall at no extra charge.",
      "Cash. Most vendors take GCash but small notes move faster."
  ),
  legs=[
      ("Jeepney or taxi to Bankerohan terminal", "15 - 25 mins", "PHP 15 - 150", 15, 150),
  ],
  rules=pack("market", extra=[
      "Taste before buying is offered, not demanded. Accept the slice and then buy.",
      "Durian is banned in hotels, malls, taxis and on aircraft. Finish it at the stall or have it vacuum-packed.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Bankerohan Fruit Vendors Association", "Variety selection, opening and vacuum packing", "Magsaysay Avenue fruit section, Davao City", 0),
      ("Davao City Tourism Operations Office", "Guided market and food walks", "City Hall of Davao", 1),
  ])

D("peoples-park-davao", "People's Park, Davao City",
  muncity=davao_city, province="davao-city", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=7.0686, lon=125.6103,
  summary="A city park in the middle of Davao filled with Kublai Millan's bronze and concrete figures of the region's indigenous peoples, free and open at dawn.",
  fee_label="Free", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-emerald-900 to-amber-800",
  traffic=330, ret=72, peak=YEAR,
  story=(
      "The park opened in 2007 on the site of the old PTA grounds and was built around sculptural work by the Davao artist Kublai Ponce-Millan -- durian-shaped domes, a rainforest water feature, and figures representing the Bagobo, Mandaya, Manobo and other peoples of the region at a scale that dwarfs the people walking past them.",
      "It functions as Davao's commons: morning exercise groups, students, families at dusk. The indigenous figures are the city's most public statement about who it considers itself to be, and they are deliberately in the civic centre rather than in a museum.",
      "6:00 to 8:00 AM or after 5:00 PM. The park closes for a midday break -- check the posted hours."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), 20 minutes to the city centre",
      "Free admission. Closed for a cleaning break in the early afternoon; hours are posted at the gate.",
      "Nothing to pay; card, GCash and ATMs all around it."
  ),
  legs=[
      ("Jeepney, taxi or walk from the Davao city centre", "5 - 20 mins", "PHP 15 - 120", 15, 120),
  ],
  rules=pack("heritage-town", extra=[
      "Do not climb on the sculptures. Several have been damaged by people posing on them.",
      "It is a public park used by residents at dawn and dusk. Keep the exercise paths clear.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Davao City Tourism Operations Office", "City walking circuits including People's Park", "City Hall of Davao", 1),
  ])

D("museo-dabawenyo", "Museo Dabawenyo",
  muncity=davao_city, province="davao-city", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=7.0656, lon=125.6089,
  summary="Davao's city museum in the old provincial courthouse: the eleven tribes, the Japanese abaca era, the war, and the city's own complicated record, free of charge.",
  fee_label="Free", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-stone-800 to-amber-900",
  traffic=140, ret=34, peak=YEAR,
  story=(
      "The museum occupies the 1950s provincial courthouse on Pichon Street and was opened as a city museum in 2008. Its galleries run from the indigenous peoples of the gulf through the Spanish and American periods, the large pre-war Japanese abaca plantation community in Davao, the 1945 fighting, and into the city's post-war growth.",
      "The Japanese gallery is the unusual one: before the war Davao had one of the largest Japanese settler populations in Southeast Asia, and the museum treats that history and its violent end directly rather than skipping it.",
      "Any weekday. It is small enough for an hour and free, which makes it the right first stop in the city."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), 20 minutes to Pichon Street",
      "Free admission. Closed Sundays and public holidays; guided tours on request at the desk.",
      "Nothing to pay. ATMs and card acceptance all around the area."
  ),
  legs=[
      ("Jeepney or taxi to Pichon Street, Davao City centre", "15 - 25 mins", "PHP 15 - 150", 15, 150),
  ],
  rules=pack("museum"),
  phrases=say("cebuano"),
  guides=[
      ("Museo Dabawenyo Curatorial Staff", "Gallery interpretation and city history talks", "Pichon Street, Davao City", 1),
  ])

D("lon-wa-buddhist-temple", "Lon Wa Buddhist Temple",
  muncity=davao_city, province="davao-city", region=R,
  tier="Hidden Gem", category="Faith & Pilgrimage",
  lat=7.1019, lon=125.6267,
  summary="The largest Buddhist temple in Mindanao, built by Davao's Chinese community, with a white jade Buddha and a working monastery behind it.",
  fee_label="Free (donation)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 hour", gradient="from-amber-800 to-stone-800",
  traffic=110, ret=40, peak=YEAR,
  story=(
      "Lon Wa was founded in the 1960s by Davao's Chinese-Filipino community and is the principal Buddhist temple in Mindanao. The main hall holds a white jade Buddha brought from abroad, and the complex includes a monastery, an ancestral hall and a school.",
      "Davao's Chinese community goes back to the pre-Spanish trade along the gulf and grew with the abaca and hemp economy. The temple is one of the few places in the city where that history is visible rather than inferred.",
      "Mornings. Chinese New Year and Vesak are the busiest and most interesting days to be there."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), 20 minutes to Cabaguio Avenue",
      "Free admission with a donation box. Incense and offerings sold at the gate.",
      "Cash for offerings; GCash and ATMs nearby."
  ),
  legs=[
      ("Jeepney or taxi, Davao City centre to Cabaguio Avenue", "15 - 20 mins", "PHP 15 - 130", 15, 130),
  ],
  rules=pack("church", extra=[
      "Remove shoes where marked before entering the main hall.",
      "Walk clockwise around the hall and do not step over or in front of someone who is prostrating.",
      "The monastery behind the hall is a residence, not part of the visit.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Lon Wa Temple Caretakers", "Temple orientation and festival dates", "Cabaguio Avenue, Davao City", 0),
  ])

D("tamayong-prayer-mountain", "Tamayong Prayer Mountain",
  muncity=davao_city, province="davao-city", region=R,
  tier="Hidden Gem", category="Faith & Pilgrimage",
  lat=7.1897, lon=125.3444,
  summary="A terraced hillside retreat above Calinan with a long stair to a cross, a cool view over the Davao plain, and a steady stream of pilgrims.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="Weak signal on the upper terraces", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-900 to-stone-800",
  traffic=130, ret=56, peak="2,3,4,12",
  story=(
      "The site sits in Tamayong above Calinan and was developed by the Kingdom of Jesus Christ as a retreat and prayer ground, laid out in terraces and gardens with a long stair rising to a hilltop cross. It draws pilgrim groups from across Mindanao, particularly in Lent.",
      "The hillside is on the Mount Apo foothills, and the climb is the attraction as much as the devotion -- the whole Davao plain and the gulf open up behind you on the way up.",
      "Early morning for the cool and the view. Holy Week is crowded; December is quiet and clear."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then Calinan",
      "PHP 50 entrance and maintenance fee; parking PHP 50; no guide charge.",
      "Cash only at the gate; ATMs in Calinan."
  ),
  legs=[
      ("Jeepney or van, Davao City to Calinan", "1 hr", "PHP 60 - 90", 60, 90),
      ("Habal-habal, Calinan to Tamayong", "25 mins", "PHP 120 - 200", 120, 200),
  ],
  rules=pack("church", "mountain", extra=[
      "This is a religious retreat first. Keep noise down near groups at prayer on the terraces.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Tamayong Site Caretakers", "Grounds access, stair safety and service times", "Brgy. Tamayong, Calinan, Davao City", 0),
  ])

D("mount-talomo", "Mount Talomo",
  muncity=davao_city, province="davao-city", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=7.0056, lon=125.3375,
  summary="Mount Apo's steep neighbour, climbed from Davao City itself, with a mossy summit forest and a traverse to Apo for people who want the hard version.",
  fee_label="PHP 200 Registration", fee_min=200,
  signal_label="No signal above the treeline", signal_good=False,
  difficulty="Strenuous", duration="2 days", gradient="from-green-950 to-emerald-800",
  traffic=90, ret=36, peak="2,3,4,5",
  story=(
      "Talomo rises to about 2,674 metres on Davao City's own territory, part of the Mount Apo Natural Park complex. It is steeper and wetter than Apo, with a long section of moss forest and far fewer climbers -- most of the traffic is people doing the Talomo-Apo traverse.",
      "The mountain is the city's main watershed and the trails pass through Bagobo-Tagabawa and Obu Manuvu areas. Guides are from the upland barangays and registration goes through the city's environment office.",
      "February to May. Outside that the moss forest is permanently wet and the traverse is miserable."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO); jump-off in Davao City's upland barangays",
      "PHP 200 registration; PHP 1,500 - 2,500 guide per group; porters PHP 800 - 1,000 per day; medical certificate required by the city for the traverse.",
      "Cash only past the jump-off. Withdraw in Davao City or Calinan."
  ),
  legs=[
      ("Jeepney and habal-habal, Davao City to the upland jump-off", "1.5 - 2 hrs", "PHP 300 - 500", 300, 500),
      ("Guided climb to the summit and back", "2 days", "Guide PHP 1,500 - 2,500 per group", 1500, 2500),
  ],
  rules=pack("mountain", "ancestral"),
  phrases=say("cebuano-trail"),
  guides=[
      ("Davao City Environment and Natural Resources Office", "Climb registration and traverse clearance", "CENRO, City Hall of Davao", 1),
      ("Talomo Upland Barangay Guides", "Accredited summit and traverse guiding with porters", "Davao City upland jump-off barangays", 1),
  ])

# ====================================================== DAVAO DEL NORTE =====

D("monfort-bat-sanctuary", "Monfort Bat Sanctuary, Samal",
  muncity=samal, province="davao-del-norte", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=7.0719, lon=125.7147,
  summary="A limestone cave on Samal holding the largest known colony of Geoffroy's rousette fruit bats in the world, packed at over 600 bats per square metre.",
  fee_label="PHP 100 Entrance", fee_min=100,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-stone-900 to-amber-900",
  traffic=330, ret=36, peak=YEAR,
  story=(
      "The cave sits on land the Monfort family has kept as a sanctuary rather than mining for guano. A Guinness-recognised count put roughly 1.8 million Geoffroy's rousette bats in five chambers, at a density above 600 bats per square metre -- the largest known colony of the species anywhere.",
      "The bats are the pollinators and seed dispersers for a large part of Samal and the Davao gulf coast, which is the sanctuary's actual argument for existing. Viewing is from railed openings; nobody goes into the chambers.",
      "Any time of day -- the colony is in the cave around the clock. Late afternoon adds the fly-out."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then the Sasa or Km 11 ferry to Samal",
      "PHP 100 entrance; guided viewing included; no charge for the fly-out.",
      "Cash at the gate; GCash in Babak and Samal town centres."
  ),
  legs=[
      ("Ferry, Sasa or Km 11 wharf, Davao City to Samal", "10 - 15 mins", "PHP 20 - 100 (with vehicle)", 20, 100),
      ("Multicab or habal-habal to Brgy. Tambo, Babak District", "20 - 30 mins", "PHP 100 - 200", 100, 200),
  ],
  rules=pack("cave", "sanctuary", extra=[
      "No flash, no shouting and no clapping. A panicked colony crushes its own pups against the roof.",
      "Stay behind the rails at the cave openings; entering the chambers is prohibited.",
      "Guano dust is an irritant and a histoplasmosis risk. Wear the mask they offer.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Monfort Bat Sanctuary Guides", "Colony viewing, bat ecology and fly-out timing", "Brgy. Tambo, Babak, Island Garden City of Samal", 1),
  ])

D("talikud-island", "Talikud Island",
  muncity=samal, province="davao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.9625, lon=125.6611,
  summary="The small island behind Samal, with the best coral wall in the Davao Gulf, two quiet white beaches and no road worth the name.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="Weak signal on the west side", signal_good=False,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-emerald-700",
  traffic=240, ret=68, peak=DRY,
  story=(
      "Talikud means at the back, which is what it is -- the island behind Samal, reached by a separate ferry from Sta. Ana wharf. Its west side drops into a coral wall at Dayang and Coral Garden that is the gulf's best diving and snorkelling.",
      "The island has a few hundred households, mostly fishing, and the beaches at Dayang and Isla Reta are run by small family operations rather than resorts. The marine sanctuary at Coral Garden is patrolled by Bantay Dagat volunteers from the barangay.",
      "March to June for flat water and visibility. Take the first ferry out; the last one back leaves early."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then Sta. Ana Wharf, Davao City",
      "PHP 50 environmental fee; ferry PHP 100 each way; PHP 300 - 600 day-use at a beach; PHP 800 - 1,500 boat to the Coral Garden sanctuary.",
      "Cash only on the island. Withdraw in Davao City before boarding."
  ),
  legs=[
      ("Passenger ferry, Sta. Ana Wharf, Davao City to Talikud (Sta. Cruz)", "45 - 60 mins", "PHP 100", 100, 100),
      ("Habal-habal or boat to Dayang, Isla Reta or Coral Garden", "15 - 30 mins", "PHP 150 - 800", 150, 800),
  ],
  rules=pack("island", "reef", extra=[
      "Ferry schedules are few and weather-dependent. Confirm the last return time before you leave the wharf.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Talikud Boatmen and Bantay Dagat", "Sanctuary boats, snorkel guiding and reef patrol", "Sta. Cruz Wharf, Talikud Island", 1),
  ])

D("hagimit-falls-samal", "Hagimit Falls, Samal",
  muncity=samal, province="davao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.0342, lon=125.7042,
  summary="A chain of small spring-fed cascades and shallow pools in Samal's interior, the island's only freshwater swimming and a relief from the salt.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="Weak signal", signal_good=False,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-emerald-900 to-teal-700",
  traffic=170, ret=58, peak=DRY,
  story=(
      "Hagimit is named for the hagimit tree that grows along the stream. The falls are low and broad rather than dramatic -- a series of one- and two-metre drops into clear pools over pale rock, fed by springs rather than runoff, so they run all year.",
      "The site is a municipal park with cottages and a barangay staff, and it is where Samal's own families go on a Sunday. The stream feeds down to the coast through smallholder coconut land.",
      "Weekday mornings. On weekends and holidays the pools are full of local families, which is pleasant but not quiet."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then the Sasa or Km 11 ferry to Samal",
      "PHP 50 entrance; PHP 300 - 600 cottage; PHP 100 table.",
      "Cash only at the park; GCash in Samal town centres."
  ),
  legs=[
      ("Ferry, Sasa or Km 11 wharf to Samal", "10 - 15 mins", "PHP 20 - 100", 20, 100),
      ("Multicab or habal-habal to Brgy. Hagimit, Samal", "25 - 35 mins", "PHP 120 - 250", 120, 250),
  ],
  rules=pack("waterfall", extra=[
      "The pools are shallow and the rock lips are slick. No diving.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Hagimit Falls Park Staff", "Park entry, cottages and pool safety watch", "Brgy. Hagimit, Island Garden City of Samal", 1),
  ])

D("kaputian-beach-samal", "Kaputian Beach and the Samal South Coast",
  muncity=samal, province="davao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.9372, lon=125.7067,
  summary="Samal's southern district, where the island's whitest sand is a public beach park rather than a resort frontage.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-amber-700",
  traffic=200, ret=66, peak=DRY,
  story=(
      "Kaputian, from puti meaning white, is the southern district of Samal, and the district beach park there is the best public sand on the island -- the same shoreline the big resorts occupy further north, without the gate price.",
      "The park is run by the city with the barangay, and the food is from the carinderias behind the sand. Offshore the water drops into the gulf, which is deep: Samal sits on the edge of a trench.",
      "Dry season weekdays. March to June for calm gulf water."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then the Sasa or Km 11 ferry to Samal",
      "PHP 50 entrance; PHP 300 - 700 cottage; PHP 150 table.",
      "Cash only at the park; GCash in Kaputian poblacion."
  ),
  legs=[
      ("Ferry, Sasa or Km 11 wharf to Samal", "10 - 15 mins", "PHP 20 - 100", 20, 100),
      ("Multicab or van, Babak to Kaputian District", "1 - 1.5 hrs", "PHP 100 - 180", 100, 180),
  ],
  rules=pack("reef", extra=[
      "The shelf drops away quickly. Swim between the marked buoys.",
      "Glass and single-use plastic are not allowed on the sand.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Kaputian District Beach Park Staff", "Cottages, lifeguard watch and boat referrals", "Kaputian District, Island Garden City of Samal", 1),
  ])

D("hijo-banana-beach-tagum", "Hijo Plantation and Banana Beach, Tagum",
  muncity=tagum, province="davao-del-norte", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=7.3903, lon=125.8389,
  summary="A working banana and coconut plantation on the Hijo river mouth that runs farm tours, a mangrove river cruise and a grey-sand beach on the gulf.",
  fee_label="PHP 200 Day Pass", fee_min=200,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-lime-900 to-emerald-800",
  traffic=180, ret=54, peak=DRY,
  story=(
      "Hijo has been a plantation since the early twentieth century -- abaca first, then coconut, then Cavendish banana for export, which is still what most of Davao del Norte's lowland does. The estate opened part of itself to visitors with a farm tram, a packing-house tour and the beach at the river mouth.",
      "The plantation tour is the clearest explanation anywhere in the region of how the banana export chain actually works, from tissue culture to the carton. The mangrove cruise up the Hijo covers the river the plantation grew along.",
      "Dry season. The packing house runs on weekdays, so a weekday visit sees the line working."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), 1 hour to Tagum City",
      "PHP 200 day pass; farm tram tour PHP 150 - 300; river cruise PHP 300 - 500; beach cottages PHP 400 - 800.",
      "Card and GCash accepted at the estate desk."
  ),
  legs=[
      ("Bus or van, Davao City (Ecoland) to Tagum City", "1 - 1.5 hrs", "PHP 110 - 160", 110, 160),
      ("Tricycle or van, Tagum to Brgy. Madaum and the estate gate", "25 mins", "PHP 120 - 250", 120, 250),
  ],
  rules=pack("farm", "marsh", extra=[
      "The packing house is a food facility. Hairnets and shoe dips are required and not optional.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Hijo Estate Farm Tour Guides", "Plantation tram, packing-house and river cruise guiding", "Brgy. Madaum, Tagum City", 1),
      ("Tagum City Tourism Office", "Bookings and city itineraries", "Tagum City Hall, Davao del Norte", 1),
  ])

D("panabo-mangrove-park", "Panabo Mangrove Park and Kayaking",
  muncity=panabo, province="davao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.2925, lon=125.6836,
  summary="A rehabilitated mangrove stand on the gulf north of Davao with a boardwalk and kayak channels, built by the city on reclaimed fishpond land.",
  fee_label="PHP 50 + kayak PHP 150", fee_min=50,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-green-950 to-cyan-800",
  traffic=110, ret=52, peak=DRY,
  story=(
      "Most of the Davao gulf's mangrove was cut for fishponds in the 1970s and 80s. Panabo's park is a reversal: abandoned pond land replanted with bakhaw and api-api, now thick enough to paddle through on channels cut along the old dikes.",
      "The planting and the patrol are barangay work, and the park is one of the few places where you can see what the gulf coast looked like before the ponds. Kingfishers, egrets and mudskippers are the easy wins.",
      "Early morning or an hour before sunset, at high tide so the channels are paddleable."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), 45 minutes to Panabo",
      "PHP 50 entrance; PHP 150 kayak per person per hour; PHP 300 guided paddle.",
      "Cash only at the desk; GCash in Panabo City proper."
  ),
  legs=[
      ("Bus or van, Davao City (Ecoland) to Panabo City", "45 - 60 mins", "PHP 70 - 110", 70, 110),
      ("Tricycle to the mangrove park", "15 mins", "PHP 50 - 90", 50, 90),
  ],
  rules=pack("marsh", extra=[
      "Paddle at high tide only; at low tide the channels are mud and the kayaks damage the roots.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Panabo Mangrove Park Rangers", "Boardwalk guiding, kayak hire and bird identification", "Panabo City Tourism Office, Davao del Norte", 1),
  ])

# ======================================================== DAVAO DE ORO ======

D("tagbibinta-falls-maragusan", "Tagbibinta Falls, Maragusan",
  muncity=maragusan, province="davao-de-oro", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.3056, lon=126.1167,
  summary="A tall single-drop waterfall in Maragusan's highland valley, one of a dozen within an hour of the same small town.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="Weak signal in the valley", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-950 to-teal-700",
  traffic=95, ret=48, peak="6,7,8,9,10,11,12",
  story=(
      "Maragusan sits in a cool upland basin ringed by the Mount Candalaga massif, and the rivers coming off it have cut waterfalls on every side -- Tagbibinta, Marangig, Haven's and more. Tagbibinta is the tall thin one, dropping clear of the rock into a cold plunge pool.",
      "The valley is Mansaka and Mandaya country, and the falls sit within ancestral domain. Maragusan's tourism office works through the barangay and tribal councils for access, and the guides are from the communities above the falls.",
      "July to December for full flow. The valley is at altitude and genuinely cold at night."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then bus to Maragusan via Nabunturan",
      "PHP 30 entrance; PHP 200 - 300 guide; PHP 150 cottage.",
      "Cash only at the falls; GCash and an ATM in Maragusan poblacion."
  ),
  legs=[
      ("Bus or van, Davao City to Nabunturan or Mawab", "2.5 - 3 hrs", "PHP 200 - 280", 200, 280),
      ("Van or jeep up to Maragusan", "1 - 1.5 hrs", "PHP 100 - 150", 100, 150),
      ("Habal-habal and short trek to the falls", "25 mins + 20 mins walk", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("waterfall", "ancestral"),
  phrases=say("cebuano-trail"),
  guides=[
      ("Maragusan Tourism and Mansaka Trail Guides", "Waterfall circuit guiding with tribal council clearance", "Maragusan Municipal Tourism Office, Davao de Oro", 1),
  ])

D("marangig-falls-maragusan", "Marangig Falls",
  muncity=maragusan, province="davao-de-oro", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.2944, lon=126.1300,
  summary="A broad multi-step waterfall in the same Maragusan valley, with a wide shallow basin that is the better swim of the two.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="No signal at the falls", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-teal-900 to-emerald-800",
  traffic=85, ret=50, peak="6,7,8,9,10,11,12",
  story=(
      "Marangig steps down in wide shelves rather than one drop, which makes it the swimming falls of the Maragusan group -- a shallow upper basin you can stand in and a deeper pool below.",
      "Access is a short river walk from the road through smallholder coffee and abaca, and the land it crosses belongs to families in the barangay. The small entrance fee is theirs.",
      "July to December. Do not attempt the river crossing after heavy rain upstream."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then bus and van to Maragusan",
      "PHP 30 entrance; PHP 200 guide; PHP 150 table.",
      "Cash only; withdraw in Maragusan poblacion or Nabunturan."
  ),
  legs=[
      ("Bus and van, Davao City to Maragusan", "4 - 4.5 hrs total", "PHP 300 - 430", 300, 430),
      ("Habal-habal and river walk to Marangig", "20 mins + 20 mins", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("waterfall", extra=[
      "The approach crosses the river twice. Turn back if the water is above the knee and brown.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Brgy. Marangig Guides, Maragusan", "River-walk guiding and basin safety watch", "Maragusan Municipal Tourism Office", 1),
  ])

D("mount-candalaga", "Mount Candalaga",
  muncity=maragusan, province="davao-de-oro", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=7.3500, lon=126.1000,
  summary="The massif above Maragusan, a multi-day climb through mossy forest to a ridge of peaks with the whole Compostela valley below.",
  fee_label="PHP 200 Permit + guide", fee_min=200,
  signal_label="No signal on the mountain", signal_good=False,
  difficulty="Expedition", duration="2 - 3 days", gradient="from-green-950 to-stone-800",
  traffic=45, ret=26, peak="2,3,4,5",
  story=(
      "Candalaga is a complex of peaks rather than a single summit, rising to around 2,300 metres above the Maragusan basin, and it is the source of every waterfall in the valley. The upper forest is dense moss and dwarf growth.",
      "The massif is Mansaka and Mandaya ancestral domain and a declared watershed; climbing needs both LGU registration and the tribal council's agreement, with guides from the communities on the approach ridges.",
      "February to May. The ridge is in cloud and the leeches are relentless outside that window."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then bus and van to Maragusan",
      "PHP 200 LGU permit; PHP 2,000 - 3,000 guide for the traverse; porters PHP 800 per day; tribal council courtesy fee as set by the council.",
      "Cash only. Withdraw in Nabunturan; Maragusan's ATM is unreliable."
  ),
  legs=[
      ("Bus and van, Davao City to Maragusan", "4 - 4.5 hrs", "PHP 300 - 430", 300, 430),
      ("Habal-habal to the upland jump-off barangay", "40 mins", "PHP 250 - 400", 250, 400),
      ("Guided climb and return", "2 - 3 days", "Guide PHP 2,000 - 3,000 per group", 2000, 3000),
  ],
  rules=pack("mountain", "ancestral"),
  phrases=say("cebuano-trail"),
  guides=[
      ("Maragusan Mountaineers and Mansaka Guides", "Accredited multi-day summit guiding", "Maragusan Municipal Tourism Office, Davao de Oro", 1),
  ])

D("mount-diwata-diwalwal", "Mount Diwata and the Diwalwal Gold Rush",
  muncity=monkayo, province="davao-de-oro", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=7.8600, lon=126.1000,
  summary="The mountain that drew tens of thousands of small-scale miners after 1983, still worked by hand, and the most complicated place to visit in the region.",
  fee_label="Permit required (no fixed fee)", fee_min=0,
  signal_label="Weak signal in the settlement", signal_good=False,
  difficulty="Strenuous", duration="Full day", gradient="from-stone-900 to-amber-900",
  traffic=40, ret=22, peak=DRY,
  story=(
      "Gold was found on Mount Diwata in 1983 and within a few years the ridge held one of the densest small-scale mining settlements in Asia -- tunnels dug by hand, ball mills running on the slope, and a town built vertically out of timber and tarpaulin. The site has been through armed disputes, government takeovers, tunnel collapses and mercury contamination of the Naboc river downstream.",
      "It is a living industrial settlement, not a museum, and it is the clearest place in the Philippines to understand what small-scale gold mining actually is: the labour, the mercury, the economics and the cost. Visits require permission and a local escort, and are sometimes refused outright.",
      "Dry season only, and only with the municipality's clearance arranged well in advance."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then bus to Monkayo",
      "No tourist fee. Entry is by permission of the Monkayo LGU and the barangay; expect to pay a local escort PHP 800 - 1,500 for the day.",
      "Cash only. Bring everything you need -- prices on the mountain are high and supply is irregular."
  ),
  legs=[
      ("Bus, Davao City (Ecoland) to Monkayo", "3.5 - 4 hrs", "PHP 280 - 360", 280, 360),
      ("Habal-habal up the Diwalwal road with an escort", "1.5 - 2 hrs on rough road", "PHP 500 - 900", 500, 900),
  ],
  rules=pack("wartime", extra=[
      "Do not enter any tunnel. They are unshored, unventilated and they collapse.",
      "Do not photograph faces, tunnel mouths or processing areas without explicit permission; there are legal and safety reasons people refuse.",
      "Mercury and cyanide are in use in the open. Do not handle tailings, ore or equipment.",
      "Clear the visit with the Monkayo LGU and go with a local escort. Access is closed without notice.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Monkayo Municipal Tourism and Mining Desk", "Access clearance, escort referral and safety briefing", "Monkayo Municipal Hall, Davao de Oro", 1),
  ])

D("mainit-hot-spring-maco", "Mainit Hot Spring, Maco",
  muncity=maco, province="davao-de-oro", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.3700, lon=125.8800,
  summary="A hot spring complex in Maco's foothills where the water comes out above 50 C and is cooled through a chain of pools before you get in.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-amber-900 to-stone-800",
  traffic=120, ret=66, peak=YEAR,
  story=(
      "Mainit means hot, and the source here is genuinely too hot to enter -- the water is run through a sequence of pools, each cooler than the last, which is how the complex is laid out. The heat is geothermal, from the same volcanic system that built the Compostela valley.",
      "The springs have been a local bathing place for generations and were developed into a municipal and privately-run complex. Maco families come for the soak; visitors mostly arrive as a stop on the way to Maragusan.",
      "Early morning or evening, when the air is cool enough to make a hot soak pleasant."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then bus toward Maco",
      "PHP 50 entrance; PHP 200 - 400 cottage; private pool rental PHP 500 - 1,000.",
      "Cash only at the gate; GCash in Maco poblacion."
  ),
  legs=[
      ("Bus or van, Davao City (Ecoland) to Maco", "2 - 2.5 hrs", "PHP 160 - 230", 160, 230),
      ("Habal-habal to the hot spring complex", "20 - 30 mins", "PHP 120 - 200", 120, 200),
  ],
  rules=pack("hotspring"),
  phrases=say("cebuano"),
  guides=[
      ("Maco Municipal Tourism Desk", "Pool temperatures, cottage booking and safety", "Maco Municipal Hall, Davao de Oro", 1),
  ])

D("lake-leonard-maco", "Lake Leonard",
  muncity=maco, province="davao-de-oro", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.3700, lon=125.9500,
  summary="A crater lake in Maco's uplands, cold, deep and almost always empty, with a mining road for access and a rim trail around it.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="No signal at the lake", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-950 to-slate-800",
  traffic=55, ret=40, peak=DRY,
  story=(
      "Lake Leonard sits in a volcanic depression in the hills above Maco, ringed by forest and fed by rain and seepage rather than a river. It is cold, deep and still, and the rim trail takes about two hours.",
      "The approach is a mining-company road, which is the uncomfortable fact about the place: the lake is beautiful and the catchment is in an active mineral district. Barangay guides handle access and the LGU keeps a visitor register.",
      "Dry season. The access road is impassable after sustained rain."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then bus to Maco",
      "PHP 30 barangay fee; PHP 300 - 500 guide; no facilities at the lake.",
      "Cash only. Carry water and food in."
  ),
  legs=[
      ("Bus or van, Davao City to Maco", "2 - 2.5 hrs", "PHP 160 - 230", 160, 230),
      ("Habal-habal up the upland road to the lake", "1 hr on rough road", "PHP 400 - 600 roundtrip", 400, 600),
  ],
  rules=pack("lake", extra=[
      "The access crosses active mining concession roads. Follow the guide and stay off haul routes.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Maco Upland Barangay Guides", "Access arrangement and rim trail guiding", "Maco Municipal Tourism Desk, Davao de Oro", 1),
  ])

D("mabini-coast-davao-de-oro", "Mabini Coast and Pindasan Reef",
  muncity=mabini_do, province="davao-de-oro", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.3081, lon=125.8167,
  summary="Davao de Oro's short stretch of Davao Gulf coast, with a protected reef off Pindasan and a handful of family-run cottages and nothing else.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-emerald-700",
  traffic=70, ret=52, peak=DRY,
  story=(
      "Mabini is the only coastal municipality of an otherwise inland province, a narrow strip on the Davao Gulf opposite Samal. The reef off Pindasan and the nearby islets is a municipal marine protected area with better coral than its obscurity suggests.",
      "The boats are from the fishing barangays and the beach operations are family-scale. It is the gulf coast without the Samal ferry queue.",
      "March to June for flat gulf water and visibility on the reef."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then bus toward Mabini, Davao de Oro",
      "PHP 50 environmental fee; PHP 800 - 1,500 boat to the reef and islets; PHP 300 - 500 cottage.",
      "Cash only; GCash in Mabini poblacion."
  ),
  legs=[
      ("Bus or van, Davao City (Ecoland) toward Mabini", "2 - 2.5 hrs", "PHP 150 - 220", 150, 220),
      ("Tricycle and boat to Pindasan reef", "20 mins + 20 mins", "PHP 800 - 1,500", 800, 1500),
  ],
  rules=pack("reef", "island"),
  phrases=say("cebuano"),
  guides=[
      ("Mabini Bantay Dagat and Boat Operators", "Reef sanctuary boats and snorkel guiding", "Mabini Municipal Tourism Desk, Davao de Oro", 1),
  ])

# ======================================================= DAVAO DEL SUR ======

D("mount-apo-sibulan", "Mount Apo via the Sibulan Trail",
  muncity=sta_cruz_ds, province="davao-del-sur", region=R,
  tier="Famous Icon", category="Adventure & Sport",
  lat=6.9872, lon=125.2708,
  summary="The highest mountain in the Philippines at 2,954 metres, climbed from Santa Cruz through Bagobo-Tagabawa land, boulder field and sulphur vents to a bare summit.",
  fee_label="PHP 500 - 1,500 Permit", fee_min=500,
  signal_label="No signal above the treeline", signal_good=False,
  difficulty="Expedition", duration="3 days", gradient="from-stone-900 to-emerald-900",
  traffic=560, ret=24, peak="2,3,4,5",
  story=(
      "Apo Sandawa is the Bagobo-Tagabawa name, and the mountain is their sacred ground before it is anyone's summit -- the dwelling of Apo Sandawa and the resting place of ancestors. It stands 2,954 metres and is an active stratovolcano, with solfataras venting sulphur near the top and a summit of loose boulder with no soil on it.",
      "The Sibulan trail from Santa Cruz is the most used Davao-side route, passing Lake Venado and the Tinikaran camps. Climber numbers are capped under the Mount Apo Natural Park management plan after a 2016 fire burned a large area of the summit zone, and a ritual permission from the Bagobo-Tagabawa elders is part of the permit process, not a decoration.",
      "February to May. Permits must be arranged weeks ahead and the mountain closes periodically for rehabilitation."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then bus to Santa Cruz, Davao del Sur",
      "PHP 500 - 1,500 permit depending on route and residency; guide PHP 2,500 - 4,000 per group; porters PHP 1,000 - 1,200 per day; medical certificate and pre-climb orientation are mandatory.",
      "Cash only past Santa Cruz. Withdraw in Davao City or Digos."
  ),
  legs=[
      ("Bus or van, Davao City (Ecoland) to Santa Cruz, Davao del Sur", "1.5 hrs", "PHP 100 - 150", 100, 150),
      ("Habal-habal, Santa Cruz to the Sibulan jump-off", "1 hr", "PHP 300 - 450", 300, 450),
      ("Guided climb, Sibulan to the summit and back", "3 days", "Guide PHP 2,500 - 4,000 per group", 2500, 4000),
  ],
  rules=pack("mountain", "ancestral", extra=[
      "Carry out every piece of rubbish including tissue. The summit zone has no soil and nothing decomposes up there.",
      "No open fires above the last camp. The 2016 summit fire started from one.",
      "Stay upwind of the solfatara vents; the sulphur dioxide is dangerous in still air.",
      "The permit cap is real. Turning up without one means being turned back at the jump-off.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Mount Apo Natural Park PAMB", "Permits, climber cap, orientation and route closures", "PAMB Office, Kidapawan and Digos", 1),
      ("Sibulan Bagobo-Tagabawa Guides and Porters", "Accredited summit guiding, porters and elders' permission", "Brgy. Sibulan, Santa Cruz, Davao del Sur", 1),
  ])

D("lake-venado", "Lake Venado",
  muncity=sta_cruz_ds, province="davao-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.9944, lon=125.2639,
  summary="A shallow high meadow lake at 2,200 metres on Mount Apo's shoulder, the classic last camp before the summit push and the best reflection in the country.",
  fee_label="Included in Apo permit", fee_min=500,
  signal_label="No signal", signal_good=False,
  difficulty="Expedition", duration="2 - 3 days", gradient="from-slate-800 to-emerald-900",
  traffic=300, ret=28, peak="2,3,4,5",
  story=(
      "Venado sits in a saddle at about 2,200 metres, a shallow lake that swells in the wet season and shrinks to a grass flat in the dry. On a still dawn it mirrors the summit cone exactly, which is the photograph everybody is there for.",
      "It is the main high camp on the Apo circuit and it has suffered for it -- the lake margin has been trampled and the camp footprint is managed hard by the PAMB now, with designated pitches and a strict carry-out rule.",
      "February to May. Camp only on the marked pitches; the meadow edge is under rehabilitation."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), via Santa Cruz and the Sibulan trail",
      "Covered by the Mount Apo permit; no separate fee. Camping is restricted to designated pitches.",
      "Cash only at the jump-off. There is nothing to buy on the mountain."
  ),
  legs=[
      ("Bus and habal-habal, Davao City to the Sibulan jump-off", "2.5 hrs", "PHP 400 - 600", 400, 600),
      ("Guided trek to Lake Venado", "7 - 9 hrs", "Covered by the Apo guide fee", 2500, 4000),
  ],
  rules=pack("mountain", "lake", "ancestral", extra=[
      "Pitch only on the numbered pitches. The meadow margin is closed for rehabilitation.",
      "No washing or soap anywhere near the lake; it is the camp's water source.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Mount Apo Natural Park PAMB", "Camp allocation and rehabilitation rules", "PAMB Office, Digos, Davao del Sur", 1),
  ])

D("tudaya-falls", "Tudaya Falls",
  muncity=sta_cruz_ds, province="davao-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.8567, lon=125.3133,
  summary="A tall waterfall on Mount Apo's southern flank inside Bagobo-Tagabawa land, with a second and third drop upstream for people who keep walking.",
  fee_label="PHP 50 + guide", fee_min=50,
  signal_label="No signal at the falls", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-950 to-teal-700",
  traffic=130, ret=50, peak="6,7,8,9,10,11,12",
  story=(
      "Tudaya drops roughly 90 metres off the Apo foothills in Barangay Sibulan, and two more falls sit upstream of it on the same river. The water is snow-cold by Philippine standards, coming straight off the mountain.",
      "The falls are inside the Bagobo-Tagabawa ancestral domain and the Mount Apo Natural Park. Guiding is by community members, and the fee arrangement was set with the tribal council -- the same council whose permission the Apo climbers need.",
      "July to December for full flow; the trail is rough and slippery, so closed shoes regardless of season."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then bus to Santa Cruz and up to Sibulan",
      "PHP 50 entrance; PHP 300 - 500 community guide; PHP 150 cottage at the trailhead.",
      "Cash only. Withdraw in Digos or Santa Cruz."
  ),
  legs=[
      ("Bus or van, Davao City to Santa Cruz, Davao del Sur", "1.5 hrs", "PHP 100 - 150", 100, 150),
      ("Habal-habal, Santa Cruz to Brgy. Sibulan", "45 mins", "PHP 250 - 400", 250, 400),
      ("Guided trek to the first falls", "30 - 45 mins", "PHP 300 - 500", 300, 500),
  ],
  rules=pack("waterfall", "ancestral"),
  phrases=say("cebuano-trail"),
  guides=[
      ("Sibulan Bagobo-Tagabawa Community Guides", "Falls guiding within the ancestral domain", "Brgy. Sibulan, Santa Cruz, Davao del Sur", 1),
  ])

D("sibulan-bagobo-tagabawa", "Sibulan Bagobo-Tagabawa Cultural Community",
  muncity=sta_cruz_ds, province="davao-del-sur", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=6.9400, lon=125.3200,
  summary="The Bagobo-Tagabawa community on Mount Apo's flank, where the mountain's custodians run weaving, music and a frank account of what the climb means to them.",
  fee_label="PHP 200 Community Fee", fee_min=200,
  signal_label="Weak signal in the barangay", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-amber-900 to-emerald-950",
  traffic=90, ret=46, peak=DRY,
  story=(
      "Sibulan is the Bagobo-Tagabawa barangay at the foot of Apo's Davao side. The community holds a Certificate of Ancestral Domain Title over part of the mountain and is the body whose permission climbers need; it also runs a cultural programme of its own -- inabal abaca weaving, brass casting, and the kulintang and agong ensembles.",
      "What distinguishes a visit here from a performance is that the elders talk about Apo Sandawa as a sacred site and about the costs of 400,000 visitor-nights on it. That is the context the mountain is missing when you only climb it.",
      "Any dry-season day, arranged a day ahead through the tribal council so the weavers and musicians are there."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then Santa Cruz and up to Sibulan",
      "PHP 200 community fee per visitor; cultural presentation PHP 1,500 - 3,000 per group by arrangement; textiles sold directly by the weavers.",
      "Cash only, small bills. Withdraw in Digos or Santa Cruz."
  ),
  legs=[
      ("Bus or van, Davao City to Santa Cruz, Davao del Sur", "1.5 hrs", "PHP 100 - 150", 100, 150),
      ("Habal-habal, Santa Cruz to Brgy. Sibulan", "45 mins", "PHP 250 - 400", 250, 400),
  ],
  rules=pack("ancestral", "weaving"),
  phrases=say("cebuano"),
  guides=[
      ("Sibulan Bagobo-Tagabawa Tribal Council", "Cultural programme, weaving demonstrations and Apo permissions", "Brgy. Sibulan, Santa Cruz, Davao del Sur", 1),
  ])

D("camp-sabros-kapatagan", "Camp Sabros, Kapatagan",
  muncity=digos, province="davao-del-sur", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=6.7833, lon=125.2667,
  summary="A highland adventure camp at 1,300 metres on Apo's southern slope, with a long zipline across a ravine and cold nights under the mountain.",
  fee_label="PHP 100 Entrance", fee_min=100,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-emerald-900 to-slate-800",
  traffic=180, ret=60, peak=DRY,
  story=(
      "Kapatagan is the cool upland plateau on Mount Apo's Digos side, at about 1,300 metres, where Davao del Sur grows its highland vegetables and flowers. Camp Sabros is the adventure operation there: a zipline strung across a ravine, a sky bike, rappelling and camping with Apo filling the skyline.",
      "The plateau is Bagobo-Tagabawa and Blaan land and the camp staff are largely from Kapatagan's barangays. It is also the start of the Kapatagan trail up Apo, so the camp doubles as a staging point for climbers.",
      "December to February for the coldest, clearest mornings. Mount Apo is visible before 9:00 AM and usually gone by noon."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then bus to Digos and up to Kapatagan",
      "PHP 100 entrance; zipline PHP 400 - 700 per ride; sky bike PHP 350; camping PHP 300 per tent pitch.",
      "Card and GCash at the camp desk; cash for transport."
  ),
  legs=[
      ("Bus or van, Davao City (Ecoland) to Digos City", "1.5 - 2 hrs", "PHP 120 - 180", 120, 180),
      ("Van or habal-habal, Digos to Kapatagan", "1 - 1.5 hrs uphill", "PHP 150 - 350", 150, 350),
  ],
  rules=pack("mountain", "farm", extra=[
      "The zipline has a weight and health limit and the operators enforce it. Declare conditions honestly.",
      "It drops to about 12 C at night at this altitude. Bring a proper layer, not a windbreaker.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Camp Sabros Adventure Staff", "Zipline, sky bike, rappelling and camping", "Brgy. Kapatagan, Digos City, Davao del Sur", 1),
      ("Kapatagan Trail Guides (Mount Apo)", "Kapatagan-route climb guiding and porters", "Kapatagan barangay hall, Digos City", 1),
  ])

D("passig-islet", "Passig Islet, Santa Maria",
  muncity=sta_maria_ds, province="davao-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.5611, lon=125.4694,
  summary="A tiny sandbar islet off the Santa Maria coast with a shallow reef and a Sama-Bajau community on the shore opposite.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="Weak signal on the islet", signal_good=False,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-amber-700",
  traffic=80, ret=52, peak=DRY,
  story=(
      "Passig is a sandbar with a stand of trees on it, fifteen minutes off the Santa Maria shore on the lower Davao Gulf. The reef around it is shallow, bright and inside a municipal marine protected area.",
      "The mainland barangay opposite includes Sama-Bajau families, sea people whose presence along this coast predates the province, and the boat service is largely theirs. Santa Maria is well off the Davao - Malita bus route's list of stops.",
      "March to June, on a low morning tide when the bar is at its widest."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then bus toward Malita and off at Santa Maria",
      "PHP 50 environmental fee; PHP 600 - 1,200 boat to the islet; PHP 200 cottage on the shore.",
      "Cash only. Withdraw in Digos or Malita."
  ),
  legs=[
      ("Bus or van, Davao City (Ecoland) to Santa Maria, Davao del Sur", "2.5 - 3 hrs", "PHP 180 - 260", 180, 260),
      ("Tricycle to the coast, then a village boat to Passig Islet", "15 mins + 15 mins", "PHP 600 - 1,200", 600, 1200),
  ],
  rules=pack("island", "reef", extra=[
      "The islet is small, bare and shadeless at midday. Bring water and cover.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Santa Maria Coastal Boat Operators", "Islet transfers and reef sanctuary guiding", "Santa Maria Municipal Tourism Desk, Davao del Sur", 1),
  ])

D("balutakay-coffee-bansalan", "Balutakay Coffee Farms, Bansalan",
  muncity=bansalan, province="davao-del-sur", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=6.8333, lon=125.2139,
  summary="Smallholder arabica farms on Mount Apo's slope in Bansalan, whose cooperative has won international specialty-coffee scores for a Mindanao bean.",
  fee_label="PHP 150 Farm Tour", fee_min=150,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-amber-900 to-emerald-900",
  traffic=95, ret=64, peak="11,12,1,2,3",
  story=(
      "Balutakay sits at around 1,000 metres on Apo's Bansalan flank, where arabica actually works. The farmers' association there -- BACOFA -- moved from selling dried cherry at commodity prices to processing and cupping its own lots, and has taken high specialty scores at international competitions.",
      "The growers are Bagobo-Tagabawa, Blaan and settler smallholders farming under two hectares each, and the cooperative is the reason the margin stays in the barangay rather than with a trader. The farm tour covers picking, pulping, fermentation, the drying beds and a cupping.",
      "Harvest runs roughly November to March, which is when the farm is actually working and the tour is worth doing."
  ),
  logistics=(
      "Francisco Bangoy International Airport (DVO), then bus to Bansalan",
      "PHP 150 farm tour including a cupping; green and roasted beans sold directly by the cooperative at posted prices.",
      "Cash preferred at the farm; GCash accepted by the cooperative office."
  ),
  legs=[
      ("Bus or van, Davao City (Ecoland) to Bansalan", "2 - 2.5 hrs", "PHP 150 - 210", 150, 210),
      ("Habal-habal up to Brgy. Balutakay", "40 mins", "PHP 200 - 350", 200, 350),
  ],
  rules=pack("farm", extra=[
      "Pick only when the grower hands you a basket; a stripped branch costs them the next flush.",
      "Buy at the cooperative's posted price. Haggling here comes directly out of a smallholder's margin.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Balutakay Coffee Farmers Association (BACOFA)", "Farm-to-cup tours, processing demonstration and cupping", "Brgy. Balutakay, Bansalan, Davao del Sur", 1),
  ])

# ====================================================== DAVAO ORIENTAL ======

D("mount-hamiguitan", "Mount Hamiguitan Range Wildlife Sanctuary",
  muncity=san_isidro_do, province="davao-oriental", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=6.7231, lon=126.1778,
  summary="Mindanao's first UNESCO World Heritage Site, with a century-old pygmy bonsai cloud forest growing on bare ultramafic rock and Philippine Eagle habitat above it.",
  fee_label="PHP 300 - 1,500 Permit", fee_min=300,
  signal_label="Weak Signal - Download Offline", signal_good=False,
  difficulty="Strenuous", duration="2 days", gradient="from-green-950 to-emerald-800",
  traffic=400, ret=30, peak="3,4,5",
  story=(
      "Rising 1,620 metres above sea level, Mount Hamiguitan features rare ultramafic soil rich in iron and magnesium that naturally stunts the growth of ancient trees, creating a 1,200-hectare natural bonsai forest of trees more than a century old. It was inscribed as a UNESCO World Heritage Site in 2014, the first in Mindanao.",
      "Revered as sacred ground by the Mandaya and Kalagan peoples, the sanctuary shelters more than 1,380 recorded species including the critically endangered Philippine Eagle and several endemic pitcher plants. Several Nepenthes species here are found nowhere else on earth.",
      "March to May for clearer summit trails. Advance booking with the PAMB office is mandatory and the climber quota is small."
  ),
  logistics=(
      "Davao International Airport (DVO)",
      "PHP 300 museum and eco-park entry; PHP 1,500 and up for the overnight summit climb permit, which requires prior reservation and a quota slot.",
      "Limited signal and cash-only at the sanctuary gates. Withdraw cash in Mati or Davao City."
  ),
  legs=[
      ("Van or bus, Davao Ecoland Terminal to San Isidro, Davao Oriental", "3.5 - 4 hrs", "PHP 280 - 350", 280, 350),
      ("Habal-habal to Camp 3 and the museum jump-off", "25 mins", "PHP 150", 150, 150),
      ("Guided climb to the bonsai forest and summit", "2 days", "Guide PHP 1,500 - 2,500 per group", 1500, 2500),
  ],
  rules=pack("mountain", "ancestral", "sanctuary", extra=[
      "Touching or snapping branches of the century-old pygmy trees is strictly prohibited. They do not grow back.",
      "All trekkers must complete the biodiversity orientation before entering the trail.",
      "Drone flights require DENR-PAMB research clearance.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Mount Hamiguitan Accredited Porters and Guides", "DENR-trained biodiversity and summit guides", "San Isidro Museum Interpretive Center", 1),
      ("DENR PAMB Mount Hamiguitan", "Permits, climber quota and orientation", "PAMB Office, Mati City, Davao Oriental", 1),
  ])

D("aliwagwag-falls", "Aliwagwag Falls",
  muncity=cateel, province="davao-oriental", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=7.6889, lon=126.2336,
  summary="Eighty-four tiers of waterfall stacked up a forested gorge in Cateel, described locally as a stairway of water, with a canopy walk and a zipline across it.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="Weak signal at the park", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-emerald-950 to-teal-700",
  traffic=330, ret=52, peak="6,7,8,9,10,11,12",
  story=(
      "Aliwagwag is counted at 84 separate cascades up the Cateel river gorge, falling a total of around 340 metres -- not one drop but a staircase, which is exactly how local description puts it. The lowest tiers form the swimming area and the upper ones disappear into forest.",
      "The park sits in a protected landscape and was badly hit by Typhoon Pablo in 2012, which flattened much of Cateel; the canopy walk and facilities were rebuilt afterwards. The watershed above is Mandaya ancestral domain.",
      "July to December for volume. December to February for the clearest weather on the long drive up the coast."
  ),
  logistics=(
      "Davao International Airport (DVO), then bus up the Pacific coast to Cateel",
      "PHP 50 entrance; canopy walk PHP 100; zipline PHP 250 - 350; cottage PHP 300.",
      "Cash only at the park; GCash and an ATM in Cateel poblacion."
  ),
  legs=[
      ("Bus, Davao City (Ecoland) to Cateel via Mati", "6 - 7 hrs", "PHP 450 - 600", 450, 600),
      ("Habal-habal or van, Cateel to the Aliwagwag park gate", "30 mins", "PHP 150 - 300", 150, 300),
  ],
  rules=pack("waterfall", "ancestral", extra=[
      "Swim only in the marked lower basin. The upper tiers have no safe exit.",
      "The river rises fast in heavy rain upstream. Leave the water when the wardens call it.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Aliwagwag Protected Landscape Wardens", "Park guiding, canopy walk and river safety", "Brgy. Aliwagwag, Cateel, Davao Oriental", 1),
  ])

D("dahican-beach-mati", "Dahican Beach, Mati",
  muncity=mati, province="davao-oriental", region=R,
  tier="Famous Icon", category="Adventure & Sport",
  lat=6.9544, lon=126.2919,
  summary="Seven kilometres of white sand on the Pacific at Mati, home of the skimboarding Amihan sa Dahican and a turtle hatchery run by the same kids.",
  fee_label="Free", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Moderate", duration="Full day", gradient="from-cyan-900 to-amber-700",
  traffic=400, ret=78, peak="10,11,12,1,2,3",
  story=(
      "Dahican is a long open Pacific beach on the Pujada Bay side of Mati, and the shore break there made it the home of Philippine skimboarding -- the Amihan sa Dahican, a group of local youths who learned on plywood boards and now coach visitors.",
      "The same group runs a sea turtle hatchery on the beach, relocating nests above the tide line and releasing hatchlings; olive ridley and green turtles both nest here. Pujada Bay is a protected seascape and was named among the world's most beautiful bays.",
      "October to March for the best shore break. Turtle nesting and releases run through much of the year -- ask at the hatchery."
  ),
  logistics=(
      "Davao International Airport (DVO), then bus to Mati City",
      "No entrance fee. Skimboard rental PHP 200 - 300; lessons PHP 400 - 600; surfboard rental PHP 400; cottages PHP 300 - 600.",
      "GCash and ATMs in Mati City; cash on the beach."
  ),
  legs=[
      ("Bus or van, Davao City (Ecoland) to Mati City", "3.5 - 4 hrs", "PHP 280 - 350", 280, 350),
      ("Tricycle or habal-habal, Mati City to Dahican", "15 - 20 mins", "PHP 80 - 150", 80, 150),
  ],
  rules=pack("surf", "reef", extra=[
      "Marked turtle nests are off limits to vehicles, umbrellas and digging. The stakes are there for a reason.",
      "Do not handle hatchlings at a release; the hatchery staff direct it.",
      "The shore break is powerful and dumps straight onto sand. Take a lesson before you take a board out.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Amihan sa Dahican", "Skimboarding and surf coaching, turtle hatchery", "Dahican Beach, Mati City, Davao Oriental", 1),
      ("Mati City Tourism Office", "Pujada Bay itineraries and accredited guides", "Mati City Hall, Davao Oriental", 1),
  ])

D("pusan-point", "Pusan Point",
  muncity=caraga_do, province="davao-oriental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.4039, lon=126.6000,
  summary="The easternmost point of the Philippine archipelago, a cliff and lighthouse where the country's first sunrise lands, in a town almost nobody drives to.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="Weak signal at the point", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-sky-950 to-stone-800",
  traffic=65, ret=34, peak=DRY,
  story=(
      "Pusan Point in the municipality of Caraga is the easternmost land in the Philippines, which means the first sunrise in the country breaks here. The headland drops into the Pacific with nothing between it and the Mariana Trench.",
      "The town built a marker, a stair and a view deck; the lighthouse is a working navigational aid. Caraga is also one of the oldest settlements on this coast, with a Spanish-era parish, and it is three hours past Mati on a road most itineraries stop short of.",
      "Dawn, obviously -- be on the deck by 5:00 AM. December to May for clear horizons."
  ),
  logistics=(
      "Davao International Airport (DVO), then bus to Mati and on to Caraga, Davao Oriental",
      "PHP 30 entrance and view deck fee; PHP 200 - 300 guide; homestays in Caraga poblacion PHP 400 - 800.",
      "Cash only. The nearest reliable ATM is in Mati City."
  ),
  legs=[
      ("Bus, Davao City (Ecoland) to Mati City", "3.5 - 4 hrs", "PHP 280 - 350", 280, 350),
      ("Bus or van, Mati to Caraga, Davao Oriental", "1.5 - 2 hrs", "PHP 120 - 180", 120, 180),
      ("Habal-habal to Pusan Point and the stair", "30 mins", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("reef", "mountain", extra=[
      "The cliff edge beyond the deck is unfenced and crumbling. Stay behind the rail.",
      "The lighthouse is an operating aid to navigation, not a viewpoint. Do not climb it.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("Caraga Municipal Tourism Office", "Point access, sunrise timing and homestays", "Caraga Municipal Hall, Davao Oriental", 1),
  ])

D("cape-san-agustin", "Cape San Agustin",
  muncity=gov_generoso, province="davao-oriental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=6.2744, lon=126.1908,
  summary="The southern tip of Davao Oriental where the Pacific meets the Davao Gulf, with a Spanish-era lighthouse ruin, a cave and almost no visitors.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="Weak signal at the cape", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-cyan-900 to-stone-800",
  traffic=60, ret=38, peak=DRY,
  story=(
      "The cape is the headland at the far southern end of the province, named by the Spanish, where the open Pacific and the Davao Gulf meet in a visible line of broken water. The old lighthouse station on the point is a ruin; a modern light works beside it.",
      "The reefs off the cape are a current-swept drift dive with big pelagic traffic, and there is a cave in the headland that local guides take visitors into. Governor Generoso is five hours from Davao City and the road ends not long after.",
      "March to June for calm water on the gulf side. The Pacific side is rough most of the year."
  ),
  logistics=(
      "Davao International Airport (DVO), then bus to Governor Generoso",
      "PHP 30 entrance; PHP 300 - 500 guide; PHP 1,000 - 2,000 boat to the reefs and the cave.",
      "Cash only. Withdraw in Davao City or Mati."
  ),
  legs=[
      ("Bus, Davao City (Ecoland) to Governor Generoso", "4.5 - 5 hrs", "PHP 320 - 420", 320, 420),
      ("Habal-habal or van to Brgy. Lavigan and the cape", "45 - 60 mins", "PHP 250 - 450", 250, 450),
  ],
  rules=pack("reef", "cave", extra=[
      "The confluence current off the point is strong and unforgiving. Snorkel and dive only with a local boat and guide.",
      "The old lighthouse station is unstable masonry. Do not climb on it.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Governor Generoso Boat and Cave Guides", "Cape reefs, cave entry and lighthouse access", "Governor Generoso Municipal Tourism Desk", 1),
  ])

D("sleeping-dinosaur-mati", "Sleeping Dinosaur Ridge and Subangan Museum, Mati",
  muncity=mati, province="davao-oriental", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=6.9353, lon=126.2369,
  summary="A ridge over Pujada Bay with the profile of a sleeping animal, and the provincial museum below it holding a 53-foot sperm whale skeleton and the Typhoon Pablo record.",
  fee_label="PHP 50 Museum", fee_min=50,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-emerald-900 to-amber-900",
  traffic=150, ret=40, peak=YEAR,
  story=(
      "The ridge of Mount Hamiguitan's outlying hills above Pujada Bay reads, from the Mati view deck, as an animal lying down -- head, neck and back -- and the name has stuck. The view deck takes in the whole bay.",
      "Subangan, the Davao Oriental provincial museum in Mati, is the serious part: a mounted 53-foot sperm whale skeleton recovered from the coast, the province's natural history, and a hall on Typhoon Pablo, which killed over a thousand people here in 2012 and is treated as the province's defining recent event rather than a footnote.",
      "Any day. The museum closes Sundays; the view deck is best in the first two hours of light."
  ),
  logistics=(
      "Davao International Airport (DVO), then bus to Mati City",
      "PHP 50 museum entrance, PHP 30 students; view deck free; guided museum tour at no extra charge.",
      "Card and GCash in Mati City; cash for the habal-habal."
  ),
  legs=[
      ("Bus or van, Davao City (Ecoland) to Mati City", "3.5 - 4 hrs", "PHP 280 - 350", 280, 350),
      ("Tricycle to Subangan Museum and the Badas view deck", "15 - 25 mins", "PHP 80 - 180", 80, 180),
  ],
  rules=pack("museum", extra=[
      "The Typhoon Pablo hall is a memorial as much as an exhibit. Several staff lost family in it.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Subangan Museum Staff, Davao Oriental", "Museum interpretation and whale skeleton talks", "Subangan Museum, Mati City", 1),
      ("Mati City Tourism Office", "View deck access and Pujada Bay circuits", "Mati City Hall, Davao Oriental", 1),
  ])

D("dapnan-beach-baganga", "Dapnan Beach and the Baganga Coast",
  muncity=baganga, province="davao-oriental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=7.5831, lon=126.5742,
  summary="A long Pacific beach in Baganga with a reef flat you can snorkel from the sand, in the town that took the full force of Typhoon Pablo.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-emerald-700",
  traffic=70, ret=48, peak=DRY,
  story=(
      "Dapnan is the beach barangay just north of Baganga poblacion, with grey-white sand and a shallow reef shelf a short swim out. The coast here faces the open Pacific with nothing in front of it.",
      "Baganga was one of the municipalities most heavily destroyed by Typhoon Pablo in December 2012, and the coconut stands behind the beach are replanting from that. Local operations are modest and new, and the municipality is deliberate about it.",
      "March to June for calm water. Avoid the typhoon months at the end of the year on this coast."
  ),
  logistics=(
      "Davao International Airport (DVO), then bus up the coast to Baganga",
      "PHP 30 entrance; PHP 300 - 600 cottage; snorkel rental PHP 150.",
      "Cash only on the beach; GCash in Baganga poblacion."
  ),
  legs=[
      ("Bus, Davao City (Ecoland) to Baganga via Mati", "5.5 - 6.5 hrs", "PHP 400 - 550", 400, 550),
      ("Tricycle, Baganga poblacion to Dapnan", "15 mins", "PHP 50 - 90", 50, 90),
  ],
  rules=pack("reef", extra=[
      "Pacific swell and rip current are real here. Swim where the cottages are and ask about the day's conditions.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Baganga Municipal Tourism Desk", "Beach access, snorkel referrals and sea conditions", "Baganga Municipal Hall, Davao Oriental", 1),
  ])

# ==================================================== DAVAO OCCIDENTAL ======

D("sarangani-islands-davao", "Sarangani Islands (Balut and Sarangani)",
  muncity=sarangani_do, province="davao-occidental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=5.4000, lon=125.4167,
  summary="Two volcanic islands at the far southern end of the Philippines, within sight of Indonesia, reached by an overnight boat and visited by almost nobody.",
  fee_label="PHP 100 Municipal Fee", fee_min=100,
  signal_label="Weak signal on the islands", signal_good=False,
  difficulty="Strenuous", duration="3 days", gradient="from-stone-900 to-cyan-800",
  traffic=35, ret=30, peak=DRY,
  story=(
      "Balut and Sarangani Islands make up the municipality of Sarangani, the southernmost local government in the Philippines, sitting in the Celebes Sea close enough to Indonesia that the trade and the family ties run both ways. Balut has a volcano and sulphur hot springs on its flank.",
      "The population is Sangir, Kalagan and Sama, with a long cross-border history that the border does not describe well. Getting there is a passenger boat from General Santos or Glan that runs on its own schedule; this is a genuine expedition, not a day trip.",
      "March to June, when the Celebes Sea crossing is survivable. Confirm the boat schedule the week before -- it changes."
  ),
  logistics=(
      "General Santos International Airport (GES) or Davao (DVO), then the passenger boat from General Santos or Glan",
      "PHP 100 municipal fee; passenger boat PHP 400 - 700 each way; homestays PHP 400 - 800 per person; local boat hire PHP 1,500 - 3,000 per day.",
      "Cash only, and bring all of it. There is no ATM on either island and cash-out is unreliable."
  ),
  legs=[
      ("Flight or bus to General Santos City", "1 - 4 hrs", "Varies", 0, 0),
      ("Passenger boat, General Santos or Glan to Balut Island", "6 - 10 hrs, often overnight", "PHP 400 - 700", 400, 700),
      ("Local boat and habal-habal between the island barangays", "Varies", "PHP 1,500 - 3,000 per day", 1500, 3000),
  ],
  rules=pack("island", "reef", extra=[
      "Register with the municipal office on arrival. This is a border municipality and the coast guard keeps a visitor record.",
      "Boat schedules are weather-dependent and the crossing is long and open. Build spare days into the trip.",
      "Bring your own medicine. The nearest hospital is in General Santos.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Sarangani Municipal Tourism Office (Davao Occidental)", "Boat schedules, homestays and island guiding", "Municipality of Sarangani, Balut Island", 1),
  ])

D("balut-island-hot-springs", "Balut Island Sulphur Hot Springs",
  muncity=sarangani_do, province="davao-occidental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=5.3972, lon=125.3639,
  summary="Volcanic sulphur springs steaming out of the hillside on Balut Island, used by the Sangir community and seen by a handful of outsiders a year.",
  fee_label="PHP 50 + guide", fee_min=50,
  signal_label="No signal at the springs", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-amber-900 to-stone-900",
  traffic=25, ret=34, peak=DRY,
  story=(
      "Balut is a volcanic island and the springs on its flank vent sulphurous steam and near-boiling water that the community channels and cools for bathing. The smell arrives before the view.",
      "The Sangir families on this side of the island have used the springs for generations, and the arrangement for visitors is informal -- a guide from the barangay, a small fee and a walk up. There is no built complex.",
      "Dry season, and only if you are already on Balut. Nobody travels here for the springs alone."
  ),
  logistics=(
      "General Santos (GES) then the passenger boat to Balut Island",
      "PHP 50 barangay fee; PHP 300 - 500 local guide; no facilities.",
      "Cash only, small bills."
  ),
  legs=[
      ("Passenger boat, General Santos or Glan to Balut Island", "6 - 10 hrs", "PHP 400 - 700", 400, 700),
      ("Habal-habal and walk to the spring vents", "40 mins", "PHP 300 - 500", 300, 500),
  ],
  rules=pack("hotspring", extra=[
      "The source vents are near boiling and the ground crust around them is thin. Walk only where the guide walks.",
      "Sulphur dioxide pools in still air in the hollows. Leave if you start to cough.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Balut Island Barangay Guides", "Spring access and vent safety", "Municipality of Sarangani, Balut Island", 1),
  ])

D("malita-blaan-weaving", "Malita Blaan and Tagakaulo Weaving Communities",
  muncity=malita, province="davao-occidental", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=6.4119, lon=125.6089,
  summary="Blaan and Tagakaulo communities in the uplands behind Malita, where mabal tabih abaca weaving and embroidery are still worked on backstrap looms.",
  fee_label="PHP 150 Community Fee", fee_min=150,
  signal_label="Weak signal in the uplands", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-amber-900 to-emerald-950",
  traffic=55, ret=40, peak=DRY,
  story=(
      "The hills behind Malita are Blaan and Tagakaulo country. Blaan weaving -- mabal tabih -- is ikat-dyed abaca worked on a backstrap loom, and the embroidery and shell-disc work on Blaan blouses is among the most elaborate textile tradition in southern Mindanao.",
      "The weavers here are elderly and few, and the provincial and municipal governments have been running transmission programmes to get the technique to younger women. A visit arranged through the community means a demonstration and a chance to buy directly, which is the only part of this that reliably helps.",
      "Dry season, arranged a day or two ahead so the weavers are expecting visitors."
  ),
  logistics=(
      "Davao International Airport (DVO), then bus to Malita, Davao Occidental",
      "PHP 150 community fee; demonstration PHP 1,000 - 2,500 per group; textiles priced by the weavers and sold directly.",
      "Cash only, and bring enough -- a woven panel is a month of work and priced accordingly."
  ),
  legs=[
      ("Bus or van, Davao City (Ecoland) to Malita", "4 - 4.5 hrs", "PHP 300 - 400", 300, 400),
      ("Habal-habal to the upland weaving barangay", "40 - 60 mins", "PHP 250 - 450", 250, 450),
  ],
  rules=pack("ancestral", "weaving"),
  phrases=say("cebuano"),
  guides=[
      ("Malita Municipal Tourism and Blaan Weavers", "Weaving visits, demonstrations and direct sales", "Malita Municipal Hall, Davao Occidental", 1),
  ])

D("jose-abad-santos-coast", "Jose Abad Santos Coast and Caburan Bay",
  muncity=jose_abad, province="davao-occidental", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=5.9231, lon=125.6383,
  summary="The far south-western corner of the Davao mainland, a quiet bay and reef coast at the end of the road, with a Sama-Bajau community on the water.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="Weak signal", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-cyan-900 to-stone-800",
  traffic=35, ret=36, peak=DRY,
  story=(
      "Jose Abad Santos, still widely called Caburan, is the last municipality down the Davao Occidental coast before the road gives up. The bay is sheltered, the reef is intact because almost nobody comes, and the boats are small.",
      "Sama-Bajau families live over the water at the edge of the poblacion, part of the same maritime world that reaches down through Sarangani to Sulu and across to Sabah. The municipality is working on a modest homestay programme.",
      "March to June. The coast road south of Malita is long, hot and worth confirming with the LGU before you commit a day to it."
  ),
  logistics=(
      "Davao International Airport (DVO), then bus down the Davao Occidental coast",
      "PHP 50 environmental fee; PHP 800 - 1,800 boat for the bay and reef; homestay PHP 400 - 700 per person.",
      "Cash only. The nearest dependable ATM is in Malita or Digos."
  ),
  legs=[
      ("Bus or van, Davao City (Ecoland) to Malita", "4 - 4.5 hrs", "PHP 300 - 400", 300, 400),
      ("Bus or van, Malita to Jose Abad Santos (Caburan)", "2 - 2.5 hrs", "PHP 150 - 250", 150, 250),
      ("Village boat around Caburan Bay and the reef", "2 - 3 hrs", "PHP 800 - 1,800", 800, 1800),
  ],
  rules=pack("island", "reef", extra=[
      "The Sama-Bajau houses over the water are homes. Do not board a walkway or photograph into a house without being invited.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Jose Abad Santos Municipal Tourism Desk", "Bay boats, reef guiding and homestay referrals", "Jose Abad Santos Municipal Hall, Davao Occidental", 1),
  ])
