"""Shared phrase sets and etiquette packs.

Why packs and not per-destination text: the language spoken at the gate of a
waterfall in Bislig is the same language spoken at the gate of the next
waterfall in Bislig, and the rules for standing inside a mosque do not change
between mosques. Repeating them per destination would be invented variation.
Each destination picks its packs and may add its own site-specific lines.

A NOTE ON THE PHRASES, because this is the part that is easy to get wrong.
Every line below is a phrase the author is confident of, attributed to the
language it actually belongs to. Where a language's everyday greetings could
not be verified, the pack gives what is genuinely used at the gate instead --
the Islamic greeting across Muslim Mindanao, and Cebuano, which is the trade
language in most of the island -- rather than a guessed translation. The
`language` field on every row says which language that row is.
"""

# ------------------------------------------------------------- phrase packs --
# key -> [(language, phrase, meaning, phonetic), ...]

PHRASES = {
    "cebuano": [
        ("Cebuano / Bisaya", "Maayong buntag!", "Good morning!", "Ma-a-yong boon-tag"),
        ("Cebuano / Bisaya", "Daghang salamat", "Thank you very much", "Dag-hang sa-la-mat"),
        ("Cebuano / Bisaya", "Tagpila ni?", "How much is this?", "Tag-pi-la ni"),
    ],
    "cebuano-pm": [
        ("Cebuano / Bisaya", "Maayong hapon!", "Good afternoon!", "Ma-a-yong ha-pon"),
        ("Cebuano / Bisaya", "Daghang salamat", "Thank you very much", "Dag-hang sa-la-mat"),
        ("Cebuano / Bisaya", "Asa ang dalan?", "Where is the way?", "A-sa ang da-lan"),
    ],
    "cebuano-trail": [
        ("Cebuano / Bisaya", "Maayong adlaw!", "Good day!", "Ma-a-yong ad-law"),
        ("Cebuano / Bisaya", "Amping sa byahe", "Take care on your journey", "Am-ping sa bya-he"),
        ("Cebuano / Bisaya", "Palihog", "Please / kindly", "Pa-li-hog"),
    ],
    "surigaonon": [
        ("Surigaonon", "Marajaw na adlaw!", "Good day!", "Ma-ra-jaw na ad-law"),
        ("Surigaonon", "Salamat karajaw", "Thank you very much", "Sa-la-mat ka-ra-jaw"),
        ("Surigaonon", "Kumusta kaw?", "How are you?", "Koo-moos-ta kaw"),
    ],
    "surigaonon-am": [
        ("Surigaonon", "Marajaw na buntag!", "Good morning!", "Ma-ra-jaw na boon-tag"),
        ("Surigaonon", "Salamat karajaw", "Thank you very much", "Sa-la-mat ka-ra-jaw"),
        ("Cebuano / Bisaya", "Palihog", "Please / kindly", "Pa-li-hog"),
    ],
    "kamayo": [
        ("Kamayo", "Marajaw na buntag!", "Good morning!", "Ma-ra-jaw na boon-tag"),
        ("Kamayo", "Salamat karajaw", "Thank you very much", "Sa-la-mat ka-ra-jaw"),
        ("Cebuano / Bisaya", "Tagpila ni?", "How much is this?", "Tag-pi-la ni"),
    ],
    "kinamiging": [
        ("Kinamiging / Cebuano", "Maayong hapon!", "Good afternoon!", "Ma-a-yong ha-pon"),
        ("Cebuano / Bisaya", "Daghang salamat", "Thank you very much", "Dag-hang sa-la-mat"),
        ("Cebuano / Bisaya", "Tagpila ang lanzones?", "How much are the lanzones?", "Tag-pi-la ang lan-zo-nes"),
    ],
    "chavacano": [
        ("Chavacano", "Buenas dias!", "Good morning!", "Bwe-nas dee-as"),
        ("Chavacano", "Muchas gracias", "Thank you very much", "Moo-chas gra-syas"),
        ("Chavacano", "Cuanto este?", "How much is this?", "Kwan-to es-te"),
    ],
    "chavacano-pm": [
        ("Chavacano", "Buenas tardes!", "Good afternoon!", "Bwe-nas tar-des"),
        ("Chavacano", "Muchas gracias", "Thank you very much", "Moo-chas gra-syas"),
        ("Chavacano", "Donde el camino?", "Where is the road?", "Don-de el ka-mi-no"),
    ],
    "tausug": [
        ("Arabic / Islamic greeting", "Assalamu alaikum", "Peace be upon you", "As-sa-la-mu a-lay-kum"),
        ("Tausug", "Magsukul", "Thank you", "Mag-soo-kool"),
        ("Tausug", "Maunu-unu na kaw?", "How are you?", "Ma-oo-noo oo-noo na kaw"),
    ],
    "sinama": [
        ("Arabic / Islamic greeting", "Assalamu alaikum", "Peace be upon you", "As-sa-la-mu a-lay-kum"),
        ("Sinama (Sama / Bajau)", "Magsukul", "Thank you", "Mag-soo-kool"),
        ("Chavacano", "Buenas dias!", "Good morning!", "Bwe-nas dee-as"),
    ],
    "maguindanaon": [
        ("Arabic / Islamic greeting", "Assalamu alaikum", "Peace be upon you", "As-sa-la-mu a-lay-kum"),
        ("Maguindanaon", "Sukran", "Thank you", "Shook-ran"),
        ("Cebuano / Bisaya", "Palihog", "Please / kindly", "Pa-li-hog"),
    ],
    "maranao": [
        ("Arabic / Islamic greeting", "Assalamu alaikum", "Peace be upon you", "As-sa-la-mu a-lay-kum"),
        ("Maranao", "Sukran", "Thank you", "Shook-ran"),
        ("Cebuano / Bisaya", "Maayong adlaw!", "Good day!", "Ma-a-yong ad-law"),
    ],
    "yakan": [
        ("Arabic / Islamic greeting", "Assalamu alaikum", "Peace be upon you", "As-sa-la-mu a-lay-kum"),
        ("Yakan", "Magsukul", "Thank you", "Mag-soo-kool"),
        ("Chavacano", "Cuanto este?", "How much is this?", "Kwan-to es-te"),
    ],
    "tboli": [
        ("T'boli", "Hyu h'lafus!", "Good morning!", "Hyoo h-la-foos"),
        ("T'boli", "Bong salamat", "Thank you very much", "Bong sa-la-mat"),
        ("Cebuano / Bisaya", "Tagpila ni?", "How much is this?", "Tag-pi-la ni"),
    ],
    "hiligaynon": [
        ("Hiligaynon / Ilonggo", "Maayong aga!", "Good morning!", "Ma-a-yong a-ga"),
        ("Hiligaynon / Ilonggo", "Salamat gid", "Thank you very much", "Sa-la-mat gid"),
        ("Cebuano / Bisaya", "Palihog", "Please / kindly", "Pa-li-hog"),
    ],
}

# Which pack a province defaults to when a destination does not name one.
PROVINCE_LANGUAGE = {
    "surigao-del-norte": "surigaonon",
    "surigao-del-sur": "kamayo",
    "dinagat-islands": "surigaonon",
    "agusan-del-norte": "cebuano",
    "agusan-del-sur": "cebuano",
    "butuan-city": "cebuano",
    "camiguin": "kinamiging",
    "bukidnon": "cebuano-trail",
    "misamis-oriental": "cebuano",
    "misamis-occidental": "cebuano",
    "cagayan-de-oro": "cebuano",
    "iligan-city": "cebuano",
    "lanao-del-norte": "cebuano",
    "davao-city": "cebuano",
    "davao-del-norte": "cebuano",
    "davao-del-sur": "cebuano",
    "davao-de-oro": "cebuano",
    "davao-oriental": "cebuano-trail",
    "davao-occidental": "cebuano",
    "south-cotabato": "hiligaynon",
    "cotabato": "hiligaynon",
    "sultan-kudarat": "hiligaynon",
    "sarangani": "cebuano",
    "general-santos": "hiligaynon",
    "zamboanga-city": "chavacano",
    "zamboanga-del-norte": "cebuano",
    "zamboanga-del-sur": "cebuano",
    "zamboanga-sibugay": "cebuano",
    "sulu": "tausug",
    "isabela-city": "yakan",
    "basilan": "yakan",
    "tawi-tawi": "sinama",
    "lanao-del-sur": "maranao",
    "maguindanao-del-norte": "maguindanaon",
    "maguindanao-del-sur": "maguindanaon",
    "cotabato-city": "maguindanaon",
}

# ----------------------------------------------------------- etiquette packs --

RULES = {
    "waterfall": [
        "Wear the life vest the barangay hands you, even if you swim well -- the plunge pool has undertow the surface does not show.",
        "No single-use plastics and no portable speakers inside the basin; the eco-wardens will ask you to carry them back out.",
        "Do not soap, shampoo or wash anything in the stream -- downstream barangays draw drinking water from it.",
    ],
    "cave": [
        "Stay on the guided line: a footprint on a wet flowstone formation is permanent.",
        "Never touch or break off stalactites, and keep hands off cave walls where bats are roosting.",
        "Caving here needs an accredited guide. Going in alone is prohibited and the passages flood without warning.",
    ],
    "island": [
        "Carry every piece of non-biodegradable rubbish back to the mainland port; there is no collection on the island.",
        "Do not stand on, kick or collect live coral -- the reef here is what the beach is made of.",
        "Register with the municipal tourism desk before chartering a boat, and check that your boat has vests for everyone aboard.",
    ],
    "reef": [
        "Reef-safe sunscreen only, or cover up with a rash guard instead.",
        "Do not touch, chase, feed or ride marine life. Keep fins clear of the coral.",
        "Taking shells, coral or sand is prohibited and bags are checked on the return trip.",
    ],
    "mountain": [
        "Strict Leave No Trace: everything carried up comes back down, including fruit peels and cigarette butts.",
        "Register at the jump-off and climb with an accredited guide -- the trail register is also the search-and-rescue list.",
        "Stay on the marked trail. Cutting switchbacks starts the erosion scars you can see from the ridge.",
    ],
    "mosque": [
        "Modest dress is required: women cover the hair and wear loose long garments, men wear long trousers. Robes are usually available to borrow at the gate.",
        "Remove footwear before stepping onto any carpeted prayer area.",
        "Keep voices low and stay out of the prayer hall during the five daily prayers unless you are invited in.",
        "Ask before photographing anyone at prayer; most will say yes, and asking is the whole point.",
    ],
    "church": [
        "Cover shoulders and knees inside the church, and remove hats.",
        "Services run through the day -- step aside and wait rather than walking through a Mass to see the altar.",
        "No flash photography near old retablos, santos or painted ceilings.",
    ],
    "ancestral": [
        "This sits inside a titled ancestral domain. Register at the barangay or tribal council desk and travel with a community guide -- it is a legal requirement under the IPRA, not a formality.",
        "Ask consent before photographing elders, ceremonies, houses or heirlooms, and accept no as an answer.",
        "Give no gifts of alcohol, and do not hand money or sweets directly to children; course any contribution through the council.",
        "Do not enter areas the guide marks as sacred, even to look from the edge.",
    ],
    "weaving": [
        "Never step over a loom or across stretched warp threads -- in most weaving traditions here that is a serious disrespect, not a superstition.",
        "Buy from the cooperative or the weaver's own centre rather than a reseller, and do not bargain below a posted cooperative price.",
        "Ask before photographing a work in progress; some patterns are family-held and not for publication.",
    ],
    "market": [
        "Bring your own bag. Several LGUs here fine vendors for handing out plastic.",
        "Ask before photographing a stall or a vendor's face, and buy something if you have taken their time.",
        "Haggling is normal on volume, not on a posted per-kilo price.",
    ],
    "lake": [
        "Do not wash, soap or dump anything in the lake; whole barangays drink and fish from it.",
        "Use the paddle or electric boats inside protected zones where they are offered instead of a motor.",
        "Keep clear of fish pens and traps -- they are someone's livelihood, not obstacles.",
    ],
    "surf": [
        "Learn the line-up priority before you paddle out; dropping in on a local is how visitors get a reputation here.",
        "Beginners take a board only with a local instructor. The reef bottom is shallow and unforgiving.",
        "Reef-safe sunscreen, and nothing left on the sand when you leave.",
    ],
    "marsh": [
        "Keep noise down near heronries and roosts -- a flushed colony can abandon nests.",
        "Stay in the boat where the guide says to; the peat edges will not hold your weight.",
        "Do not buy wild birds, turtles or orchids offered along the route.",
    ],
    "museum": [
        "No flash, no tripods and no touching, including the replicas.",
        "Human remains and burial goods are displayed with the consent of descendant communities. Photograph them only where signage allows.",
        "Bags go in the locker at the desk, not on your shoulder in a narrow gallery.",
    ],
    "heritage-town": [
        "These are lived-in houses, not a set. Stay on the street side unless you are invited in.",
        "Ask the caretaker before entering a chapel, convento or ancestral house, and sign the visitor book.",
        "Buy from the plaza vendors rather than bringing food in -- it is what keeps the heritage walk funded.",
    ],
    "springs": [
        "Shower before entering the pools and use no soap, shampoo or oil in the water.",
        "Glass bottles are prohibited at every pool on this list.",
        "Give way to residents during community hours; many of these springs are the barangay's own bathing place.",
    ],
    "hotspring": [
        "Limit soaks to 15-20 minutes and drink water between them; several of these springs run above 40 C.",
        "No soap, shampoo or alcohol in the pools.",
        "Shower in the rinse area before and after, and keep glass out.",
    ],
    "sanctuary": [
        "Keep to the viewing distance the wardens set and never bait or call an animal for a photo.",
        "Phones on silent, no flash, and no drones -- raptors and roosting colonies both react badly.",
        "Everything you carry in comes out with you; wildlife here has learned to raid bins.",
    ],
    "wartime": [
        "This is a memorial and for some families a grave. Keep the tone you would keep at one.",
        "Do not move, pocket or dig for ordnance, shell casings or bones. Report what you find to the caretaker.",
        "Ask before photographing people paying respects.",
    ],
    "farm": [
        "Walk the rows the guide shows you -- a crushed seedbed is a season lost for the grower.",
        "Wash or shoe-dip where it is provided; plant disease travels on footwear between farms.",
        "Pick only where picking is offered, and pay at the shed rather than eating as you go.",
    ],
}

# Rules every ancestral-domain or conflict-affected area entry carries.
ADVISORY_COORDINATE = (
    "Coordinate with the municipal tourism office or the Philippine National "
    "Police station a day ahead; access here is sometimes closed at short "
    "notice and the LGU is the only reliable source on the day."
)
