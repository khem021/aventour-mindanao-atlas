"""Caraga (Region XIII): Surigao del Norte and Sur, the two Agusans,
Dinagat Islands, Butuan City.

The Pacific side of Mindanao. Everything here is either karst, surf or river.
"""

from model import D, muncity, pack, say

R = "caraga"

# --------------------------------------------------------- municipalities ----
general_luna = muncity("general-luna", "General Luna", "surigao-del-norte")
del_carmen   = muncity("del-carmen", "Del Carmen", "surigao-del-norte")
pilar        = muncity("pilar-siargao", "Pilar", "surigao-del-norte")
santa_monica = muncity("santa-monica", "Santa Monica", "surigao-del-norte")
san_isidro   = muncity("san-isidro-siargao", "San Isidro", "surigao-del-norte")
alegria_sn   = muncity("alegria-surigao", "Alegria", "surigao-del-norte")
socorro      = muncity("socorro", "Socorro", "surigao-del-norte")
surigao_city = muncity("surigao-city", "Surigao City", "surigao-del-norte", "City")
mainit       = muncity("mainit", "Mainit", "surigao-del-norte")
claver       = muncity("claver", "Claver", "surigao-del-norte")

cantilan     = muncity("cantilan", "Cantilan", "surigao-del-sur")
cortes       = muncity("cortes", "Cortes", "surigao-del-sur")
madrid       = muncity("madrid", "Madrid", "surigao-del-sur")
lanuza       = muncity("lanuza", "Lanuza", "surigao-del-sur")
tandag       = muncity("tandag", "Tandag City", "surigao-del-sur", "City")
cagwait      = muncity("cagwait", "Cagwait", "surigao-del-sur")
san_agustin  = muncity("san-agustin-sds", "San Agustin", "surigao-del-sur")
hinatuan     = muncity("hinatuan", "Hinatuan", "surigao-del-sur")
bislig       = muncity("bislig", "Bislig City", "surigao-del-sur", "City")
san_miguel   = muncity("san-miguel-sds", "San Miguel", "surigao-del-sur")

butuan       = muncity("butuan", "Butuan City", "butuan-city", "City")

magallanes   = muncity("magallanes", "Magallanes", "agusan-del-norte")
cabadbaran   = muncity("cabadbaran", "Cabadbaran City", "agusan-del-norte", "City")
jabonga      = muncity("jabonga", "Jabonga", "agusan-del-norte")
tubay        = muncity("tubay", "Tubay", "agusan-del-norte")
carmen_adn   = muncity("carmen-adn", "Carmen", "agusan-del-norte")

loreto_ads   = muncity("loreto-ads", "Loreto", "agusan-del-sur")
prosperidad  = muncity("prosperidad", "Prosperidad", "agusan-del-sur")
san_fran_ads = muncity("san-francisco-ads", "San Francisco", "agusan-del-sur")
bunawan      = muncity("bunawan", "Bunawan", "agusan-del-sur")
talacogon    = muncity("talacogon", "Talacogon", "agusan-del-sur")

basilisa     = muncity("basilisa", "Basilisa", "dinagat-islands")
san_jose_di  = muncity("san-jose-dinagat", "San Jose", "dinagat-islands")
cagdianao    = muncity("cagdianao", "Cagdianao", "dinagat-islands")
loreto_di    = muncity("loreto-dinagat", "Loreto", "dinagat-islands")
libjo        = muncity("libjo", "Libjo", "dinagat-islands")

SURF_SEASON = "8,9,10,11,12,1,2,3"
DRY = "1,2,3,4,5,6,11,12"

# =========================================================== SIARGAO =========

D("cloud-nine-siargao", "Cloud 9 and the General Luna Surf Breaks",
  muncity=general_luna, province="surigao-del-norte", region=R,
  tier="Famous Icon", category="Adventure & Sport",
  lat=9.8125, lon=126.1619,
  summary="The right-hand reef barrel that put the Philippines on the world surf map, plus a dozen quieter breaks within a tricycle ride of it.",
  fee_label="Free (board rental from PHP 400)", fee_min=0,
  signal_label="4G/5G in General Luna", signal_good=True,
  difficulty="Moderate", duration="Full day", gradient="from-cyan-900 to-emerald-700",
  traffic=1000, ret=84, peak=SURF_SEASON, festival=(9, "Siargao International Surfing Cup"),
  story=(
      "American surfers found the break in the mid-1980s while hunting waves off a tip from a local fisherman, and the name came from a Cloud 9 chocolate bar wrapper left on the beach. The wooden boardwalk and tower went up for the first national cup in 1996; the reef itself is a shallow coral shelf that turns a Pacific swell into a hollow right-hander in under fifty metres.",
      "Siargao is Surigaonon country, and the surf economy grew out of fishing families who already read the swell and the tide for a living -- most of the island's instructors and boatmen are from the same barangays that fished the reef before anyone surfed it. The habal-habal drivers, carpenters and turo-turo cooks of General Luna are the other half of the industry.",
      "September to November for the biggest clean swell and the competition season; March to May for small, forgiving waves and the calmest island-hopping water."
  ),
  logistics=(
      "Sayak Airport, Del Carmen, Siargao (IAO) -- 45 minutes by van to General Luna",
      "No entrance fee at the boardwalk. Board rental PHP 400-600 per day, lessons PHP 500-800 per hour with an accredited instructor, PHP 100 habal-habal to the tower from the GL market.",
      "Many GL businesses are card and GCash capable, but the island runs on a thin cash supply and ATMs run dry on long weekends -- bring more cash than you think you need."
  ),
  legs=[
      ("Flight to Sayak Airport (IAO) from Cebu, Manila or Davao", "1 - 2 hrs", "Varies by carrier", 0, 0),
      ("Shared van or multicab, Sayak Airport to General Luna", "45 - 60 mins", "PHP 300 - 400", 300, 400),
      ("Habal-habal, GL market to the Cloud 9 boardwalk", "6 mins", "PHP 50 - 100", 50, 100),
  ],
  rules=pack("surf", "reef", extra=[
      "The boardwalk is a public walkway for the barangay, not a private viewing deck -- keep the stairs clear.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Siargao Surfers Association (General Luna)", "LGU-accredited surf instructors and board rental", "Cloud 9 Boardwalk Desk, Brgy. Catangnan", 1),
      ("General Luna Habal-habal and Tricycle Operators", "Island transfers and break-hopping", "GL Public Market dispatch", 1),
      ("Catangnan Turo-turo Row", "Community-run Surigaonon kitchens and kinilaw", "Brgy. Catangnan main road", 0),
  ])

D("sugba-lagoon", "Sugba Lagoon",
  muncity=del_carmen, province="surigao-del-norte", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=9.8744, lon=125.9683,
  summary="A flooded karst basin behind Del Carmen's mangroves where the water is a flat, improbable jade and the only noise is the diving board.",
  fee_label="PHP 50 Eco-Fee + boat", fee_min=50,
  signal_label="No signal at the lagoon", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-emerald-900 to-teal-600",
  traffic=620, ret=62, peak=DRY,
  story=(
      "Sugba is Surigaonon for a cooking pot set over a fire, and the lagoon is exactly that shape: a deep round basin ringed by limestone walls with one narrow channel letting the tide in. The jade colour is the limestone bottom reading through very clear water, not algae.",
      "The lagoon sits inside the Del Carmen mangrove reserve, more than 4,200 hectares of it -- the largest contiguous mangrove stand in the country. Del Carmen's boatmen run the lagoon under a municipal cooperative, and the fee goes back into the mangrove patrol that stopped the charcoal cutting here in the 1990s.",
      "Early, between 7:00 and 9:30 AM, before the first vans arrive from General Luna and while the water is still glass."
  ),
  logistics=(
      "Sayak Airport, Del Carmen (IAO) -- 15 minutes to Del Carmen port",
      "PHP 50 municipal environmental fee; PHP 1,600 boat to the lagoon good for up to 8; paddleboard and kayak rental PHP 300 - 500.",
      "Cash only at the port and the lagoon. Nearest reliable GCash cash-out is in Del Carmen poblacion."
  ),
  legs=[
      ("Van or habal-habal, General Luna to Del Carmen port", "45 - 60 mins", "PHP 150 - 300", 150, 300),
      ("Cooperative boat, Del Carmen port to Sugba Lagoon", "30 - 40 mins", "PHP 1,600 (up to 8 pax)", 1600, 1600),
  ],
  rules=pack("island", "lake", extra=[
      "Jump from the diving board only when the boatman signals -- the channel is tidal and the depth under it changes through the day.",
      "No alcohol is allowed inside the lagoon platform area.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Del Carmen Boat Operators Cooperative", "Municipal lagoon and mangrove boatmen", "Del Carmen Municipal Port Desk", 1),
      ("Del Carmen Mangrove Patrol (Bantay Bakhaw)", "Mangrove paddling tours and bird guiding", "Del Carmen Tourism Office", 1),
  ])

D("magpupungko-rock-pools", "Magpupungko Rock Pools",
  muncity=pilar, province="surigao-del-norte", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=9.9336, lon=126.1253,
  summary="A tidal rock shelf on Siargao's east coast that empties at low tide into deep natural swimming pools, open only for a few hours a day.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="Weak signal at the shelf", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-sky-900 to-emerald-700",
  traffic=560, ret=58, peak=DRY,
  story=(
      "The name comes from the Surigaonon pungko, to sit or to squat, after a boulder that appears to perch on the reef flat without touching it. The pools only exist on a falling tide: when the Pacific pulls back off the shelf it leaves pits up to four metres deep with water clear enough to see your own shadow on the bottom.",
      "The shelf is barangay Pilar's own bathing place and fishing flat, worked at low tide for shells and octopus long before it had a gate. The tide table pinned at the entrance is the same one the fishermen use.",
      "Low tide only -- check the posted tide table and plan to be there two hours either side of it; morning low tides give the best light."
  ),
  logistics=(
      "Sayak Airport (IAO) via General Luna; the east coast road is sealed the whole way",
      "PHP 50 entrance fee collected at the barangay gate. Habal-habal from General Luna PHP 500 - 700 roundtrip including waiting time.",
      "Cash only. Bring small bills -- the gate rarely has change for a PHP 1,000 note."
  ),
  legs=[
      ("Habal-habal or rented scooter, General Luna to Pilar", "45 mins", "PHP 500 - 700 roundtrip", 500, 700),
      ("Walk down the stone steps to the tidal shelf", "5 mins", "Free", 0, 0),
  ],
  rules=pack("reef", extra=[
      "Go in feet first and only where the guide points -- the pool edges are undercut and the rock is sharp.",
      "Do not go out onto the shelf on a rising tide; the current across it is faster than it looks.",
      "Carry your rubbish back up the steps. There is no bin service on the shelf.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Brgy. Pilar Tourism and Safety Marshals", "Tide advisories and pool safety watch", "Magpupungko Entrance Gate, Brgy. Pilar", 1),
  ])

D("sohoton-cove-bucas-grande", "Sohoton Cove and Bucas Grande",
  muncity=socorro, province="surigao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.6256, lon=125.9686,
  summary="Emerald karst lagoons reachable only at low tide, luminous sea caves, and a sanctuary of stingless golden jellyfish.",
  fee_label="PHP 200 Eco-Tour Fee", fee_min=200,
  signal_label="Weak Signal - Download Offline", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-emerald-950 to-cyan-800",
  traffic=430, ret=55, peak="3,4,5,6,7",
  story=(
      "Tucked inside Bucas Grande Island south of Siargao, Sohoton Cove is a labyrinth of karst limestone islets encircling a hidden emerald lagoon whose narrow horseshoe entrance submerges completely at high tide -- boats have to time the gap and duck through it.",
      "Protected by the people of Socorro, the cove is one of the few places on Earth hosting seasonal blooms of stingless spotted jellyfish, Mastigias papua, in Tojoman Lagoon. The jellyfish lost their sting over generations in a lagoon with no predators, and the local boatmen were the ones who pushed for the sanctuary rules.",
      "March to July for peak jellyfish season and the calmest crossings from Hayanggabon or General Luna."
  ),
  logistics=(
      "Surigao City Airport (SUG) or Sayak Airport, Siargao (IAO)",
      "PHP 200 municipal environmental and mandatory boat guide transfer fee; PHP 150 paddle boat inside Tojoman Lagoon.",
      "Cash only inside Sohoton Cove. ATMs available in Claver and Surigao City."
  ),
  legs=[
      ("Van or bus, Surigao City to Hayanggabon Port, Claver", "1.5 hrs", "PHP 150", 150, 150),
      ("Pumpboat, Hayanggabon Port to Socorro / Sohoton", "45 mins", "PHP 1,800 - 2,500 (chartered)", 1800, 2500),
      ("Transfer to small paddle boat at the cove entrance", "Tide-dependent", "PHP 150", 150, 150),
  ],
  rules=pack("cave", "island", extra=[
      "Transfer to the electric or paddle boats inside the inner lagoon -- motor oil is what the sanctuary rules exist to keep out.",
      "Never lift a stingless jellyfish out of the water; air exposure tears the bell.",
      "Check the tide table with the Socorro boatmen before departing. The cove entrance closes with the tide, not with the schedule.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Socorro Sohoton Lagoon Boatmen Association", "LGU-accredited cave and lagoon guides", "Sohoton Visitor Center, Bucas Grande", 1),
      ("Socorro Municipal Tourism Office", "Permits, tide advisories and homestay matching", "Socorro Municipal Hall", 1),
  ])

D("guyam-daku-naked-islands", "Guyam, Daku and Naked Islands",
  muncity=general_luna, province="surigao-del-norte", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=9.7819, lon=126.1725,
  summary="Siargao's three-island hop: a coconut islet you can walk around in four minutes, a fishing village beach with the island's best lunch, and a bare sandbar with nothing on it at all.",
  fee_label="PHP 150 total island fees + boat", fee_min=150,
  signal_label="Patchy signal between islands", signal_good=False,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-amber-700",
  traffic=700, ret=66, peak=DRY,
  story=(
      "Guyam is a single sandy outcrop with a stand of coconuts and nothing else; Daku -- Surigaonon for big -- has a genuine fishing barangay whose families cook the catch for visitors; Naked Island is a pure sandbar that goes under at the highest tides and has never had a tree on it.",
      "The three-island tour is run almost entirely by General Luna's boat operators association, which sets the tariff, assigns boats in rotation so no family is squeezed out, and funds the clean-up crews. The Daku lunch arrangement, where visitors buy fish at the market and a household cooks it, is a local invention.",
      "March to June for flat water. Avoid the days right after a habagat blow, when the sandbar is cut up and the crossing is rough."
  ),
  logistics=(
      "Sayak Airport (IAO), then General Luna boat terminal",
      "PHP 50 per island environmental fee on Guyam, Daku and Naked; PHP 1,500 - 2,000 boat for up to 6 pax; cooking service on Daku PHP 300 - 500 per group.",
      "Cash only once you leave General Luna. Buy the fish and rice at the GL market before boarding."
  ),
  legs=[
      ("Walk or habal-habal to the General Luna boat terminal", "10 mins", "PHP 50", 50, 50),
      ("Outrigger boat, three-island circuit", "Full day, 15 - 40 mins between islands", "PHP 1,500 - 2,000 (up to 6 pax)", 1500, 2000),
  ],
  rules=pack("island", "reef", extra=[
      "Naked Island has no shade and no toilet by design -- bring water and take everything back with you.",
      "Daku is a working barangay. Ask before walking between houses or photographing boats and drying fish.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("General Luna Boat Operators Association", "Rotational island-hopping boats at the posted tariff", "GL Boat Terminal, Brgy. Poblacion", 1),
      ("Daku Island Women's Cooking Group", "Household cooking of visitor-bought catch", "Daku Island, Brgy. Daku", 0),
  ])

D("del-carmen-mangroves", "Del Carmen Mangrove Forest",
  muncity=del_carmen, province="surigao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.8661, lon=125.9361,
  summary="The largest contiguous mangrove stand in the Philippines, paddled at dawn on a boardwalk-and-kayak route most Siargao visitors drive straight past.",
  fee_label="PHP 50 + PHP 300 kayak", fee_min=50,
  signal_label="Weak signal in the channels", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-green-950 to-emerald-700",
  traffic=180, ret=52, peak=DRY,
  story=(
      "More than 4,200 hectares of mangrove fill the bay behind Del Carmen, a Ramsar-listed wetland of eighteen species growing in channels deep enough to paddle at any tide. It survived because Del Carmen's council banned charcoal cutting and put its own fishermen on patrol.",
      "The Bantay Bakhaw patrol is now the guiding service: former cutters who can name every species and find the saltwater crocodiles that recolonised the inner channels. The boardwalk was built by community labour and the fee maintains it.",
      "First light, 5:30 to 7:30 AM, for herons, kingfishers and flying foxes leaving the roost."
  ),
  logistics=(
      "Sayak Airport (IAO), 10 minutes to the Del Carmen boardwalk",
      "PHP 50 environmental fee; PHP 300 kayak per person; PHP 800 guided motorboat channel tour for up to 5.",
      "Cash only at the boardwalk desk."
  ),
  legs=[
      ("Van or habal-habal, General Luna to Del Carmen", "45 - 60 mins", "PHP 150 - 300", 150, 300),
      ("Walk the boardwalk or take a kayak from the Bantay Bakhaw desk", "1 - 2 hrs", "PHP 300", 300, 300),
  ],
  rules=pack("marsh", "lake", extra=[
      "Saltwater crocodiles live in the inner channels. Stay in the boat and keep hands inboard.",
      "Do not break or cut mangrove props for a photograph angle.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Bantay Bakhaw Mangrove Patrol", "Former cutters now LGU mangrove guides and paddlers", "Del Carmen Boardwalk Desk", 1),
  ])

D("maasin-river-siargao", "Maasin River Palm Bend",
  muncity=general_luna, province="surigao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.8369, lon=126.0744,
  summary="A bend in a quiet irrigation river where a single leaning coconut has become Siargao's most-photographed tree, and the swimming is better than the photo.",
  fee_label="PHP 20 Entrance", fee_min=20,
  signal_label="Weak signal", signal_good=False,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-emerald-900 to-lime-800",
  traffic=240, ret=60, peak=DRY,
  story=(
      "Maasin is Surigaonon for salty, from the brackish lower reach of the river. The famous leaning palm grew out over the water on its own and the rope swing was put there by boys from the barangay long before the first camera.",
      "The river is working infrastructure: it drains the rice land behind General Luna and the banks are planted by families who have farmed them for generations. The entrance fee is a barangay collection that pays the two caretakers who clear the bank.",
      "Mid-morning on a weekday; weekends and late afternoons the bend is queued for the swing."
  ),
  logistics=(
      "Sayak Airport (IAO); the river is on the General Luna - Del Carmen road",
      "PHP 20 barangay entrance. Rope swing use is free; a caretaker spots the landing.",
      "Cash only; a PHP 20 coin is enough."
  ),
  legs=[
      ("Habal-habal or scooter, General Luna to Maasin bridge", "20 mins", "PHP 150 - 250 roundtrip", 150, 250),
  ],
  rules=pack("lake", extra=[
      "Use the swing one at a time and only with the caretaker watching the landing zone.",
      "No soap, no shampoo and no bottles in the river -- the farms downstream use this water.",
      "Park scooters off the road surface; the bridge is a single lane.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Brgy. Maasin Caretakers", "Bank maintenance, swing spotting and parking", "Maasin Bridge, General Luna road", 1),
  ])

D("taktak-falls-santa-monica", "Taktak Falls",
  muncity=santa_monica, province="surigao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=10.0022, lon=126.0244,
  summary="Siargao's only real waterfall, a wide low curtain dropping into a cold swimming basin in the island's quiet north.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="No signal at the falls", signal_good=False,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-teal-900 to-emerald-800",
  traffic=130, ret=48, peak="6,7,8,9,10,11,12",
  story=(
      "Taktak is the Surigaonon word for the sound of dripping, and the falls live up to it in dry months -- a wide low sheet rather than a column. After rain it fills the whole rock face and the basin turns milky.",
      "Santa Monica, still called Sapao by everyone on the island, is Siargao's least-visited municipality, and the falls are its own picnic place. The fee is a barangay collection and the tables under the trees were built by the same families who use them on Sundays.",
      "July to December, after the rains have put water over the whole face. In April it can be a trickle."
  ),
  logistics=(
      "Sayak Airport (IAO), then the north coast road through Santa Monica",
      "PHP 30 barangay entrance; cottage and table rental PHP 150 - 250.",
      "Cash only. Nearest cash-out is Dapa or General Luna."
  ),
  legs=[
      ("Scooter or habal-habal, General Luna to Santa Monica", "1 hr 15 mins", "PHP 700 - 900 roundtrip", 700, 900),
      ("Short walk from the roadside to the basin", "5 mins", "Free", 0, 0),
  ],
  rules=pack("waterfall", extra=[
      "The rock lip above the falls is slick year round; stay off it.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Santa Monica Municipal Tourism Desk", "Directions, cottage booking and safety watch", "Santa Monica (Sapao) Municipal Hall", 1),
  ])

D("pacifico-beach", "Pacifico Beach and the North Siargao Breaks",
  muncity=san_isidro, province="surigao-del-norte", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=9.9775, lon=126.0875,
  summary="A long empty reef beach on Siargao's north-east shoulder with an uncrowded left-hander and almost none of General Luna's traffic.",
  fee_label="Free", fee_min=0,
  signal_label="Weak signal; no data at the break", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-sky-950 to-cyan-800",
  traffic=150, ret=72, peak=SURF_SEASON,
  story=(
      "Pacifico faces the open Pacific with no island in front of it, which is why it picks up swell when General Luna is flat. The break is a reef left that works best on a mid tide, and on most days there are more fishermen on the beach than surfers in the water.",
      "San Isidro is a farming and fishing municipality that has deliberately kept development low; the handful of surf camps here are family-run and the instructors are from the barangay. The beach is also a turtle nesting shore, patrolled by the barangay from May.",
      "September to March for swell. Arrive early -- the road from General Luna takes well over an hour."
  ),
  logistics=(
      "Sayak Airport (IAO), 1 hr 30 mins by scooter via the east coast road",
      "No entrance fee. Board rental PHP 400 - 500 per day, lessons PHP 600 per hour from the local camps.",
      "Cash only. There is no ATM in San Isidro."
  ),
  legs=[
      ("Scooter or habal-habal, General Luna to Pacifico", "1 hr 20 mins", "PHP 800 - 1,000 roundtrip", 800, 1000),
  ],
  rules=pack("surf", "reef", extra=[
      "Turtle nests are marked with stakes between May and September. Do not drive, dig or set up over a marked patch.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("San Isidro Surf Instructors Group", "Barangay-based lessons and board rental", "Brgy. Pacifico beachfront", 1),
      ("Brgy. Pacifico Turtle Watch", "Nest marking and night patrol volunteers", "San Isidro Municipal Hall", 1),
  ])

D("alegria-fossil-beach", "Alegria Beach and the Siargao Fossil Shelf",
  muncity=alegria_sn, province="surigao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.9981, lon=126.0439,
  summary="A north-coast beach where an uplifted reef shelf has left coral heads and shells fossilised in the rock above the waterline.",
  fee_label="Free", fee_min=0,
  signal_label="Weak signal", signal_good=False,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-stone-800 to-emerald-800",
  traffic=70, ret=42, peak=DRY,
  story=(
      "The shelf behind Alegria's beach is old reef that tectonic uplift lifted clear of the sea, and the coral structures and shell casts are still legible in the rock. Siargao sits on the edge of the Philippine Trench, which is why the whole island is rimmed with raised limestone.",
      "Alegria is a quiet farming and fishing town on the road nobody takes. Its tourism desk runs a short geology-and-shoreline walk that is the only guided interpretation of the fossil shelf anywhere on the island.",
      "Low tide, any dry month, with the morning sun behind you for reading the fossil casts."
  ),
  logistics=(
      "Sayak Airport (IAO) via the Santa Monica - Alegria north road",
      "No fee. Guided shoreline walk PHP 300 per group through the municipal tourism desk.",
      "Cash only; no ATM in Alegria."
  ),
  legs=[
      ("Scooter or habal-habal, General Luna to Alegria", "1 hr 30 mins", "PHP 900 - 1,100 roundtrip", 900, 1100),
  ],
  rules=pack("reef", extra=[
      "Do not hammer, chip or pocket fossil material; it is protected and it is also the only reason to come.",
      "The shelf is sharp and undercut. Closed shoes, and stay off it on a rising tide.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Alegria Municipal Tourism Desk", "Guided fossil shelf and shoreline walk", "Alegria Municipal Hall, Surigao del Norte", 1),
  ])

# ================================================= SURIGAO CITY MAINLAND =====

D("mabua-pebble-beach", "Mabua Pebble Beach",
  muncity=surigao_city, province="surigao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.8178, lon=125.4486,
  summary="A beach of smooth grey stones instead of sand, loud with the rattle of pebbles dragging back with every wave.",
  fee_label="PHP 20 Entrance", fee_min=20,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-slate-800 to-teal-800",
  traffic=200, ret=64, peak=DRY,
  story=(
      "Mabua has no sand at all. The shore is a bank of grey stones rounded by the Surigao Strait, and the sound they make withdrawing under a wave is the reason people sit there at dusk rather than swim.",
      "It is Surigao City's own beach, fifteen minutes from the plaza, and the cottages along it are family businesses that have been there for decades. The cliff path at the north end leads to Buenavista Cave.",
      "Late afternoon, 4:30 to 6:00 PM, when the strait goes silver and the stone rattle carries."
  ),
  logistics=(
      "Surigao City Airport (SUG) or Surigao City Integrated Bus Terminal",
      "PHP 20 barangay entrance; cottage PHP 200 - 400 for the day.",
      "Card and GCash work in Surigao City proper; bring cash for the cottages."
  ),
  legs=[
      ("Tricycle or multicab, Surigao City plaza to Mabua", "15 - 20 mins", "PHP 100 - 150", 100, 150),
  ],
  rules=pack("reef", extra=[
      "The stones are a natural sea defence for the barangay. Taking them away is prohibited.",
      "The drop-off is close in and the strait current is strong. Swim in front of the cottages, not off the point.",
      "Footwear on -- the stones get genuinely hot by midday.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Mabua Beach Cottage Owners Association", "Cottages, parking and swim safety watch", "Brgy. Mabua, Surigao City", 1),
      ("Surigao City Tourism Office", "City and strait itineraries, Buenavista Cave permits", "Surigao City Hall", 1),
  ])

D("buenavista-cave-surigao", "Buenavista Cave",
  muncity=surigao_city, province="surigao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.8161, lon=125.4506,
  summary="A short, high-ceilinged cave above Mabua with a clear subterranean pool at the end of it, a twenty-minute climb from the pebble beach.",
  fee_label="PHP 50 + guide fee", fee_min=50,
  signal_label="No signal inside", signal_good=False,
  difficulty="Moderate", duration="2 - 3 hours", gradient="from-stone-900 to-emerald-900",
  traffic=110, ret=38, peak=DRY,
  story=(
      "The cave opens in the limestone ridge behind Mabua and runs back to a still, cold pool fed by seepage -- shallow enough to stand in and clear enough to see the floor. Shafts in the roof drop light into the main chamber at midday.",
      "Barangay Buenavista runs the cave itself: the steps, the handrail and the guide roster are all community-built, and no one is allowed in without one of their guides. The arrangement has kept the formations intact.",
      "Between 10:00 AM and 1:00 PM, when the roof shafts light the chamber. Avoid visiting after heavy rain."
  ),
  logistics=(
      "Surigao City Airport (SUG); the cave shares the Mabua access road",
      "PHP 50 entrance; PHP 200 - 300 mandatory barangay guide per group; helmet and lamp included.",
      "Cash only at the barangay desk."
  ),
  legs=[
      ("Tricycle, Surigao City to Brgy. Buenavista / Mabua", "20 mins", "PHP 100 - 150", 100, 150),
      ("Walk and climb from the barangay desk to the cave mouth", "20 mins", "Included in guide fee", 0, 0),
  ],
  rules=pack("cave", extra=[
      "Swim in the inner pool only with the guide present; the floor shelves away sharply at the back.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Brgy. Buenavista Cave Guides", "Mandatory accredited cave guiding with lamps and helmets", "Brgy. Buenavista desk, Surigao City", 1),
  ])

D("dayasan-floating-village", "Day-asan Floating Village",
  muncity=surigao_city, province="surigao-del-norte", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=9.8244, lon=125.4711,
  summary="A barangay built entirely on stilts over a mangrove channel, with boardwalks for streets and a paddled boat tied to every porch.",
  fee_label="Free (boat PHP 300)", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-cyan-900 to-slate-800",
  traffic=120, ret=56, peak=DRY,
  story=(
      "Day-asan sits over water on timber piles, its houses linked by plank walkways and its channels doubling as roads. The village grew around fishing and seaweed farming in the mangrove flats north of Surigao City and has never been filled in or moved ashore.",
      "This is somebody's neighbourhood before it is a destination, and the tour is run by the barangay's own boatmen -- a paddled circuit of the channels, the seaweed lines and the mangrove edge, with a stop at the community's oyster racks.",
      "Early morning while the fishing boats are coming in, or an hour before sunset when the channels go still."
  ),
  logistics=(
      "Surigao City Airport (SUG), 20 minutes to Day-asan",
      "No entrance fee. Paddled boat circuit PHP 300 - 500 per boat. Seafood meals at the village eatery PHP 150 - 300.",
      "Cash only in the village. GCash works in Surigao City proper."
  ),
  legs=[
      ("Multicab or tricycle, Surigao City to Day-asan", "20 - 25 mins", "PHP 100 - 150", 100, 150),
      ("Paddled boat circuit of the channels with a barangay boatman", "45 - 60 mins", "PHP 300 - 500", 300, 500),
  ],
  rules=pack("heritage-town", "marsh", extra=[
      "The walkways pass directly under people's windows. Keep your voice down and do not photograph into a house.",
      "Ask a boatman before stepping onto any private landing or oyster rack.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Day-asan Boatmen and Seaweed Farmers Group", "Paddled village and mangrove circuits", "Day-asan barangay hall landing", 1),
  ])

D("basul-island", "Basul Island",
  muncity=surigao_city, province="surigao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.7844, lon=125.5281,
  summary="A small coral island half an hour off Surigao City with a sandbar that appears at low tide and no development on it whatsoever.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="Weak signal on the island", signal_good=False,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-emerald-700",
  traffic=90, ret=58, peak=DRY,
  story=(
      "Basul is one of the little coral islands scattered across the mouth of the Surigao Strait, rimmed by a shallow reef flat that dries into a sandbar on a big low tide. There is no resort, no power and no shop.",
      "Surigao City's boat operators run day trips from the Lipata and city wharves, and the island's reef is part of a municipal marine protected area patrolled by Bantay Dagat volunteers from the nearest coastal barangays.",
      "March to June, on a morning low tide, when the sandbar is widest and the strait is flat."
  ),
  logistics=(
      "Surigao City Airport (SUG); boats leave from the city boulevard wharf",
      "PHP 50 environmental fee; PHP 1,500 - 2,500 chartered boat for up to 10 pax.",
      "Cash only. There is nothing to buy on the island -- carry water, food and shade."
  ),
  legs=[
      ("Tricycle to the Surigao City boulevard wharf", "10 mins", "PHP 50", 50, 50),
      ("Chartered outrigger boat to Basul Island", "30 - 40 mins", "PHP 1,500 - 2,500 (up to 10 pax)", 1500, 2500),
  ],
  rules=pack("island", "reef", extra=[
      "There is no fresh water and no toilet. Plan for that rather than improvising on the reef flat.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Surigao City Boat Operators (Boulevard Wharf)", "Island charters at the posted municipal tariff", "Surigao City Boulevard Wharf", 1),
  ])

D("lake-mainit", "Lake Mainit",
  muncity=mainit, province="surigao-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.5222, lon=125.5231,
  summary="The fourth-largest and deepest lake in the Philippines, worked by fishermen for the pijanga found nowhere else, and visited by almost no one.",
  fee_label="Free (boat PHP 500)", fee_min=0,
  signal_label="Weak signal on the lake", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-emerald-950 to-slate-800",
  traffic=80, ret=46, peak=DRY,
  story=(
      "Mainit means hot in Cebuano, after the warm springs around its edge. The lake covers about 14,000 hectares and drops past 200 metres, which makes it the deepest in the country, and it drains north through the Tubay river to Butuan Bay.",
      "Eight municipalities across two provinces share the lake through a joint management alliance. The endemic pijanga, a small silvery fish found only here, is the fishery the lakeside barangays live on, and overfishing is the live local issue.",
      "Dry season mornings, before the afternoon wind puts a chop on the water."
  ),
  logistics=(
      "Butuan Airport (BXU) or Surigao City Airport (SUG); Mainit is on the Surigao - Butuan highway",
      "No entrance fee. Fishing boat hire PHP 500 - 800 for a half-day lake circuit through the barangay.",
      "Cash only around the lake. Nearest ATMs are in Surigao City and Butuan."
  ),
  legs=[
      ("Bus or van, Surigao City or Butuan to Mainit poblacion", "1 - 1.5 hrs", "PHP 100 - 180", 100, 180),
      ("Fishing boat from the lakeside barangay landing", "2 - 3 hrs", "PHP 500 - 800", 500, 800),
  ],
  rules=pack("lake", extra=[
      "Do not buy undersized pijanga; the size limit is what the lake alliance is trying to enforce.",
      "Life vests on -- this is the deepest lake in the country and the weather turns quickly.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Lake Mainit Development Alliance", "Lake information, boat referrals and fishery rules", "Mainit Municipal Hall, Surigao del Norte", 1),
      ("Mainit Lakeside Fisherfolk Association", "Boatmen and pijanga fishery interpretation", "Brgy. Magpayang landing, Mainit", 0),
  ])

# ================================================== SURIGAO DEL SUR =========

D("enchanted-river-hinatuan", "Hinatuan Enchanted River",
  muncity=hinatuan, province="surigao-del-sur", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=8.3661, lon=126.3344,
  summary="A short, impossibly blue spring-fed river that rises from underwater caves and runs straight into the sea, with a fish-feeding bell at noon.",
  fee_label="PHP 100 Entrance", fee_min=100,
  signal_label="Weak signal at the river", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-sky-900 to-cyan-700",
  traffic=680, ret=59, peak=DRY,
  story=(
      "The river is barely 500 metres long and comes out of a deep karst spring whose source divers have never fully traced -- the colour is the cave system beneath, not a mineral. Local Kamayo tradition holds that engkanto placed it there, which is where the name comes from, and the fish that gather at the midday feeding are treated as belonging to the river rather than to anyone.",
      "Hinatuan runs the site as a municipal park with a strict schedule: swimming stops shortly before the noon feeding, the bell rings, and the fish come up to the mouth of the spring. The surrounding barangays staff the gate, the cottages and the boats.",
      "Arrive before 10:00 AM to swim, then stay for the noon fish feeding. Avoid weekends and Holy Week, when the park fills by eight."
  ),
  logistics=(
      "Butuan Airport (BXU) or Davao Airport (DVO), then bus to Hinatuan",
      "PHP 100 entrance; PHP 300 - 600 cottage; PHP 150 life vest; PHP 500 boat to the river mouth and the mangrove channel.",
      "Cash only at the park. GCash cash-out and an ATM are available in Hinatuan poblacion."
  ),
  legs=[
      ("Bus or van, Butuan or Davao to Hinatuan", "4 - 6 hrs", "PHP 350 - 500", 350, 500),
      ("Tricycle or habal-habal, Hinatuan poblacion to the Enchanted River", "20 - 25 mins", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("lake", extra=[
      "Swimming closes before the noon feeding and does not reopen until it is finished. The rule is not negotiable.",
      "Do not feed the fish yourself or bring food to the water's edge.",
      "Life vests are required in the deep section above the spring mouth.",
  ]),
  phrases=say("kamayo"),
  guides=[
      ("Hinatuan Enchanted River Park Staff", "Municipal park wardens, vests and boat dispatch", "Brgy. Talisay, Hinatuan", 1),
      ("Hinatuan Bangkeros Association", "Boat trips to the river mouth and mangrove channel", "Enchanted River boat landing", 1),
  ])

D("tinuy-an-falls", "Tinuy-an Falls",
  muncity=bislig, province="surigao-del-sur", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=8.1897, lon=126.1589,
  summary="A 95-metre-wide, three-tiered whitewater curtain framed by lush dipterocarp forest, often called the Niagara of the Philippines.",
  fee_label="PHP 100 Entrance", fee_min=100,
  signal_label="Weak Signal - Download Offline", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-emerald-900 to-teal-700",
  traffic=600, ret=57, peak=DRY,
  story=(
      "The name comes from the Kamayo and Visayan root tuyo, a deliberate or purposeful act. Local oral history recounts how early Manobo and Kamayo settlers navigated the Bislig river rapids and came upon the misty canyon, treating the cascading mist as a cleansing threshold to be crossed on purpose.",
      "The surrounding forests belong to the ancestral watershed of the Mandaya and Manobo communities, who have long protected the upper river tributaries feeding the falls. The raft operators and eco-wardens at the basin are from Barangay Burboanan.",
      "Morning between 9:00 and 11:00 AM, when sunlight reaches into the gorge and throws a rainbow across the main cascade."
  ),
  logistics=(
      "Butuan Airport (BXU) or Davao Airport (DVO)",
      "PHP 100 environmental and entrance fee; PHP 250 optional bamboo raft ride under the curtain; PHP 300 - 500 cottage.",
      "Cash only at the site. ATMs and GCash cash-out are available in Mangagoy town proper."
  ),
  legs=[
      ("Van or bus to Mangagoy, Bislig", "4.5 - 5 hrs", "PHP 350 - 450", 350, 450),
      ("Habal-habal or tricycle, Mangagoy to Brgy. Burboanan", "35 - 45 mins", "PHP 300 - 400 roundtrip", 300, 400),
  ],
  rules=pack("waterfall", "ancestral", extra=[
      "Life vests are mandatory on the bamboo raft that goes close to the main cascade.",
      "Respect the quiet zones maintained by the barangay eco-wardens.",
  ]),
  phrases=say("kamayo"),
  guides=[
      ("Burboanan Eco-Guides Association", "LGU-accredited raft and trail guides", "Brgy. Burboanan Tourism Desk", 1),
      ("Bislig Baywalk Kamayo Kitchen", "Community-run seafood and kinilaw eatery", "Mangagoy Poblacion, Bislig City", 0),
  ])

D("britania-islands", "Britania Group of Islands",
  muncity=san_agustin, province="surigao-del-sur", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=9.0317, lon=126.1403,
  summary="Twenty-four islets and sandbars scattered across a shallow turquoise bay, hopped in a day from a single jump-off wharf.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="Patchy signal between islands", signal_good=False,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-teal-700",
  traffic=400, ret=61, peak=DRY,
  story=(
      "The group is a drowned limestone ridge: twenty-four islets, the best known being Naked, Hagonoy, Hiyor-Hiyoran and Boslon, sitting in water shallow enough to wade between some of them at low tide. Naked Island is a bare sandbar; Hagonoy has a cave you can swim into.",
      "San Agustin's boat operators run the circuit under a municipal cooperative with a posted tariff and a rotation list, so the work is spread across the barangays on the bay. The islets are inside a municipal marine protected area.",
      "March to June for flat, clear water. The bay gets choppy and the circuit is shortened from October through January."
  ),
  logistics=(
      "Butuan Airport (BXU) then bus to San Agustin, or Tandag Airport (TDG)",
      "PHP 50 environmental fee per person; PHP 1,200 - 1,800 boat for up to 8 pax covering four islets; PHP 300 cottage.",
      "Cash only at the wharf and on the islands. Nearest ATM is in Tandag or Bislig."
  ),
  legs=[
      ("Bus or van, Butuan to San Agustin", "3 - 4 hrs", "PHP 250 - 350", 250, 350),
      ("Tricycle, San Agustin poblacion to Britania wharf", "15 mins", "PHP 80 - 120", 80, 120),
      ("Cooperative boat, island-hopping circuit", "Full day", "PHP 1,200 - 1,800 (up to 8 pax)", 1200, 1800),
  ],
  rules=pack("island", "reef"),
  phrases=say("kamayo"),
  guides=[
      ("Britania Boat Operators Cooperative", "Rotational island-hopping boats at the municipal tariff", "Britania Wharf, San Agustin", 1),
      ("San Agustin Municipal Tourism Office", "Fees, weather advisories and homestay list", "San Agustin Municipal Hall", 1),
  ])

D("ayoke-cantilan", "Ayoke Island and the Cantilan Heritage Coast",
  muncity=cantilan, province="surigao-del-sur", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=9.3344, lon=125.9775,
  summary="Known as the Cradle of Towns in Surigao del Sur, pairing Spanish-era coastal heritage with uncrowded Pacific surf islands.",
  fee_label="PHP 50 Eco-Fee", fee_min=50,
  signal_label="4G Smart; weak Globe on the island", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-teal-900 to-emerald-700",
  traffic=180, ret=63, peak=SURF_SEASON,
  story=(
      "Established in 1791, Cantilan is revered as the Cradle of Towns because the neighbouring municipalities of Carrascal, Madrid, Carmen and Lanuza all branched out from its original coastal parish. The old plaza, the church and the bahay-na-bato along it are still the centre of town life.",
      "Offshore lies Ayoke Island, a quiet fishing community facing the Philippine Trench, known for uncrowded reef breaks, limestone coves and centuries-old Cantilangnon maritime traditions. The boat cooperative at Consuelo wharf is the island's own.",
      "March to August for glassy turquoise water; November to February for Pacific swell if you are there to surf."
  ),
  logistics=(
      "Surigao City Airport (SUG) or Tandag Airport (TDG)",
      "PHP 50 municipal environmental and island conservation fee; PHP 800 - 1,200 chartered boat good for 6 pax.",
      "GCash is accepted in Cantilan town centre; bring small peso bills for Ayoke Island homestays."
  ),
  legs=[
      ("Bus or van to Cantilan terminal", "2.5 hrs from Surigao / 1.5 hrs from Tandag", "PHP 180 - 250", 180, 250),
      ("Pumpboat, Consuelo Port to Ayoke Island", "25 - 30 mins", "PHP 800 - 1,200 (up to 6 pax)", 800, 1200),
  ],
  rules=pack("island", "heritage-town", extra=[
      "Register at the Municipal Tourism Office near Cantilan Plaza before chartering a boat.",
      "Do not step on live table corals during low tide around Ayoke's western sandbar.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Ayoke Fisherfolk Boat Cooperative", "Accredited island-hopping and surf boatmen", "Consuelo Wharf, Cantilan", 1),
      ("Cantilan Heritage Walking Guild", "Local historians and old town tour", "Cantilan Municipal Hall", 1),
  ])

D("laswitan-lagoon", "Laswitan Lagoon",
  muncity=cortes, province="surigao-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.2764, lon=126.2050,
  summary="A natural rock amphitheatre on the Pacific cliff edge that fills with a calm tidal pool while the open ocean smashes into the wall a few metres away.",
  fee_label="PHP 20 Entrance", fee_min=20,
  signal_label="Weak signal at the cliff", signal_good=False,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-slate-900 to-cyan-800",
  traffic=130, ret=50, peak=DRY,
  story=(
      "Laswitan is a basin cut into the raised coral terrace of the Cortes coast. At low tide it holds a flat, protected pool; at high tide the Pacific pours over the rim in sheets, which is where the Surigaonon name -- from the sound of water slapping -- comes from.",
      "The site is barangay-run, with concrete steps and a viewing deck built by the LGU and a caretaker who reads the swell for visitors. Cortes is a small coastal municipality between Tandag and Madrid that very few itineraries include.",
      "Low tide in a calm month, March through June. In the northeast monsoon the rim is genuinely dangerous."
  ),
  logistics=(
      "Tandag Airport (TDG), 30 minutes north along the coastal road",
      "PHP 20 barangay entrance; PHP 150 - 250 cottage or table.",
      "Cash only. Nearest ATM is in Tandag City."
  ),
  legs=[
      ("Van or jeep, Tandag City to Cortes", "30 - 40 mins", "PHP 60 - 100", 60, 100),
      ("Tricycle or habal-habal to the Laswitan viewpoint", "10 mins", "PHP 50 - 80", 50, 80),
  ],
  rules=pack("reef", extra=[
      "Do not climb onto the outer rim when there is swell. People have been swept off it.",
      "Enter the pool only at low tide and only where the caretaker points.",
      "Carry rubbish back out; the cliff has no collection.",
  ]),
  phrases=say("kamayo"),
  guides=[
      ("Brgy. Laswitan Caretakers, Cortes", "Swell advisories and pool safety watch", "Laswitan viewing deck, Cortes", 1),
  ])

D("cagwait-white-beach", "Cagwait White Beach",
  muncity=cagwait, province="surigao-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.8831, lon=126.2928,
  summary="A long crescent of fine white sand on a protected Pacific bay, with a gentle shelf that makes it the best swimming beach on this coast.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-amber-700",
  traffic=190, ret=70, peak=DRY,
  story=(
      "Cagwait Bay curves in behind a headland that takes the Pacific swell off it, leaving a two-kilometre beach with a shallow sand shelf -- unusual on a coast that is mostly cliff, sinkhole and reef.",
      "The beach is Surigao del Sur's main local holiday shore and fills with families from Tandag and Bislig on weekends. The cottages, boats and food stalls are run by Cagwait families under a barangay association, and the Pintados festival in June is built around the bay.",
      "Weekday mornings for an empty beach; June for the Pintados festival if you want the opposite."
  ),
  logistics=(
      "Tandag Airport (TDG), 1 hour south; buses from Butuan and Davao pass Cagwait",
      "PHP 30 entrance; PHP 300 - 600 cottage; PHP 500 boat to the bay's small islets.",
      "GCash cash-out in Cagwait poblacion; cash for cottages and food stalls."
  ),
  legs=[
      ("Bus or van, Tandag or Bislig to Cagwait", "1 - 1.5 hrs", "PHP 100 - 160", 100, 160),
      ("Tricycle, Cagwait poblacion to the beach", "10 mins", "PHP 40 - 60", 40, 60),
  ],
  rules=pack("reef", extra=[
      "The stretch in front of the cottages is the designated swim zone; the headland ends have rip current.",
      "Glass bottles are not allowed on the sand.",
  ]),
  phrases=say("kamayo"),
  guides=[
      ("Cagwait Beach Cottage Owners Association", "Cottages, boats and beach safety watch", "Brgy. Poblacion, Cagwait", 1),
  ])

D("lanuza-surf", "Lanuza Surf Beach",
  muncity=lanuza, province="surigao-del-sur", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=9.2369, lon=126.0631,
  summary="A beach break in a small Pacific town that runs its own surf contest and has no surf industry at all the rest of the year.",
  fee_label="Free (board rental PHP 300)", fee_min=0,
  signal_label="4G Smart and Globe in town", signal_good=True,
  difficulty="Moderate", duration="Full day", gradient="from-sky-950 to-teal-800",
  traffic=110, ret=76, peak="10,11,12,1,2,3",
  story=(
      "Lanuza faces the Pacific straight on, and from October to March the swell arrives as a beach break that is forgiving by Siargao standards. The town has run the Lanuza Surfing Festival since the early 2000s, started by local boys who learned on homemade boards.",
      "It is still a fishing town first. The instructors are from the barangay, the boards are shared, and outside the swell season there is nothing to rent -- which is exactly why the lineup is never crowded.",
      "November to February for the most consistent swell; the festival is usually held in the fourth quarter."
  ),
  logistics=(
      "Tandag Airport (TDG), 45 minutes north",
      "No entrance fee. Board rental PHP 300 - 400 per day, lessons PHP 400 - 600 per hour from the local surf club.",
      "Cash only for boards and lessons; GCash works in Lanuza poblacion."
  ),
  legs=[
      ("Van or jeep, Tandag City to Lanuza", "45 mins", "PHP 70 - 120", 70, 120),
      ("Walk or tricycle to the beach break", "5 - 10 mins", "PHP 30", 30, 30),
  ],
  rules=pack("surf", extra=[
      "Out of season there are no boards and no instructors. Check with the surf club before travelling for waves.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Lanuza Surf Club", "Barangay-based lessons, board sharing and contest info", "Lanuza Municipal Tourism Office", 1),
  ])

D("carac-an-falls", "Carac-an Falls",
  muncity=madrid, province="surigao-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.2600, lon=125.9800,
  summary="A broad two-step waterfall in Madrid's interior with a natural rock slide and a basin deep enough to jump into, reached on a short river walk.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="No signal at the falls", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-950 to-teal-700",
  traffic=95, ret=52, peak="6,7,8,9,10,11,12",
  story=(
      "The Carac-an river drops over two wide limestone steps before running out to the Cantilan coast, and the lower step has a worn chute that the barangay has turned into a natural slide. The upper basin is cold and deep.",
      "Madrid is one of the towns that branched off the old Cantilan parish, and the falls are its own picnic ground rather than a built attraction. The guides are barangay volunteers and the trail is maintained by community work days.",
      "Right after the rains, July to December, when there is enough water for the slide to work."
  ),
  logistics=(
      "Tandag Airport (TDG) or Surigao City (SUG); Madrid is on the coastal highway",
      "PHP 30 barangay entrance; PHP 100 - 200 optional guide; PHP 150 table.",
      "Cash only. Nearest ATM is in Cantilan or Tandag."
  ),
  legs=[
      ("Van or jeep, Cantilan or Tandag to Madrid", "20 - 50 mins", "PHP 50 - 100", 50, 100),
      ("Habal-habal to the trailhead, then a river walk", "20 mins ride + 15 mins walk", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("waterfall", extra=[
      "Use the slide feet first and only when a guide has checked the water level.",
      "The approach rocks are slick -- closed shoes, not slippers.",
  ]),
  phrases=say("kamayo"),
  guides=[
      ("Brgy. Carac-an Volunteer Guides, Madrid", "Trail guiding and slide safety watch", "Madrid Municipal Tourism Desk", 1),
  ])

D("sibadan-fish-cage", "Sibadan Fish Cage, Tandag Bay",
  muncity=tandag, province="surigao-del-sur", region=R,
  tier="Hidden Gem", category="Food & Market",
  lat=9.0781, lon=126.1992,
  summary="A floating restaurant on a working fish cage in Tandag Bay where you pick the fish out of the pen and eat it on the deck twenty minutes later.",
  fee_label="PHP 50 + meal", fee_min=50,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-cyan-900 to-amber-800",
  traffic=140, ret=74, peak="1,2,3,4,5,6,7,8,9,10,11,12",
  story=(
      "Sibadan is a mariculture cooperative off Tandag that added a deck and a kitchen to its pens. You board a small boat at the city wharf, pick a lapu-lapu or a bangus from the net, and it is cooked on the platform while you sit over the water.",
      "The cooperative is made up of Tandag fisherfolk who moved from open fishing to cage culture, and the restaurant is what makes the economics work. It is the most reliable place in Caraga to eat fish that was alive when you ordered it.",
      "Lunch, any month. Call ahead on a weekend -- the deck seats fewer than forty."
  ),
  logistics=(
      "Tandag Airport (TDG), 15 minutes to the city wharf",
      "PHP 50 boat transfer and platform fee; fish sold by weight, roughly PHP 350 - 600 per kilo cooked; rice and sides extra.",
      "Cash preferred on the platform; GCash works at the Tandag wharf office."
  ),
  legs=[
      ("Tricycle, Tandag City to the boat landing", "10 mins", "PHP 40 - 60", 40, 60),
      ("Boat transfer to the Sibadan platform", "10 - 15 mins", "PHP 50 per person", 50, 50),
  ],
  rules=pack("market", extra=[
      "Life vests are worn on the transfer boat, including for the short hop back.",
      "Do not drop anything into the pens -- plastic in a cage kills the stock.",
  ]),
  phrases=say("kamayo"),
  guides=[
      ("Sibadan Fish Cage Cooperative", "Mariculture platform restaurant and boat transfer", "Tandag City Wharf, Surigao del Sur", 1),
      ("Tandag City Tourism Office", "Bookings, bay advisories and city itineraries", "Tandag City Hall", 1),
  ])

D("danao-lake-san-miguel", "Danao Lake",
  muncity=san_miguel, province="surigao-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.9800, lon=126.0000,
  summary="A still inland lake ringed by forest in San Miguel's uplands, paddled on bamboo rafts, with a Manobo community on its shore.",
  fee_label="PHP 30 + raft PHP 150", fee_min=30,
  signal_label="No signal at the lake", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-emerald-950 to-slate-800",
  traffic=60, ret=44, peak=DRY,
  story=(
      "Danao is simply lake in Cebuano, and this one sits in a forested basin inland from the Surigao del Sur coast with no outlet visible from the shore. Bamboo rafts are the only craft on it.",
      "The barangays around the lake include Manobo families whose ancestral claim covers the watershed above it, and the guiding and raft service is run through the community. Logging pressure in the catchment is the reason the LGU brought visitors in at all.",
      "Dry season mornings. The access road is rough and becomes difficult after heavy rain."
  ),
  logistics=(
      "Tandag Airport (TDG) then van to San Miguel, then habal-habal",
      "PHP 30 barangay fee; PHP 150 bamboo raft; PHP 200 - 300 community guide.",
      "Cash only; carry small bills. No cash-out past San Miguel poblacion."
  ),
  legs=[
      ("Van or jeep, Tandag to San Miguel poblacion", "1 hr", "PHP 80 - 130", 80, 130),
      ("Habal-habal, San Miguel to Danao Lake", "45 mins on rough road", "PHP 300 - 400 roundtrip", 300, 400),
  ],
  rules=pack("lake", "ancestral"),
  phrases=say("kamayo"),
  guides=[
      ("Danao Lake Community Guides, San Miguel", "Raft service and watershed interpretation", "San Miguel Municipal Tourism Desk", 1),
  ])

# ======================================================== BUTUAN CITY ========

D("balangay-shrine-butuan", "Balangay Shrine Museum",
  muncity=butuan, province="butuan-city", region=R,
  tier="Famous Icon", category="Heritage & History",
  lat=8.9775, lon=125.5083,
  summary="The excavated hull of a plank-built boat from around 320 AD, left in the ground where it was found, and the hardest evidence of a pre-colonial trading polity on the Agusan river.",
  fee_label="Free (donation)", fee_min=0,
  signal_label="4G/5G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="2 - 3 hours", gradient="from-amber-900 to-stone-800",
  traffic=320, ret=35, peak="1,2,3,4,5,6,7,8,9,10,11,12",
  story=(
      "In 1976 a fisherman digging for sand in Barangay Libertad uncovered wooden planks; what followed was the excavation of nine large boats, edge-pegged and lashed without a single nail, the oldest radiocarbon-dated to roughly 320 AD. Balangay 1 is still in its pit under a shelter, which is why the shrine matters more than a reconstruction would.",
      "The boats, together with the gold, Chinese ceramics and Indian glass beads recovered nearby, place Butuan as a trading port in a maritime network spanning Southeast Asia centuries before Spanish contact. The word barangay, the Philippine unit of local government, comes from the boat.",
      "Any weekday morning. Pair it with the National Museum Butuan branch in the same city."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU), 20 minutes to the shrine",
      "Free admission with a donation box; guided interpretation on request at the desk at no fixed charge.",
      "Card, GCash and ATMs are widely available in Butuan City."
  ),
  legs=[
      ("Tricycle or multicab, Butuan City proper to Brgy. Libertad", "15 - 20 mins", "PHP 60 - 120", 60, 120),
  ],
  rules=pack("museum", extra=[
      "The hull is waterlogged archaeological timber. Do not lean on the rail or reach into the pit.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("National Museum Butuan Branch", "Curatorial interpretation of the balangay excavations", "National Museum Butuan, Brgy. Doongan", 1),
      ("Butuan City Tourism Operations Office", "City heritage circuit and guide referrals", "Butuan City Hall", 1),
  ])

D("banza-church-ruins", "Banza Church Ruins",
  muncity=butuan, province="butuan-city", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=8.9603, lon=125.5389,
  summary="A coral-stone bell tower and wall fragment on the Agusan riverbank, all that is left of what may be the oldest church site in Mindanao.",
  fee_label="Free", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-stone-800 to-emerald-900",
  traffic=80, ret=30, peak=DRY,
  story=(
      "Banza was Butuan's original Spanish settlement on the Agusan river, and the church there is held by local tradition to be among the earliest in Mindanao, built in the late sixteenth or early seventeenth century. Moro raids and the river's shifting course emptied the site; the bell tower and a stretch of coral-stone wall are what remain.",
      "The ruin sits in a quiet riverside barangay that is still called Banza, and it is maintained by the city with the barangay. It reads as a footnote to the Balangay Shrine but it is the same story a thousand years later: the river as the reason anyone was here.",
      "Late afternoon, when the light comes across the river onto the coral stone."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU), 25 minutes to Brgy. Banza",
      "No entrance fee. There is no interpretive signage on site -- arrange a guide through the city tourism office if you want the history.",
      "Card and GCash in the city; nothing to pay for at the ruin."
  ),
  legs=[
      ("Tricycle or multicab, Butuan City proper to Brgy. Banza", "20 - 25 mins", "PHP 80 - 150", 80, 150),
  ],
  rules=pack("church", "heritage-town", extra=[
      "Do not climb the tower or the wall. The coral stone is friable and unbraced.",
  ]),
  phrases=say("cebuano-pm"),
  guides=[
      ("Butuan City Tourism Operations Office", "Heritage circuit guiding including Banza", "Butuan City Hall", 1),
  ])

D("mount-mayapay", "Mount Mayapay",
  muncity=butuan, province="butuan-city", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=8.8831, lon=125.5500,
  summary="A flat-topped plateau mountain over Butuan, named in the Agusan epics, with a day hike to a rim view across the whole Agusan valley.",
  fee_label="PHP 50 Registration", fee_min=50,
  signal_label="Weak signal above the treeline", signal_good=False,
  difficulty="Strenuous", duration="Full day", gradient="from-green-950 to-stone-800",
  traffic=70, ret=40, peak=DRY,
  story=(
      "Mayapay is a mesa rather than a peak: a long flat summit plateau standing about 1,000 metres over the Agusan plain. The name appears in local epic tradition and has been linked by some writers to Majapahit, the Java-based empire that traded through these waters -- a connection that is suggestive rather than settled.",
      "The mountain overlooks the Balangay excavation sites and the river mouth, which makes the view a decent history lesson. Trails start from Butuan's upland barangays and are guided by the local mountaineering federation.",
      "Dry season, December to May. Start before 5:00 AM; the plateau clouds over by midday."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU); jump-off in Butuan's upland barangays",
      "PHP 50 registration at the barangay; PHP 800 - 1,200 guide per group; porters by arrangement.",
      "Cash only at the jump-off. Withdraw in Butuan City."
  ),
  legs=[
      ("Habal-habal, Butuan City to the upland jump-off barangay", "45 - 60 mins", "PHP 300 - 400", 300, 400),
      ("Trek to the plateau rim and back", "7 - 9 hrs roundtrip", "Guide fee PHP 800 - 1,200 per group", 800, 1200),
  ],
  rules=pack("mountain"),
  phrases=say("cebuano-trail"),
  guides=[
      ("Butuan Mountaineering Federation", "Accredited trail guides and trip registration", "Butuan City Tourism Operations Office", 1),
  ])

# =================================================== AGUSAN DEL NORTE ========

D("bood-promontory", "Bood Promontory Eco Park",
  muncity=magallanes, province="agusan-del-norte", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=9.0167, lon=125.5333,
  summary="A headland park over Butuan Bay marking the site traditionally held to be the first Easter Mass in Mindanao, with the best sunset view in Agusan del Norte.",
  fee_label="PHP 20 Entrance", fee_min=20,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-amber-800 to-emerald-900",
  traffic=100, ret=48, peak=DRY,
  story=(
      "Magallanes -- named for Magellan -- holds that the first Mass in Mindanao was celebrated on this promontory in 1521 when the expedition stopped at Masao. The claim is contested by other sites, and the marker treats it as tradition rather than settled fact, which is the honest position.",
      "What is not contested is the view: the park sits on a bluff over the Agusan river mouth and Butuan Bay, looking out at the water the Balangay boats worked. The town maintains the grounds and a small shrine.",
      "Late afternoon for the sunset over Butuan Bay; the Easter commemoration is the one busy day."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU), 40 minutes to Magallanes",
      "PHP 20 entrance; parking free; no guide fee.",
      "Cash only at the gate; GCash in Magallanes poblacion."
  ),
  legs=[
      ("Multicab or van, Butuan City to Magallanes", "35 - 45 mins", "PHP 60 - 100", 60, 100),
      ("Tricycle to the Bood Promontory gate", "10 mins", "PHP 40 - 60", 40, 60),
  ],
  rules=pack("heritage-town", extra=[
      "The shrine is in active devotional use. Keep clear of the altar area during services.",
      "Stay behind the bluff railing; the drop to the water is unfenced beyond it.",
  ]),
  phrases=say("cebuano-pm"),
  guides=[
      ("Magallanes Municipal Tourism Office", "Park information and the first-Mass tradition", "Magallanes Municipal Hall, Agusan del Norte", 1),
  ])

D("mount-hilong-hilong", "Mount Hilong-Hilong",
  muncity=cabadbaran, province="agusan-del-norte", region=R,
  tier="Hidden Gem", category="Adventure & Sport",
  lat=9.1667, lon=125.7167,
  summary="Caraga's highest mountain, a two-day mossy forest climb through the ancestral domain of the Manobo and Mamanwa, with Philippine Eagle habitat on the ridge.",
  fee_label="PHP 300 Permit + guide", fee_min=300,
  signal_label="No signal on the mountain", signal_good=False,
  difficulty="Expedition", duration="2 - 3 days", gradient="from-green-950 to-emerald-800",
  traffic=45, ret=28, peak="2,3,4,5",
  story=(
      "Hilong-Hilong rises to about 2,012 metres on the border of Agusan del Norte and Surigao del Sur, the highest point in Caraga. The upper forest is dwarfed and moss-hung, and the ridge is confirmed Philippine Eagle territory.",
      "The massif is ancestral domain of Manobo and Mamanwa communities, and the climb requires both DENR clearance and the agreement of the tribal council -- guides come from those communities and the fee structure is theirs. The mountain is also a watershed for four municipalities.",
      "February to May. Outside that window the ridge is in cloud and the river crossings on the approach come up fast."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU), then bus to Cabadbaran City",
      "PHP 300 DENR and LGU permit; PHP 1,500 - 2,500 guide for the traverse; porters PHP 800 per day; tribal council courtesy fee set by the council.",
      "Cash only. Withdraw in Butuan or Cabadbaran -- there is nothing past the jump-off."
  ),
  legs=[
      ("Bus or van, Butuan City to Cabadbaran City", "45 mins", "PHP 60 - 100", 60, 100),
      ("Habal-habal to the upland jump-off barangay", "1 - 1.5 hrs", "PHP 400 - 600", 400, 600),
      ("Guided trek to the summit and back", "2 - 3 days", "Guide PHP 1,500 - 2,500 per group", 1500, 2500),
  ],
  rules=pack("mountain", "ancestral", "sanctuary"),
  phrases=say("cebuano-trail"),
  guides=[
      ("Cabadbaran Mountaineers and Manobo Trail Guides", "Accredited summit guiding with tribal council clearance", "Cabadbaran City Tourism Office", 1),
      ("DENR CENRO Cabadbaran", "Climb permits and watershed briefing", "CENRO Cabadbaran, Agusan del Norte", 1),
  ])

D("vinapor-cove-carmen", "Vinapor Cove and the Carmen Coast",
  muncity=carmen_adn, province="agusan-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.0453, lon=125.4192,
  summary="A small grey-sand cove on Butuan Bay with a rock arch and almost no visitors, half an hour from Nasipit port.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="Weak signal at the cove", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-slate-800 to-cyan-800",
  traffic=55, ret=46, peak=DRY,
  story=(
      "Carmen's coast faces west into Butuan Bay, which means calm water and sunsets straight down the bay. Vinapor is the best of its small coves: a short grey beach backed by cliff with a natural rock arch at one end.",
      "The municipality developed it with barangay labour and keeps it deliberately simple -- cottages, a toilet block and nothing else. It is where Nasipit and Butuan families go when they do not want to drive to Camiguin.",
      "Late afternoon in the dry months for the bay sunset."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU) then Nasipit; or arrive by ferry at Nasipit Port",
      "PHP 30 entrance; PHP 200 - 400 cottage.",
      "Cash only at the cove; GCash in Carmen and Nasipit poblacion."
  ),
  legs=[
      ("Van or jeep, Butuan City to Carmen via Nasipit", "1 - 1.5 hrs", "PHP 90 - 150", 90, 150),
      ("Habal-habal to the Vinapor cove gate", "15 mins", "PHP 60 - 100", 60, 100),
  ],
  rules=pack("reef", extra=[
      "Do not climb on the rock arch; the overhang is undercut and loose.",
  ]),
  phrases=say("cebuano-pm"),
  guides=[
      ("Carmen Municipal Tourism Desk", "Cove information and cottage booking", "Carmen Municipal Hall, Agusan del Norte", 1),
  ])

D("kalinawan-cave-tubay", "Kalinawan Cave",
  muncity=tubay, province="agusan-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.1706, lon=125.5261,
  summary="A long river cave in Tubay with chest-deep wading, a stream running the length of it and an accredited guide requirement that keeps it intact.",
  fee_label="PHP 50 + guide PHP 300", fee_min=50,
  signal_label="No signal inside", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-stone-900 to-teal-900",
  traffic=65, ret=42, peak=DRY,
  story=(
      "Kalinawan means calm or peace in Cebuano. The cave is an active stream passage: you wade in through the entrance pool and follow the water back through chambers of flowstone and column formations.",
      "Tubay's tourism office and the barangay run it on a guide-only basis with helmets, lamps and a party limit, which is why the formations here are still clean. The cave sits in the limestone ridge between Lake Mainit and Butuan Bay.",
      "Dry season only, December to May. The passage floods and guiding is suspended after heavy rain."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU), then the Butuan - Surigao highway to Tubay",
      "PHP 50 entrance; PHP 300 mandatory guide per group of 5; helmet and lamp included.",
      "Cash only. GCash in Tubay poblacion."
  ),
  legs=[
      ("Bus or van, Butuan City to Tubay", "45 mins", "PHP 60 - 100", 60, 100),
      ("Habal-habal to the cave registration desk", "20 mins", "PHP 100 - 150", 100, 150),
  ],
  rules=pack("cave"),
  phrases=say("cebuano"),
  guides=[
      ("Tubay Cave Guides Association", "Mandatory accredited river-cave guiding", "Tubay Municipal Tourism Office, Agusan del Norte", 1),
  ])

D("lake-mainit-jabonga", "Lake Mainit Lakeside, Jabonga",
  muncity=jabonga, province="agusan-del-norte", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.3500, lon=125.5167,
  summary="The Agusan shore of Lake Mainit, with a lakeside park, hot springs at the water's edge and the Mamanwa community of Jabonga nearby.",
  fee_label="PHP 20 Entrance", fee_min=20,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-emerald-900 to-amber-900",
  traffic=70, ret=50, peak=DRY,
  story=(
      "Jabonga sits on the western shore of Lake Mainit, where warm springs seep into the lake and give it its Cebuano name. The town's lakeside park is the easiest access to the lake anywhere around it.",
      "Jabonga is also home to Mamanwa families, among the first peoples of north-eastern Mindanao, and the municipality works with them on a cultural programme at the lakeside. The lake fishery, built on the endemic pijanga, supports both sides of the shore.",
      "Dry season mornings. The Kaliguan festival in Jabonga centres on the lake."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU); Jabonga is on the Butuan - Surigao highway",
      "PHP 20 park entrance; PHP 400 - 700 boat for a lakeside circuit; cultural presentation by arrangement with the municipality.",
      "Cash only; GCash available in Jabonga poblacion."
  ),
  legs=[
      ("Bus or van, Butuan City to Jabonga", "1 - 1.5 hrs", "PHP 100 - 150", 100, 150),
      ("Tricycle to the lakeside park and landing", "10 mins", "PHP 40 - 60", 40, 60),
  ],
  rules=pack("lake", "ancestral"),
  phrases=say("cebuano"),
  guides=[
      ("Jabonga Municipal Tourism Office", "Lakeside park, boats and Mamanwa cultural programme", "Jabonga Municipal Hall, Agusan del Norte", 1),
      ("Lake Mainit Development Alliance", "Lake management and fishery interpretation", "Mainit, Surigao del Norte", 1),
  ])

D("masao-beach-butuan", "Masao Beach and the Magellan Landing Marker",
  muncity=butuan, province="butuan-city", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=9.0167, lon=125.4833,
  summary="The grey-sand shore at the mouth of the Agusan river where the Magellan expedition is recorded as having anchored, now a quiet local beach with a marker.",
  fee_label="Free", fee_min=0,
  signal_label="4G Smart and Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-stone-800 to-amber-900",
  traffic=50, ret=40, peak=DRY,
  story=(
      "Masao, at the mouth of the Agusan, is named in the Magellan expedition accounts as Mazaua, an anchorage where the fleet stopped in 1521. Which modern place Mazaua actually was has been argued for a century, and Butuan Bay is one of the serious candidates.",
      "Whatever the verdict, the river mouth is where the balangay boats were found and where Butuan's trade reached the sea. Today it is a working shoreline of fishing boats and a marker that locals treat as settled history.",
      "Late afternoon. Combine it with Bood Promontory a few kilometres along the same bay."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU), 40 minutes to the Agusan river mouth",
      "No entrance fee and no facilities beyond the roadside stalls.",
      "Cash for the stalls; GCash in Nasipit and Butuan."
  ),
  legs=[
      ("Multicab or van, Butuan City toward Nasipit and the river mouth", "40 mins", "PHP 70 - 120", 70, 120),
  ],
  rules=pack("heritage-town", extra=[
      "This is a working fishing beach. Keep clear of nets, lines and hauled boats.",
  ]),
  phrases=say("cebuano-pm"),
  guides=[
      ("Butuan City Tourism Operations Office", "River-mouth and Mazaua debate interpretation", "Butuan City Hall", 1),
  ])

# ==================================================== AGUSAN DEL SUR ========

D("agusan-marsh", "Agusan Marsh Wildlife Sanctuary",
  muncity=loreto_ads, province="agusan-del-sur", region=R,
  tier="Famous Icon", category="Nature & Eco",
  lat=8.2167, lon=125.9167,
  summary="A Ramsar wetland the size of a province, where Manobo families live in houses that float and rise with the flood, and tens of thousands of migratory birds winter.",
  fee_label="PHP 100 + boat", fee_min=100,
  signal_label="No signal in the marsh", signal_good=False,
  difficulty="Moderate", duration="2 days", gradient="from-emerald-950 to-amber-900",
  traffic=170, ret=38, peak="12,1,2,3,4",
  story=(
      "The marsh holds about 19,000 hectares of peat swamp forest, lakes and channels in the middle Agusan basin, and absorbs a flood volume that would otherwise hit Butuan. In the wet season the water rises several metres and the floating villages rise with it, tethered to trees.",
      "The Manobo communities of Loreto, Talacogon and Bunawan have lived on the water here for generations, on houses built on log rafts that are towed to new moorings as the flood moves. The sanctuary is also one of the most important wintering grounds for migratory waterbirds in the Philippines, with tens of thousands of birds counted in some years.",
      "December to March: the birds are in, the water is navigable, and the heat is bearable. Overnight in a floating homestay is the only way to see dawn on the marsh."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU), then bus to Talacogon or Loreto",
      "PHP 100 sanctuary fee; PHP 2,500 - 4,000 motorboat for a two-day circuit for up to 6; floating homestay PHP 500 - 800 per person including meals; community guide PHP 800 per day.",
      "Cash only, in small bills. The nearest ATM is in Bayugan or Butuan -- there is nothing inside the marsh."
  ),
  legs=[
      ("Bus or van, Butuan City to Talacogon or Loreto", "2.5 - 4 hrs", "PHP 180 - 300", 180, 300),
      ("Motorboat from the river landing into the marsh and the floating villages", "2 - 4 hrs each way", "PHP 2,500 - 4,000 (up to 6 pax)", 2500, 4000),
  ],
  rules=pack("marsh", "ancestral", "sanctuary", extra=[
      "Do not buy wildlife, orchids or hatchling crocodiles; the trade is illegal and the marsh is where it starts.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Agusan Marsh Manobo Boatmen and Homestay Network", "Floating village homestays and channel guiding", "Brgy. Panlabuhan, Loreto, Agusan del Sur", 1),
      ("DENR PAMB Agusan Marsh", "Sanctuary permits, bird counts and briefing", "PAMB Office, Prosperidad, Agusan del Sur", 1),
  ])

D("bega-falls", "Bega Falls",
  muncity=prosperidad, province="agusan-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.5906, lon=125.9153,
  summary="A seven-tier waterfall system in Prosperidad where the lower drop fills a wide emerald basin and the upper tiers need a guide and a rope.",
  fee_label="PHP 50 Entrance", fee_min=50,
  signal_label="Weak signal at the basin", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-950 to-teal-700",
  traffic=110, ret=50, peak="6,7,8,9,10,11,12",
  story=(
      "The Bega river steps down a forested ridge in seven distinct falls. The first is the one most people see -- a broad curtain into a deep green basin reached on a short walk from the road -- and the upper six are a guided scramble that takes most of a day.",
      "Prosperidad is the provincial capital of Agusan del Sur and the falls are its flagship site, developed with barangay labour and run with a guide roster. The watershed above is partly Manobo ancestral domain.",
      "July to December for full flow. In March and April the lower curtain thins out."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU), then bus to Prosperidad",
      "PHP 50 entrance; PHP 300 - 500 guide for the upper tiers; PHP 200 cottage.",
      "Cash only at the falls; ATMs and GCash in Prosperidad and Bayugan."
  ),
  legs=[
      ("Bus or van, Butuan City to Prosperidad", "2 - 2.5 hrs", "PHP 160 - 250", 160, 250),
      ("Habal-habal to the Bega Falls entrance", "30 mins", "PHP 200 - 300 roundtrip", 200, 300),
  ],
  rules=pack("waterfall", "ancestral", extra=[
      "The upper tiers are a guided climb only. People have been hurt going up alone.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Bega Falls Guides Association, Prosperidad", "Lower basin watch and upper tier guiding", "Prosperidad Municipal Tourism Office", 1),
  ])

D("mount-magdiwata", "Mount Magdiwata",
  muncity=san_fran_ads, province="agusan-del-sur", region=R,
  tier="Hidden Gem", category="Faith & Pilgrimage",
  lat=8.4833, lon=125.9667,
  summary="A forested hill above San Francisco with a spring-fed pool, a Lenten pilgrimage trail and a Manobo tradition that the mountain is the home of the diwata.",
  fee_label="PHP 30 Registration", fee_min=30,
  signal_label="Weak signal on the trail", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-green-950 to-emerald-800",
  traffic=85, ret=52, peak="2,3,4,5",
  story=(
      "Magdiwata takes its name from diwata, the spirit beings of Manobo and wider Philippine tradition, and the mountain has been treated as their dwelling long before it carried Stations of the Cross. Both uses continue: it is a Lenten pilgrimage route and a place where Manobo ritual still happens.",
      "The spring at the top feeds a cold pool that San Francisco's residents have swum in for generations, and the trail is maintained by the municipality with barangay volunteers. Holy Week brings thousands up it.",
      "February to May, outside Holy Week unless the pilgrimage is the reason you came. Start early for the cool."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU), then bus to San Francisco, Agusan del Sur",
      "PHP 30 registration at the trailhead; PHP 200 - 300 guide; no charge for the pool.",
      "Cash only at the trailhead; ATMs and GCash in San Francisco poblacion."
  ),
  legs=[
      ("Bus or van, Butuan City to San Francisco, Agusan del Sur", "2 - 2.5 hrs", "PHP 160 - 250", 160, 250),
      ("Habal-habal to the trailhead, then trek", "20 mins ride + 1.5 hrs trek", "PHP 150 - 250", 150, 250),
  ],
  rules=pack("mountain", "ancestral", extra=[
      "Both Catholic pilgrims and Manobo ritual parties use this trail. Give way and do not photograph a ritual without being asked in.",
  ]),
  phrases=say("cebuano-trail"),
  guides=[
      ("San Francisco Tourism and Trail Guides", "Trailhead registration and pilgrimage route guiding", "San Francisco Municipal Hall, Agusan del Sur", 1),
  ])

D("simulao-river-bunawan", "Simulao River and Spring",
  muncity=bunawan, province="agusan-del-sur", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=8.1697, lon=125.9908,
  summary="A cold, clear limestone-fed river in Bunawan with rope-strung bamboo rafts, popular with everyone in Agusan del Sur and almost unknown outside it.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="Weak signal", signal_good=False,
  difficulty="Easy", duration="Half day", gradient="from-cyan-900 to-emerald-800",
  traffic=90, ret=62, peak=DRY,
  story=(
      "The Simulao rises from limestone springs and runs cold and green over a pale bed, which is why it holds its clarity even in the wet season. Bamboo rafts are hauled upstream on ropes and drifted back down.",
      "Bunawan is best known for Lolong, the 6.17-metre saltwater crocodile caught in the nearby marsh creeks in 2011 and confirmed as the largest in captivity ever recorded; the town keeps his skeleton in an eco-park. The Simulao is what Bunawan's own families do on a Sunday.",
      "Dry season, any morning. Weekends are busy with local families, which is part of the appeal."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU), then bus to Bunawan",
      "PHP 30 entrance; PHP 150 - 250 bamboo raft; PHP 150 table or cottage.",
      "Cash only; GCash available in Bunawan poblacion."
  ),
  legs=[
      ("Bus or van, Butuan City to Bunawan", "3 - 3.5 hrs", "PHP 220 - 320", 220, 320),
      ("Habal-habal to the Simulao river access", "20 mins", "PHP 100 - 150", 100, 150),
  ],
  rules=pack("lake", "waterfall", extra=[
      "Rafts are hauled on ropes against the current; let the operator handle the lines.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Bunawan Municipal Tourism Office", "River access, rafts and the Lolong eco-park", "Bunawan Municipal Hall, Agusan del Sur", 1),
  ])

D("lolong-ecopark-bunawan", "Bunawan Eco-Park and the Lolong Skeleton",
  muncity=bunawan, province="agusan-del-sur", region=R,
  tier="Hidden Gem", category="Heritage & History",
  lat=8.1583, lon=125.9811,
  summary="The mounted skeleton of Lolong, the largest saltwater crocodile ever held in captivity, in the town whose creeks he was caught in.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="4G Smart; weak Globe", signal_good=True,
  difficulty="Easy", duration="1 - 2 hours", gradient="from-stone-800 to-emerald-900",
  traffic=80, ret=30, peak="1,2,3,4,5,6,7,8,9,10,11,12",
  story=(
      "Lolong was trapped in a creek off the Agusan marsh in September 2011 after a three-week hunt, and measured 6.17 metres -- confirmed by the Guinness authority as the largest saltwater crocodile ever held in captivity. He died in February 2013; his skeleton and a cast are kept in Bunawan's eco-park.",
      "The story is not simply a trophy: Lolong was caught after attacks in the marsh barangays, and the park's interpretation covers the real tension between the Manobo communities who live in crocodile habitat and a species that is legally protected.",
      "Any day. Pair it with the Simulao river in the same municipality or a marsh trip from Loreto."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU), then bus to Bunawan poblacion",
      "PHP 30 entrance; guided interpretation included at the desk when staff are available.",
      "Cash only; GCash in Bunawan poblacion."
  ),
  legs=[
      ("Bus or van, Butuan City to Bunawan", "3 - 3.5 hrs", "PHP 220 - 320", 220, 320),
      ("Tricycle to the Bunawan Eco-Park", "10 mins", "PHP 40 - 60", 40, 60),
  ],
  rules=pack("museum", extra=[
      "The skeleton is articulated with wire and is fragile. Do not lean on the case or the rail.",
  ]),
  phrases=say("cebuano"),
  guides=[
      ("Bunawan Eco-Park Staff", "Lolong interpretation and marsh crocodile briefing", "Bunawan Eco-Park, Agusan del Sur", 1),
  ])

D("talacogon-manobo-village", "Talacogon Manobo River Settlements",
  muncity=talacogon, province="agusan-del-sur", region=R,
  tier="Hidden Gem", category="Indigenous Culture",
  lat=8.4556, lon=125.7817,
  summary="The Agusan river gateway to the marsh, where Manobo communities run river homestays and the only honest way in is with them.",
  fee_label="PHP 100 Community Fee", fee_min=100,
  signal_label="Weak signal on the river", signal_good=False,
  difficulty="Moderate", duration="2 days", gradient="from-amber-900 to-emerald-950",
  traffic=50, ret=34, peak="12,1,2,3,4",
  story=(
      "Talacogon sits where the Agusan river meets the marsh's western channels, and it has been a Manobo river settlement far longer than it has been a municipality. The communities here hold ancestral domain over part of the wetland.",
      "What they offer is not a show: a boat, a night in a river house, the fishing and the plant knowledge that the marsh runs on, and a frank account of what the flood season does. Bookings go through the tribal council and the municipal tourism office together.",
      "December to April, in the drier window, when the river channels are navigable and the bird counts are highest."
  ),
  logistics=(
      "Bancasi Airport, Butuan (BXU), then bus to Talacogon",
      "PHP 100 community fee; homestay PHP 500 - 800 per person with meals; boat PHP 1,500 - 3,000 depending on the route; guide PHP 800 per day.",
      "Cash only, small bills. Nothing to withdraw past Talacogon poblacion."
  ),
  legs=[
      ("Bus or van, Butuan City to Talacogon", "2 - 2.5 hrs", "PHP 160 - 250", 160, 250),
      ("Community boat from the Talacogon river landing", "1 - 3 hrs", "PHP 1,500 - 3,000", 1500, 3000),
  ],
  rules=pack("ancestral", "marsh"),
  phrases=say("cebuano"),
  guides=[
      ("Talacogon Manobo Tribal Council Homestays", "Community-run river homestays and marsh guiding", "Talacogon Municipal Tourism Office, Agusan del Sur", 1),
  ])

# =================================================== DINAGAT ISLANDS ========

D("bababu-lake", "Bababu Lake",
  muncity=basilisa, province="dinagat-islands", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=10.0417, lon=125.6472,
  summary="A saltwater lake hidden behind a limestone wall on Dinagat, reached by boat then a short climb over the ridge, connected to the sea by an underwater tunnel.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="No signal at the lake", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-emerald-950 to-cyan-800",
  traffic=60, ret=44, peak=DRY,
  story=(
      "Bababu sits in a bowl of karst a few hundred metres inland, but its water is salt and its level moves with the tide -- it is joined to the sea by a submerged passage through the limestone. Divers have swum the tunnel; most visitors just climb the ridge and swim in the lake.",
      "Dinagat's islands are ultramafic, which is why the vegetation around the lake is stunted and strange, and why mining is the province's running controversy. The boat and guide service is run from Basilisa's coastal barangays.",
      "March to June, when the crossing from Dinagat's west coast is calm."
  ),
  logistics=(
      "Surigao City Airport (SUG), then a passenger boat to Dinagat",
      "PHP 50 environmental fee; PHP 1,500 - 2,500 boat from the Basilisa coast; PHP 300 guide.",
      "Cash only on Dinagat. Withdraw in Surigao City before crossing."
  ),
  legs=[
      ("Passenger boat, Surigao City to Dinagat (San Jose or Basilisa)", "1 - 1.5 hrs", "PHP 150 - 250", 150, 250),
      ("Chartered boat along the coast to the Bababu trailhead", "30 - 45 mins", "PHP 1,500 - 2,500", 1500, 2500),
      ("Climb over the limestone ridge to the lake", "15 mins", "Guide PHP 300", 300, 300),
  ],
  rules=pack("lake", "cave", extra=[
      "Do not attempt the underwater tunnel without cave-diving certification and a local dive operator. It has killed people.",
      "The ridge is sharp karst. Closed shoes, and take the guide's line.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Basilisa Boatmen and Trail Guides", "Coastal charters and ridge guiding to Bababu", "Basilisa Municipal Tourism Desk, Dinagat Islands", 1),
  ])

D("lalaking-bukid-dinagat", "Lalaking Bukid and the Kisses Hills",
  muncity=san_jose_di, province="dinagat-islands", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=10.0419, lon=125.5881,
  summary="A ridge of conical ultramafic hills over San Jose with a staircase to a cross and a view across the Surigao Strait to Leyte.",
  fee_label="PHP 30 Entrance", fee_min=30,
  signal_label="4G Smart on the ridge", signal_good=True,
  difficulty="Moderate", duration="Half day", gradient="from-emerald-900 to-amber-900",
  traffic=70, ret=42, peak=DRY,
  story=(
      "The hills behind San Jose rise as a row of near-perfect cones -- locals call them the Kisses after the chocolates, and the main one Lalaking Bukid, the man mountain, from its profile. The bare orange-green vegetation is ultramafic soil, the same geology that makes Dinagat a mining target.",
      "The staircase and cross at the top were built by the Philippine Benevolent Missionaries Association, whose presence shaped San Jose; the climb doubles as a devotional site and a viewpoint.",
      "Early morning, before the rock heats up. There is no shade on the stairs."
  ),
  logistics=(
      "Surigao City Airport (SUG), then boat to San Jose, Dinagat Islands",
      "PHP 30 entrance; PHP 200 guide optional; no facilities on the stairs.",
      "Cash only on Dinagat; GCash in San Jose poblacion."
  ),
  legs=[
      ("Passenger boat, Surigao City to San Jose, Dinagat", "1 - 1.5 hrs", "PHP 150 - 250", 150, 250),
      ("Habal-habal to the stair base, then climb", "15 mins ride + 40 mins climb", "PHP 100 - 150", 100, 150),
  ],
  rules=pack("mountain", extra=[
      "The cross and shrine are in devotional use. Keep the platform clear during services.",
      "No shade and no water on the stairs. Carry your own and climb early.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("San Jose Municipal Tourism Office", "Stair access, guides and island itineraries", "San Jose Municipal Hall, Dinagat Islands", 1),
  ])

D("pangabangan-island", "Pangabangan Island",
  muncity=cagdianao, province="dinagat-islands", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=9.9000, lon=125.6500,
  summary="A white-sand island off Cagdianao with a long sandbar, clear reef and no buildings, in the part of Dinagat nobody reaches.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="No signal on the island", signal_good=False,
  difficulty="Easy", duration="Full day", gradient="from-cyan-800 to-emerald-700",
  traffic=45, ret=48, peak=DRY,
  story=(
      "Pangabangan is a low coral island with a sandbar running off one end and a reef shelf you can snorkel from the beach. There is no resort, no power and no caretaker's hut.",
      "Cagdianao is a mining municipality, and the contrast between the nickel operations on the main island and the water around Pangabangan is the thing visitors notice. The boatmen are from the coastal barangays and the island is inside a municipal protected zone.",
      "March to June on a morning low tide for the sandbar."
  ),
  logistics=(
      "Surigao City Airport (SUG), then boat to Dinagat and overland to Cagdianao",
      "PHP 50 environmental fee; PHP 1,500 - 2,500 chartered boat for up to 8.",
      "Cash only. Carry water, food and shade -- there is nothing on the island."
  ),
  legs=[
      ("Passenger boat, Surigao City to Dinagat", "1 - 1.5 hrs", "PHP 150 - 250", 150, 250),
      ("Van or habal-habal to Cagdianao", "1 - 1.5 hrs", "PHP 150 - 300", 150, 300),
      ("Chartered boat to Pangabangan Island", "30 mins", "PHP 1,500 - 2,500 (up to 8 pax)", 1500, 2500),
  ],
  rules=pack("island", "reef"),
  phrases=say("surigaonon"),
  guides=[
      ("Cagdianao Boat Operators", "Island charters and reef guiding", "Cagdianao Municipal Tourism Desk, Dinagat Islands", 1),
  ])

D("sundayo-bonsai-forest", "Sundayo Bonsai Forest",
  muncity=loreto_di, province="dinagat-islands", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=10.3500, lon=125.5947,
  summary="A natural dwarf forest on bare ultramafic rock at the northern tip of Dinagat, where century-old trees stand knee-high.",
  fee_label="PHP 50 + guide", fee_min=50,
  signal_label="No signal on the ridge", signal_good=False,
  difficulty="Moderate", duration="Half day", gradient="from-green-950 to-stone-800",
  traffic=35, ret=30, peak=DRY,
  story=(
      "The ridge above Sundayo is ultramafic rock -- high in nickel, chromium and magnesium, low in everything a tree needs -- and the forest growing on it is naturally stunted, the same phenomenon that makes Mount Hamiguitan famous. Trees over a century old come up to your waist.",
      "Loreto is the far north of Dinagat and almost nobody goes. The forest is unfenced and vulnerable: it sits in the middle of a nickel province, and the local guides are the only thing standing between it and a collector with a trowel.",
      "Dry season. The ridge track is unusable after rain."
  ),
  logistics=(
      "Surigao City Airport (SUG), then boat to Dinagat and a long overland trip north",
      "PHP 50 environmental fee; PHP 400 - 600 mandatory local guide.",
      "Cash only. Nothing to buy north of Loreto poblacion."
  ),
  legs=[
      ("Passenger boat, Surigao City to Dinagat", "1 - 1.5 hrs", "PHP 150 - 250", 150, 250),
      ("Van or habal-habal to Loreto, Dinagat Islands", "2 - 3 hrs", "PHP 300 - 500", 300, 500),
      ("Habal-habal and walk to the Sundayo ridge", "45 mins", "PHP 300 guide", 300, 600),
  ],
  rules=pack("mountain", "sanctuary", extra=[
      "Do not dig, cut or collect anything. A dwarf tree taken from here cannot be replaced in a human lifetime.",
      "Stay on the guide's line; the soil crust between the trees takes decades to re-form.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Loreto Dinagat Local Guides", "Mandatory bonsai-forest guiding and ridge access", "Loreto Municipal Hall, Dinagat Islands", 1),
  ])

D("panamoan-cave-libjo", "Panamoan Cave and the Libjo Coast",
  muncity=libjo, province="dinagat-islands", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=10.2333, lon=125.6833,
  summary="A sea-level cave system on Dinagat's east coast with chambers opening to the water, visited by boat from Libjo.",
  fee_label="PHP 50 + boat", fee_min=50,
  signal_label="No signal", signal_good=False,
  difficulty="Moderate", duration="Full day", gradient="from-stone-900 to-cyan-900",
  traffic=30, ret=32, peak=DRY,
  story=(
      "The limestone along Libjo's coast is riddled with sea caves, and Panamoan is the one with chambers large enough to enter by boat and walk in. Freshwater seeps meet salt water in the inner pools.",
      "Libjo, formerly Albor, is on Dinagat's east side facing the Pacific approaches, and the caves are reached only by boat from the poblacion. Guiding is a barangay arrangement rather than an industry.",
      "Calm months only, March to June. The east coast is exposed and the caves are unreachable in a swell."
  ),
  logistics=(
      "Surigao City Airport (SUG), then boat to Dinagat and overland to Libjo",
      "PHP 50 environmental fee; PHP 1,800 - 2,800 boat; PHP 300 - 500 cave guide with lamps.",
      "Cash only. Withdraw in Surigao City."
  ),
  legs=[
      ("Passenger boat, Surigao City to Dinagat", "1 - 1.5 hrs", "PHP 150 - 250", 150, 250),
      ("Van or habal-habal to Libjo poblacion", "1.5 - 2 hrs", "PHP 250 - 400", 250, 400),
      ("Boat along the coast to the cave mouths", "40 mins", "PHP 1,800 - 2,800", 1800, 2800),
  ],
  rules=pack("cave", "island", extra=[
      "Do not enter a chamber the boatman has not cleared; the swell surges inside them.",
  ]),
  phrases=say("surigaonon"),
  guides=[
      ("Libjo Boatmen and Cave Guides", "Coastal charters and lamp-guided cave entry", "Libjo Municipal Tourism Desk, Dinagat Islands", 1),
  ])

D("duyos-bay-dinagat", "Duyos Bay and Isla Aga",
  muncity=san_jose_di, province="dinagat-islands", region=R,
  tier="Hidden Gem", category="Nature & Eco",
  lat=10.0222, lon=125.5500,
  summary="A sheltered bay on Dinagat's west coast with a small island, a shallow turquoise shelf and a fishing village that runs the boats.",
  fee_label="PHP 30 + boat", fee_min=30,
  signal_label="4G Smart in the bay", signal_good=True,
  difficulty="Easy", duration="Half day", gradient="from-cyan-900 to-teal-700",
  traffic=50, ret=50, peak=DRY,
  story=(
      "Duyos sits on the Surigao Strait side of Dinagat, out of the Pacific swell, which gives it flat water and a long shallow shelf. Isla Aga, just offshore, is a single wooded rock with sand on one side.",
      "The bay is San Jose's own swimming and boating water, and the operators are village families who also fish it. It is the easiest thing to do on Dinagat if you only have an afternoon off the Surigao boat.",
      "Any dry-season afternoon; the strait flattens out after midday."
  ),
  logistics=(
      "Surigao City Airport (SUG), then boat to San Jose, Dinagat Islands",
      "PHP 30 barangay fee; PHP 600 - 1,200 boat to Isla Aga and back; PHP 150 cottage.",
      "Cash only; GCash in San Jose poblacion."
  ),
  legs=[
      ("Passenger boat, Surigao City to San Jose, Dinagat", "1 - 1.5 hrs", "PHP 150 - 250", 150, 250),
      ("Tricycle to Duyos, then a village boat to Isla Aga", "15 mins + 15 mins", "PHP 600 - 1,200", 600, 1200),
  ],
  rules=pack("island", "reef"),
  phrases=say("surigaonon"),
  guides=[
      ("Duyos Fisherfolk Boat Group", "Bay and Isla Aga boat service", "Brgy. Duyos, San Jose, Dinagat Islands", 1),
  ])
