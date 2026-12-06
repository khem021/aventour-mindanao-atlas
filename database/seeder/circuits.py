"""Multi-day road and boat circuits, consumed by build_registry.py.

A circuit is a route somebody could actually drive, ride or sail in the days
given -- not a wishlist. Every stop with a destination slug must exist in the
registry; build_registry.py fails loudly if one does not. A stop with None as
its slug is a waypoint, a transfer or a night's stay that is not itself an
atlas entry.

The prototype's Caraga Pacific Coastal Route is circuit 1.
"""

CIRCUITS = [
    {
        "slug": "caraga-pacific-coastal",
        "name": "Caraga Pacific Coastal Route",
        "region": "caraga",
        "days": 5,
        "summary": "Surigao City down the Pacific coast to Hinatuan and Bislig, taking the surf towns, the enchanted river and Tinuy-an in one southward run.",
        "overview": (
            "The coast road from Surigao City south through Surigao del Sur is one of the great "
            "drives in the Philippines: the Pacific on your left the whole way, cold rivers "
            "crossing under the road, and a string of surf towns, lagoons and waterfalls strung "
            "along it. Do it southward, because that puts the sea on the driver's side and the "
            "big set pieces -- Enchanted River and Tinuy-an -- at the end. Five days is "
            "comfortable; four is rushed; three means skipping the surf."
        ),
        "stops": [
            ("mabua-pebble-beach",   "Day 1 - Surigao City", "Fly into Surigao, ride out to Mabua in the afternoon for the pebble shore and the sunset."),
            ("dayasan-floating-village", "Day 1 - Day-asan", "An hour on the water before dinner, if the light holds."),
            ("ayoke-cantilan",       "Day 2 - Cantilan", "Three hours south. Ayoke in the afternoon, overnight in Cantilan."),
            ("lanuza-surf",          "Day 3 - Lanuza", "Surf in the morning on the Pacific swell, then push on down the coast."),
            ("carac-an-falls",       "Day 3 - Carac-an", "A roadside stop on the way to Cagwait; twenty minutes well spent."),
            ("cagwait-white-beach",  "Day 3 - Cagwait", "White sand and a quiet night on the bay."),
            ("laswitan-lagoon",      "Day 4 - Laswitan", "Early, on a low tide, before the coast road fills."),
            ("enchanted-river-hinatuan", "Day 4 - Hinatuan", "Get there before 9 AM. The river is unrecognisable by noon."),
            (None,                   "Day 4 - Bislig", "Overnight in Bislig; it is the only real base for Tinuy-an."),
            ("tinuy-an-falls",       "Day 5 - Tinuy-an", "First light for the rainbow in the mist, then the long drive back north or on to Davao."),
        ],
    },
    {
        "slug": "siargao-dinagat-islands",
        "name": "Siargao and the Dinagat Islands",
        "region": "caraga",
        "days": 6,
        "summary": "Cloud 9 and the Siargao lagoons, then the boat across to Dinagat's bonsai forest, enchanted lake and empty bays.",
        "overview": (
            "Siargao needs three days minimum and Dinagat is the best reason to extend the trip "
            "rather than fly home. The two are linked by sea through Surigao City, which is also "
            "where the flights and the fast craft meet. Dinagat has almost no visitor "
            "infrastructure and that is the point: after Siargao's crowds it is startling."
        ),
        "stops": [
            ("cloud-nine-siargao",   "Day 1 - General Luna", "Fly to Sayak. Cloud 9 boardwalk in the afternoon, surf in the morning if you can."),
            ("guyam-daku-naked-islands", "Day 2 - Island hopping", "The standard three-island boat day. Go early; by eleven every boat is out."),
            ("sugba-lagoon",         "Day 3 - Del Carmen", "Permit in Del Carmen first, then the lagoon. Pair it with the mangroves."),
            ("del-carmen-mangroves", "Day 3 - Del Carmen", "The largest contiguous mangrove stand in Mindanao, on the way back from Sugba."),
            ("magpupungko-rock-pools", "Day 4 - Pilar", "Tide-dependent. Check the table the night before or the pools are under water."),
            (None,                   "Day 4 - Surigao City", "Afternoon fast craft from Dapa to Surigao, overnight in the city."),
            ("pangabangan-island",   "Day 5 - Dinagat", "Boat across to Dinagat. Pangabangan in the afternoon."),
            ("sundayo-bonsai-forest", "Day 5 - Loreto", "The dwarf forest on ultramafic rock; nothing else in the country looks like it."),
            ("bababu-lake",          "Day 6 - Basilisa", "The underground-connected lake, then back to Surigao for the flight."),
        ],
    },
    {
        "slug": "agusan-river-and-marsh",
        "name": "Agusan River and Marsh",
        "region": "caraga",
        "days": 4,
        "summary": "Butuan's balangay boats up the Agusan valley to the great marsh, the Manobo river communities and Mount Magdiwata.",
        "overview": (
            "This is the inland Caraga circuit, and it is about a river rather than a coast. "
            "Butuan is where the thousand-year-old balangay boats were dug out of the mud; the "
            "Agusan valley runs south from there to a 19,000-hectare marsh where families live on "
            "floating houses. It is the least-travelled circuit in the region and needs the most "
            "arranging -- the marsh in particular has to go through the DENR and the LGU."
        ),
        "stops": [
            ("balangay-shrine-butuan", "Day 1 - Butuan", "The balangay hulls first; everything else in the valley reads differently afterwards."),
            ("banza-church-ruins",   "Day 1 - Butuan", "The 1600s Spanish church ruin on the riverbank, half an hour out."),
            ("mount-mayapay",        "Day 2 - Butuan", "A half-day climb to the plateau above the delta, or skip it and go straight south."),
            ("mount-magdiwata",      "Day 2 - San Francisco", "Afternoon climb to the springs, overnight in San Francisco."),
            ("agusan-marsh",         "Day 3 - Loreto", "The full day. Permits arranged in advance, boatman from the barangay, out before dawn."),
            ("talacogon-manobo-village", "Day 4 - Talacogon", "Manobo river communities on the way back north, by arrangement."),
            ("bega-falls",           "Day 4 - Prosperidad", "The last stop before Butuan and the flight out."),
        ],
    },
    {
        "slug": "davao-apo-highlands",
        "name": "Davao and the Apo Highlands",
        "region": "davao-region",
        "days": 6,
        "summary": "Davao City's eagles, markets and durian, then up to Kapatagan, the Bagobo-Tagabawa slopes and Mount Apo itself.",
        "overview": (
            "Davao City is the easiest base in Mindanao and the highlands start forty minutes "
            "from the airport. The circuit runs from the city up the western slope to Kapatagan "
            "and Sibulan, which is both the Mount Apo trailhead and Bagobo-Tagabawa ancestral "
            "domain. Climbing Apo itself needs a permit, a guide and four days -- the circuit "
            "below gives you the mountain's flanks without the summit, and tells you where to "
            "start if you want it."
        ),
        "stops": [
            ("philippine-eagle-center", "Day 1 - Malagos", "Morning, when the eagles are active and the heat has not set in."),
            ("eden-nature-park",     "Day 1 - Toril", "Up the same road; cool enough by afternoon to be worth the detour."),
            ("bankerohan-durian-market", "Day 2 - Davao City", "Early. Ask what is in season rather than pointing at the biggest fruit."),
            ("museo-dabawenyo",      "Day 2 - Davao City", "Two hours, and the best orientation to the eleven tribes you will meet upcountry."),
            ("camp-sabros-kapatagan", "Day 3 - Kapatagan", "Up to 1,200 metres. Cold at night, which after Davao is the whole appeal."),
            ("sibulan-bagobo-tagabawa", "Day 4 - Sibulan", "By arrangement with the community. This is also where an Apo climb is registered."),
            ("tudaya-falls",         "Day 4 - Santa Cruz", "On the way back down, in the Apo protected area."),
            ("mount-apo-sibulan",    "Day 5 - Mount Apo", "If you are climbing: four days from here. If not, the Sibulan viewpoint is the substitute."),
            ("peoples-park-davao",   "Day 6 - Davao City", "The durian-domed park and the Kadayawan carvings before the flight."),
        ],
    },
    {
        "slug": "davao-oriental-pacific",
        "name": "Davao Oriental Pacific Edge",
        "region": "davao-region",
        "days": 5,
        "summary": "Mati's Dahican, the Aliwagwag cascade, Hamiguitan's century-old bonsai forest and the easternmost point of the Philippines.",
        "overview": (
            "Davao Oriental faces the Pacific with nothing between it and the open ocean, and it "
            "holds the only UNESCO natural World Heritage site in Mindanao. The road from Davao "
            "City to Mati is three hours of good highway; beyond Mati it gets slower and better. "
            "Hamiguitan's pygmy forest needs a permit arranged in advance and a 4 AM start."
        ),
        "stops": [
            ("dahican-beach-mati",   "Day 1 - Mati", "Three hours from Davao. Skimboards in the afternoon, turtles nesting if the season is right."),
            ("sleeping-dinosaur-mati", "Day 1 - Mati", "The Subangan museum and the ridge view; a sprawling afternoon."),
            ("mount-hamiguitan",     "Day 2 - San Isidro", "Permit, guide, 4 AM start for the bonsai plateau. The whole day."),
            ("aliwagwag-falls",      "Day 3 - Cateel", "Eighty-four tiers up the Cateel river. Two hours north of Mati."),
            ("dapnan-beach-baganga", "Day 3 - Baganga", "Quiet grey sand on the way back, or overnight in Cateel instead."),
            ("cape-san-agustin",     "Day 4 - Governor Generoso", "The southern cape, the lighthouse and the Pacific-Celebes meeting."),
            ("pusan-point",          "Day 5 - Caraga", "The easternmost point in the country -- first Philippine sunrise. Then back to Davao."),
        ],
    },
    {
        "slug": "camiguin-loop",
        "name": "Camiguin Island Loop",
        "region": "northern-mindanao",
        "days": 4,
        "summary": "The 64-kilometre ring road around an island with seven volcanoes, a sunken cemetery, cold springs, hot springs and a lanzones harvest.",
        "overview": (
            "Camiguin is small enough to circle in a day and good enough to spend four on. One "
            "road runs all the way round and everything is on it. The island has seven volcanoes "
            "on 238 square kilometres, which is why it has hot springs, cold springs and a town "
            "sunk under the sea within a few kilometres of each other. Ferry from Balingoan in "
            "Misamis Oriental, or fly into Mambajao."
        ),
        "stops": [
            ("white-island-camiguin", "Day 1 - Mambajao", "Sunrise boat to the sandbar, before the heat and the crowd."),
            ("camiguin-sunken-cemetery", "Day 1 - Catarman", "Late afternoon, when the cross throws a shadow on the water."),
            ("katibawasan-falls",    "Day 2 - Mambajao", "Seventy-six metres into a very cold pool. Morning."),
            ("sto-nino-cold-spring", "Day 2 - Catarman", "Cold spring at midday, which is exactly when you want it."),
            ("ardent-hot-spring",    "Day 2 - Mambajao", "Hot spring at night, which is exactly when you want that."),
            ("mount-hibok-hibok",    "Day 3 - Mambajao", "Permit from PHIVOLCS and a guide. Six hours up and down an active volcano."),
            ("mantigue-island",      "Day 4 - Mahinog", "Marine sanctuary snorkelling on the last morning."),
            ("walkway-old-volcano",  "Day 4 - Bonbon", "The Stations of the Cross up the old volcano, then the ferry out."),
        ],
    },
    {
        "slug": "bukidnon-highlands",
        "name": "Bukidnon Highlands",
        "region": "northern-mindanao",
        "days": 5,
        "summary": "Cagayan de Oro up to the Bukidnon plateau: the Kitanglad range, Lake Apo, a Trappist monastery and the Kaamulan tribal gathering.",
        "overview": (
            "Bukidnon is the high interior -- pineapple and cattle country at 300 to 1,200 metres, "
            "with the Kitanglad range above it holding two of the three highest mountains in the "
            "Philippines. The circuit starts with Cagayan de Oro's rafting, climbs to Malaybalay "
            "and Valencia, and if the dates line up includes Kaamulan in February and March, which "
            "is the only authentic ethnic festival in the country rather than a street-dance "
            "competition."
        ),
        "stops": [
            ("cdo-white-water-rafting", "Day 1 - Cagayan de Oro", "The Cagayan river in the morning; the beginner run is still a real river."),
            ("divisoria-night-market-cdo", "Day 1 - Cagayan de Oro", "Dinner on the street before the drive up."),
            ("dahilayan-adventure-park", "Day 2 - Manolo Fortich", "Cool at 1,400 metres. The long zipline is the headline; the pine air is the reason."),
            ("mount-kitanglad",      "Day 3 - Lantapan", "Permit and a Talaandig guide. The whole day, or two if you want Dulang-Dulang."),
            ("kaamulan-festival",    "Day 3 - Malaybalay", "February to March only. If your dates hit it, restructure the trip around it."),
            ("monastery-transfiguration", "Day 4 - Malaybalay", "The Trappist monastery, the Locsin church and the monks' coffee."),
            ("lake-apo-valencia",    "Day 4 - Valencia", "A crater lake with no motors on it. Afternoon."),
            ("nasuli-spring",        "Day 5 - Malaybalay", "Cold blue spring water before the drive back down to the coast."),
        ],
    },
    {
        "slug": "iligan-lanao-falls",
        "name": "Iligan Falls and the Lanao Lakes",
        "region": "northern-mindanao",
        "days": 4,
        "summary": "The City of Majestic Waterfalls, then up to Lake Lanao, Marawi and the Maranao craft towns of Tugaya and Balindong.",
        "overview": (
            "Iligan has more accessible waterfalls than any city in the Philippines because the "
            "Agus river drops 700 metres from Lake Lanao to the sea in thirty-odd kilometres. "
            "Follow the water upstream and you arrive at the lake, Marawi, and the Maranao brass "
            "and weaving towns. The Lanao del Sur leg needs a local host and current advice from "
            "the provincial government -- arrange it before you fly, not on arrival."
        ),
        "stops": [
            ("maria-cristina-falls", "Day 1 - Iligan", "The twin falls on the Agus, inside the NPC compound. Scheduled water release -- check the time."),
            ("tinago-falls-iligan",  "Day 1 - Iligan", "Five hundred steps down to the blue basin. Worth every one of them."),
            ("timoga-cold-springs",  "Day 2 - Iligan", "Spring-fed pools at the foot of the hill; an easy morning."),
            ("mimbalut-falls",       "Day 2 - Iligan", "Twenty minutes out of the city, then prepare for Marawi."),
            ("lake-lanao",           "Day 3 - Marawi", "With a host, arranged in advance. The lakeshore and the city."),
            ("marawi-city",          "Day 3 - Marawi", "Ground Zero and the rebuild, with an escort, and with care."),
            ("tugaya-brassware",     "Day 4 - Tugaya", "Brass casting, okir carving and the gong foundries around the lake."),
            ("balindong-malong-weaving", "Day 4 - Balindong", "Malong landap and langkit on the loom, then back to Iligan."),
        ],
    },
    {
        "slug": "lake-sebu-allah-valley",
        "name": "Lake Sebu and the Allah Valley",
        "region": "soccsksargen",
        "days": 5,
        "summary": "T'boli country around Lake Sebu, the seven falls, the t'nalak weavers, and down the Allah Valley to Lake Holon's crater.",
        "overview": (
            "South Cotabato's uplands are the cultural heart of SOCCSKSARGEN: Lake Sebu at 1,000 "
            "metres is T'boli ancestral domain, where t'nalak abaca cloth is woven from patterns "
            "received in dreams. The circuit works south from General Santos or Koronadal, takes "
            "the lake and the falls, and finishes with Lake Holon -- a crater lake inside Mount "
            "Parker that is a serious two-day climb and the finest thing in the region."
        ),
        "stops": [
            ("marbel-public-market", "Day 1 - Koronadal", "Fly to General Santos, drive up to Koronadal, eat at the market."),
            ("lake-sebu-tnalak",     "Day 2 - Lake Sebu", "The lake, the t'nalak weavers and the dream patterns. A full unhurried day."),
            ("seven-falls-lake-sebu", "Day 3 - Lake Sebu", "The zipline over the falls in the morning, the lower falls on foot after."),
            ("tboli-living-traditions", "Day 3 - Lake Sebu", "The school of living traditions, by arrangement -- brass, hegalong, dance."),
            ("allah-valley-surallah", "Day 4 - Surallah", "Down the valley; the rice plain and the Allah river crossing."),
            ("lake-holon",           "Day 4 - T'boli", "Register in T'boli, overnight at the jump-off, climb before dawn."),
            ("mount-matutum",        "Day 5 - Tupi", "On the way back to the airport, or climb it if you still have legs."),
            ("tupi-flower-farms",    "Day 5 - Tupi", "Cut flowers and strawberries at 800 metres before the flight out of GenSan."),
        ],
    },
    {
        "slug": "sarangani-bay-coast",
        "name": "Sarangani Bay Coast",
        "region": "soccsksargen",
        "days": 4,
        "summary": "General Santos' tuna port, Gumasa's white sand, the Maitum jar caves and the reefs of Kiamba and Maasim.",
        "overview": (
            "Sarangani wraps around the bay south of General Santos and has the best beach coast "
            "in the region plus a genuinely important archaeological site -- the Ayub Cave "
            "anthropomorphic burial jars, which are two thousand years old and unique in "
            "Southeast Asia. Start at the GenSan fish port at 5 AM, because the tuna auction is "
            "the single most interesting hour in the province."
        ),
        "stops": [
            ("gensan-fish-port",     "Day 1 - General Santos", "5 AM. The yellowfin auction; the reason this city exists."),
            ("queen-tuna-park",      "Day 1 - General Santos", "The baywalk and grilled tuna belly in the evening."),
            ("gumasa-beach-glan",    "Day 2 - Glan", "An hour and a half round the bay. White sand, and Sarbay Fest in May."),
            ("sarangani-bay-seascape", "Day 2 - Glan", "The protected seascape; dolphins in the bay on a calm morning."),
            ("lemlunay-reef-maasim", "Day 3 - Maasim", "The best diving in SOCCSKSARGEN, on a wall off Tampuan."),
            ("tuka-marine-park-kiamba", "Day 3 - Kiamba", "A sanctuary cove reached by boat; snorkel it in the afternoon."),
            ("ayub-cave-maitum",     "Day 4 - Maitum", "The jar cave and the National Museum replicas. Two hours west, then back to GenSan."),
        ],
    },
    {
        "slug": "zamboanga-peninsula-coast",
        "name": "Zamboanga Peninsula Coast",
        "region": "zamboanga-peninsula",
        "days": 6,
        "summary": "Zamboanga City's pink beach and Chavacano seafront, up the peninsula to Pagadian's tilted tricycles and Dapitan's Rizal estate.",
        "overview": (
            "The peninsula is a long thin arm with a city at each end and almost nothing "
            "in between on the visitor map, which is the opportunity. Zamboanga City at the "
            "south tip has the pink sand island, the fort and the Chavacano food; Dipolog and "
            "Dapitan at the north have Rizal's exile estate. Pagadian in the middle has the "
            "steepest streets in the country. It is a long drive -- two days of it -- so take "
            "the bus and enjoy the coast."
        ),
        "stops": [
            ("santa-cruz-pink-beach", "Day 1 - Zamboanga City", "Book the island slot through the city tourism office before you arrive."),
            ("fort-pilar-shrine",    "Day 1 - Zamboanga City", "Late afternoon on the east wall, when the shrine fills."),
            ("paseo-del-mar-zamboanga", "Day 1 - Zamboanga City", "Satti at breakfast, curacha at night. Both are the city."),
            ("yakan-weaving-village", "Day 2 - Zamboanga City", "Upper Calarian on a weekday morning, while the looms are running."),
            ("merloquet-falls",      "Day 2 - Zamboanga City", "Two hours north-east on a rough road. Still Zamboanga City."),
            ("pagadian-rotonda",     "Day 3 - Pagadian", "Six hours up the coast. Take a tilted tricycle up a steep street; that is the point."),
            ("punta-flecha-dumalinao", "Day 4 - Dumalinao", "Dawn on Illana Bay for the spinner dolphins, with the barangay boats."),
            ("rizal-shrine-dapitan", "Day 5 - Dapitan", "The long drive north pays off here. Half a day on the Talisay estate."),
            ("dapitan-plaza-relief-map", "Day 5 - Dapitan", "The 1892 earthwork map of Mindanao in front of the church."),
            ("aliguay-island",       "Day 6 - Dapitan", "Boat out from Pulauan port, then fly home from Dipolog."),
        ],
    },
    {
        "slug": "tawi-tawi-archipelago",
        "name": "Tawi-Tawi Archipelago",
        "region": "barmm",
        "days": 6,
        "summary": "Bud Bongao's pilgrimage summit, the 1380 mosque on Simunul, the longest sandbar in the Philippines and the stilt town of Sitangkai.",
        "overview": (
            "Tawi-Tawi is the southernmost province in the country and the most rewarding hard "
            "trip in Mindanao. Everything moves by boat from Bongao and everything depends on the "
            "weather, so build slack into the itinerary -- a cancelled crossing costs you a day. "
            "Go in the March-to-June calm. Simunul holds the first mosque built in the "
            "Philippines, in 1380; Sitangkai is a whole town on stilts over a reef. Clear the "
            "trip with the provincial government and travel with a local host."
        ),
        "stops": [
            ("bud-bongao",           "Day 1 - Bongao", "Climb at first light. Buy bananas at the trailhead for the macaques."),
            ("boloboc-cave-bongao",  "Day 1 - Bongao", "The cave pool in the afternoon, on the same hill mass."),
            ("sama-dilaut-tawi-tawi", "Day 2 - Bongao", "The stilt villages and the tepo mat weavers, through the municipal tourism office."),
            ("panampangan-sandbar",  "Day 3 - Panglima Sugala", "Charter from Bongao on a morning low tide. Check the tide table first."),
            ("sheik-karimul-makhdum-mosque", "Day 4 - Simunul", "The four surviving 1380 pillars. Confirm your return boat before you leave."),
            (None,                   "Day 5 - Sibutu", "The long boat south. Overnight on Sibutu or push straight to Sitangkai."),
            ("sibutu-seaweed-farms", "Day 5 - Sibutu", "The seaweed lines at work -- the economy of the far south."),
            ("sitangkai-stilt-town", "Day 6 - Sitangkai", "A town with channels for streets, then the long haul back to Bongao."),
        ],
    },
    {
        "slug": "cotabato-bangsamoro-heartland",
        "name": "Cotabato and the Bangsamoro Heartland",
        "region": "barmm",
        "days": 4,
        "summary": "The largest mosque in the Philippines, the 1872 Tamontaka church, the pink mosque, the inaul looms and the great Liguasan marsh.",
        "overview": (
            "This is the Pulangi basin, where Islam reached mainland Mindanao around 1515 and "
            "where the Maguindanao sultanate held off Spain for a century. Cotabato City is the "
            "base: the seat of the Bangsamoro government, an independent city belonging to no "
            "province, and the best food in the region. The interior legs -- the pink mosque, "
            "Liguasan, the inaul towns -- need the provincial governments and current advice. "
            "Arrange them before you fly."
        ),
        "stops": [
            ("grand-mosque-tamontaka", "Day 1 - Cotabato City", "Mid-morning, outside prayers. Bring an ID. Tamontaka church after."),
            ("cotabato-city-market", "Day 1 - Cotabato City", "Pastil for breakfast, tiyula itum for lunch, inaul on the dry goods side."),
            ("pedro-colina-hill",    "Day 2 - Cotabato City", "Late afternoon over the delta; four centuries of whoever held the river mouth."),
            ("bangsamoro-government-center", "Day 2 - Cotabato City", "The region's own account of its history, in its own words."),
            ("pink-mosque-datu-saudi", "Day 3 - Datu Odin Sinsuat", "With an escort, route confirmed on the day."),
            ("liguasan-marsh",       "Day 3 - Datu Piang", "Dawn on the marsh with a barangay boatman. Permits and clearance in advance."),
            ("inaul-weaving-buluan", "Day 4 - Buluan", "The pedal looms and the red-and-gold malong. February for the Inaul Festival."),
            ("lake-buluan-maguindanao", "Day 4 - Buluan", "The fish landing at 5:30 AM, then out through Tacurong or back to Cotabato."),
        ],
    },
]
