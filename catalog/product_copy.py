"""Category and product copy for Event Rental and Signature Seating."""

from django.utils.text import slugify

# folder slug -> display name, description, sort_order
EVENT_RENTAL_CATEGORIES = {
    "food-counter-catering": {
        "name": "Food Counter & Catering",
        "description": (
            "Create organised food stations and buffet spaces with our range of "
            "food counters and catering equipment."
        ),
        "sort_order": 1,
    },
    "mojo-barricade": {
        "name": "Barricade",
        "description": (
            "Define event boundaries, organise entry points and manage crowd "
            "movement with practical barricading solutions."
        ),
        "sort_order": 2,
    },
    "service-item": {
        "name": "Service Items",
        "description": (
            "Find essential equipment and accessories for food service, "
            "beverage stations and event arrangements."
        ),
        "sort_order": 3,
    },
    "arabian-tent": {
        "name": "Sheds & Stages",
        "description": (
            "Create covered event spaces and dedicated platforms with shed and "
            "stage rental solutions for different occasions."
        ),
        "sort_order": 4,
    },
    "fancy-tables": {
        "name": "Fancy Tables",
        "description": (
            "Add a distinctive touch to your event setup with decorative table "
            "designs suited to special arrangements and presentations."
        ),
        "sort_order": 5,
    },
    "tables": {
        "name": "Tables",
        "description": (
            "Explore practical table options for dining, display, serving and "
            "other event requirements."
        ),
        "sort_order": 6,
    },
    "air-cooler": {
        "name": "Air Coolers",
        "description": (
            "Make outdoor and indoor event spaces more comfortable with cooling "
            "equipment suited to different venue requirements."
        ),
        "sort_order": 7,
    },
    "decorative": {
        "name": "Decorative Items",
        "description": (
            "Complete your event setup with decorative rental elements that bring "
            "added character and visual appeal to the space."
        ),
        "sort_order": 8,
    },
}

# Normalized name key -> description (and optional display name)
EVENT_RENTAL_PRODUCTS = {
    "air-conditioner": {
        "name": "Air Conditioner",
        "description": "Keep indoor event spaces cool with our air conditioning unit.",
    },
    "jumbo-air-cooler": {
        "name": "Jumbo Air Cooler",
        "description": "A powerful cooling option for larger event spaces and gatherings.",
    },
    "mini-jumbo-air-cooler": {
        "name": "Mini Jumbo Air Cooler",
        "description": "A compact twin-fan cooler for effective airflow around event spaces.",
    },
    "symphony-air-cooler": {
        "name": "Symphony Air Cooler",
        "description": "A portable air cooler for maintaining comfortable event environments.",
    },
    "tower-air-cooler": {
        "name": "Tower Air Cooler",
        "description": "A slim, space-saving cooler for indoor events and gatherings.",
    },
    "arabian-tent-transparent": {
        "name": "Arabian Tent Transparent",
        "description": "A transparent-style Arabian tent for distinctive and spacious event settings.",
    },
    "arabian-tent": {
        "name": "Arabian Tent",
        "description": "An elegant covered structure for weddings, celebrations and outdoor events.",
    },
    "german-shed-transparent": {
        "name": "German Shed Transparent",
        "description": "A transparent-roof shed for bright and covered event spaces.",
    },
    "german-shed-white": {
        "name": "German Shed White",
        "description": "A white shed structure for outdoor gatherings and special occasions.",
    },
    "german-shed": {
        "name": "German Shed",
        "description": "A versatile covered structure for different event arrangements.",
    },
    "pipe-shamiyana-maroon-color": {
        "name": "Pipe Shamiyana Maroon Color",
        "description": "A traditional maroon shamiyana for festive and ceremonial occasions.",
    },
    "stage": {
        "name": "Stage",
        "description": "A raised platform for wedding ceremonies, performances and event presentations.",
    },
    "brown-cart": {
        "name": "Brown Cart",
        "description": "A rustic wooden cart for decorative displays and event presentations.",
    },
    "cane-basket-light": {
        "name": "Cane Basket Light",
        "description": "A woven basket-style light for warm and decorative illumination.",
    },
    "cradle": {
        "name": "Cradle",
        "description": "A decorative floral cradle for traditional celebrations and event displays.",
    },
    "fairy-light": {
        "name": "Fairy Light",
        "description": "Add a warm, sparkling touch to your event decorations.",
    },
    "filament-bulb": {
        "name": "Filament Bulb",
        "description": "A vintage-style bulb for warm and decorative lighting arrangements.",
    },
    "focus-light": {
        "name": "Focus Light",
        "description": "A focused LED light for highlighting stages and event features.",
    },
    "kerala-kuthuvilakku": {
        "name": "Kerala Kuthuvilakku",
        "description": "A traditional Kerala lamp for auspicious and ceremonial settings.",
    },
    "kiliavilakku": {
        "name": "Kiliavilakku",
        "description": "A traditional decorative lamp for cultural and festive arrangements.",
    },
    "kilaivilakku": {
        "name": "Kiliavilakku",
        "description": "A traditional decorative lamp for cultural and festive arrangements.",
    },
    "kuthuvilakku": {
        "name": "Kuthuvilakku",
        "description": "A classic standing lamp for entrances, stages and ceremonial décor.",
    },
    "mcp-panel-board": {
        "name": "MCP Panel Board",
        "description": "An electrical panel board for event power distribution requirements.",
    },
    "moroccan-lantern": {
        "name": "Moroccan Lantern",
        "description": "An intricately styled lantern for decorative and ambient lighting.",
    },
    "paper-ball": {
        "name": "Paper Ball",
        "description": "Colourful paper lanterns for festive decorations and event styling.",
    },
    "parcan-light": {
        "name": "Parcan Light",
        "description": "A stage lighting fixture for colourful event and performance lighting.",
    },
    "pixel-light": {
        "name": "Pixel Light",
        "description": "Decorative pixel lighting for vibrant stage and event effects.",
    },
    "rajasthan-swing": {
        "name": "Rajasthan Swing",
        "description": "A traditional Rajasthani swing for wedding and celebration décor.",
    },
    "spot-light": {
        "name": "Spot Light",
        "description": "A directional light for highlighting stages, décor and special features.",
    },
    "stick-light": {
        "name": "Stick Light",
        "description": "Decorative stick lighting for creating attractive visual arrangements.",
    },
    "swing-with-iron-stand": {
        "name": "Swing With Iron Stand",
        "description": "A decorative swing with an iron frame for event settings.",
    },
    "traditional-decor": {
        "name": "Traditional Decor",
        "description": "Traditional decorative pieces for cultural and ceremonial event arrangements.",
    },
    "uruli": {
        "name": "Uruli",
        "description": "A traditional decorative bowl for floral displays and event styling.",
    },
    "white-cart": {
        "name": "White Cart",
        "description": "A classic white cart for serving and decorative event displays.",
    },
    "white-flower-vase": {
        "name": "White Flower Vase",
        "description": "An elegant white vase for floral arrangements and table decorations.",
    },
    "donut-gold-table": {
        "name": "Donut Gold Table",
        "description": "A statement gold table for elegant event displays and arrangements.",
    },
    "fancy-gold-donut-table": {
        "name": "Fancy GOLD Donut Table",
        "description": "A decorative gold-finish table for stylish event settings.",
    },
    "fancy-gold-round-table": {
        "name": "Fancy GOLD Round Table",
        "description": "A round gold table for centrepieces and decorative displays.",
    },
    "fancy-gold-rectangale-table-2": {
        "name": "Fancy GOLD Rectangle Table 2",
        "description": "A gold-finish rectangular table for elegant event arrangements.",
    },
    "fancy-gold-rectangle-table-2": {
        "name": "Fancy GOLD Rectangle Table 2",
        "description": "A gold-finish rectangular table for elegant event arrangements.",
    },
    "fancy-gold-rectangale-table": {
        "name": "Fancy GOLD Rectangle Table",
        "description": "A stylish rectangular gold table for event displays and decoration.",
    },
    "fancy-gold-rectangle-table": {
        "name": "Fancy GOLD Rectangle Table",
        "description": "A stylish rectangular gold table for event displays and decoration.",
    },
    "s-fancy-gold-table": {
        "name": "S Fancy Gold Table",
        "description": "An S-shaped gold table for distinctive decorative arrangements.",
    },
    "dosa-tawa": {
        "name": "Dosa Tawa",
        "description": "A dosa cooking tawa for live food counters and catering.",
    },
    "fancy-gold-food-warmers": {
        "name": "Fancy Gold Food Warmers",
        "description": "Gold-finish food warmers for elegant buffet presentations.",
    },
    "fancy-gold-salad-stand": {
        "name": "Fancy Gold Salad Stand",
        "description": "A decorative gold salad stand for stylish buffet arrangements.",
    },
    "food-counters-2": {
        "name": "Food Counters 2",
        "description": "A decorative food counter for organised buffet and serving setups.",
    },
    "food-counters": {
        "name": "Food Counters",
        "description": "Functional food counters for catering and event serving arrangements.",
    },
    "gas-burners": {
        "name": "Gas Burners",
        "description": "Gas burners for on-site cooking and event catering requirements.",
    },
    "stainless-steel-dosa-tawa": {
        "name": "Stainless Steel Dosa Tawa",
        "description": "A stainless-steel dosa tawa for live cooking counters.",
    },
    "iron-dosa-tawa": {
        "name": "Iron Dosa Tawa",
        "description": "A sturdy iron tawa for dosa preparation and catering setups.",
    },
    "brass-rope-manager": {
        "name": "Brass Rope Manager",
        "description": (
            "Elegant brass stanchions with rope for organising entry areas and guest movement."
        ),
    },
    "brass-0-manager": {
        "name": "Brass Rope Manager",
        "description": (
            "Elegant brass stanchions with rope for organising entry areas and guest movement."
        ),
    },
    "metal-barricade": {
        "name": "Metal Barricade",
        "description": "Metal barriers for defining event boundaries and managing crowd movement.",
    },
    "mojo-barricade": {
        "name": "Mojo Barricade",
        "description": (
            "Heavy-duty modular barricades for organising event spaces and access points."
        ),
    },
    "beverage-services": {
        "name": "Beverage Services",
        "description": "A beverage dispenser for serving refreshments at event stations.",
    },
    "bowls-cups": {
        "name": "Bowls & Cups",
        "description": "Essential serving bowls and cups for dining and refreshment arrangements.",
    },
    "iron-cot": {
        "name": "Iron Cot",
        "description": "A traditional woven cot for themed event settings and displays.",
    },
    "mist-fan": {
        "name": "Mist Fan",
        "description": "A misting fan for cooling outdoor event spaces.",
    },
    "pedestal-fan": {
        "name": "Pedestal Fan",
        "description": "A standing fan for air circulation across event venues.",
    },
    "plates": {
        "name": "Plates",
        "description": "Serving plates for dining arrangements and catering requirements.",
    },
    "ss-food-warmers": {
        "name": "SS Food Warmers",
        "description": "Stainless-steel food warmers for organised buffet service.",
    },
    "ss-food-warms": {
        "name": "SS Food Warmers",
        "description": "Stainless-steel food warmers for organised buffet service.",
    },
    "stainless-steel-four-tap-wash-trough": {
        "name": "Stainless Steel Four Tap Wash Trough",
        "description": "A four-tap wash trough for convenient guest handwashing facilities.",
    },
    "steel-mugs": {
        "name": "Steel Mugs",
        "description": "Reusable steel mugs for serving beverages at events.",
    },
    "tea-can-soup-tureen": {
        "name": "Tea Can & Soup Tureen",
        "description": "Serving containers for tea, soup and refreshments.",
    },
    "two-tap-hand-wash": {
        "name": "Two Tap Hand Wash",
        "description": "A two-tap handwashing unit for event guest facilities.",
    },
    "wooden-two-tap-hand-wash": {
        "name": "Wooden Two Tap Hand Wash",
        "description": (
            "A wooden-finish wash station combining functionality with decorative appeal."
        ),
    },
    "ceramic-two-tap-hand-wash": {
        "name": "Ceramic Two Tap Hand Wash",
        "description": "A ceramic-style wash station for organised guest handwashing areas.",
    },
    "ss-salad-stand": {
        "name": "SS Salad Stand",
        "description": "A stainless-steel stand for presenting salads and buffet selections.",
    },
    "high-bar-table": {
        "name": "High Bar Table",
        "description": "A high table for cocktail spaces, networking and standing gatherings.",
    },
    "rectangle-table": {
        "name": "Rectangle Table",
        "description": "A practical rectangular table for dining, serving and event setups.",
    },
    "round-table": {
        "name": "Round Table",
        "description": "A round table for guest seating and dining arrangements.",
    },
    "square-table": {
        "name": "Square Table",
        "description": "A versatile square table for dining and event displays.",
    },
    "ss-rectangle-table": {
        "name": "SS Rectangle Table",
        "description": "A stainless-steel rectangular table for catering and service arrangements.",
    },
}

SIGNATURE_SEATING_PRODUCTS = {
    "black-double-sofa": {
        "name": "Black Double Sofa",
        "description": (
            "A classic black double sofa for elegant seating arrangements at weddings, "
            "receptions and events."
        ),
    },
    "black-single-sofa": {
        "name": "Black Single Sofa",
        "description": (
            "A sleek black single sofa suited for VIP seating, lounges and reception spaces."
        ),
    },
    "channel-tufted-backrest-sofa-red": {
        "name": "Channel Tufted Backrest Sofa Red",
        "description": (
            "A bold red sofa featuring a ribbed backrest and contemporary styling for "
            "standout event settings."
        ),
    },
    "cream-double-sofa": {
        "name": "Cream Double Sofa",
        "description": (
            "A soft cream-coloured sofa that brings a refined touch to wedding stages "
            "and lounge spaces."
        ),
    },
    "cream-single-sofa": {
        "name": "Cream Single Sofa",
        "description": (
            "A compact cream sofa for stylish individual seating and elegant event arrangements."
        ),
    },
    "diwan-with-back-rest": {
        "name": "Diwan With Back Rest",
        "description": (
            "A traditional diwan with a detailed wooden frame and cushioned seating for "
            "ceremonial settings."
        ),
    },
    "modular-channel-tufted-backrest-sofa-pink": {
        "name": "Modular Channel Tufted Backrest Sofa Pink",
        "description": (
            "A pink modular sofa featuring channel tufting for modern and stylish event seating."
        ),
    },
    "modular-channel-tufted-backrest-sofa-white": {
        "name": "Modular Channel Tufted Backrest Sofa White",
        "description": (
            "A white channel-tufted sofa that complements elegant stages and contemporary "
            "event décor."
        ),
    },
    "modular-channel-tufted-backrest-sofa": {
        "name": "Modular Channel Tufted Backrest Sofa",
        "description": (
            "A coordinated modular seating arrangement for spacious lounges and "
            "sophisticated event settings."
        ),
    },
    "ratan-sofa-big": {
        "name": "Ratan Sofa Big",
        "description": (
            "A spacious rattan sofa set with a distinctive woven finish for relaxed event seating."
        ),
    },
    "ratan-sofa-small": {
        "name": "Ratan Sofa Small",
        "description": (
            "A compact rattan seating set for intimate lounges and decorative event arrangements."
        ),
    },
    "vip-leather-sofa": {
        "name": "VIP Leather Sofa",
        "description": (
            "A premium black leather sofa set for VIP lounges, receptions and formal gatherings."
        ),
    },
    "white-double-sofa": {
        "name": "White Double Sofa",
        "description": (
            "A clean, white double sofa for wedding stages, photo settings and elegant "
            "lounge arrangements."
        ),
    },
    "white-single-sofa": {
        "name": "White Single Sofa",
        "description": (
            "A minimalist white single sofa for individual seating and refined event spaces."
        ),
    },
    "blue-modern-velvet-curved-diwan": {
        "name": "Blue Modern Velvet Curved Diwan",
        "description": (
            "A contemporary curved diwan in blue velvet for distinctive lounge and "
            "stage arrangements."
        ),
    },
    "color-diwan": {
        "name": "Color Diwan",
        "description": (
            "A collection of colourful diwans to bring vibrant seating options to "
            "different event settings."
        ),
    },
    "floor-diwan": {
        "name": "Floor Diwan",
        "description": (
            "A low-level diwan arrangement for traditional seating and relaxed event spaces."
        ),
    },
    "green-modern-velvet-curved-diwan": {
        "name": "Green Modern Velvet Curved Diwan",
        "description": (
            "A curved green velvet diwan that adds a fresh, contemporary touch to event décor."
        ),
    },
    "modular-ribbed-velvet-diwan-red": {
        "name": "Modular Ribbed Velvet Diwan Red",
        "description": (
            "A bold red ribbed velvet diwan for eye-catching stage and lounge arrangements."
        ),
    },
    "modular-ribbed-velvet-diwan": {
        "name": "Modular Ribbed Velvet Diwan",
        "description": (
            "A modern ribbed velvet diwan with a distinctive design for stylish event seating."
        ),
    },
    "modular-ribbed-velvet-sofa-blue": {
        "name": "Modular Ribbed Velvet Sofa Blue",
        "description": (
            "A blue ribbed velvet sofa with a contemporary look for lounge and stage settings."
        ),
    },
    "modular-ribbed-velvet-sofa-green-color": {
        "name": "Modular Ribbed Velvet Sofa Green Color",
        "description": (
            "A green velvet sofa featuring a modular ribbed design for elegant event spaces."
        ),
    },
    "modular-ribbed-velvet-sofa-purple-color": {
        "name": "Modular Ribbed Velvet Sofa Purple Color",
        "description": (
            "A purple ribbed velvet sofa that brings a rich colour accent to event seating."
        ),
    },
    "pallet-diwan": {
        "name": "Pallet Diwan",
        "description": (
            "A pallet-style diwan arrangement for relaxed seating and contemporary event setups."
        ),
    },
    "purple-modern-velvet-curved-diwan": {
        "name": "Purple Modern Velvet Curved Diwan",
        "description": (
            "A purple velvet curved diwan for vibrant and distinctive seating arrangements."
        ),
    },
    "red-modern-velvet-curved-diwan": {
        "name": "Red Modern Velvet Curved Diwan",
        "description": (
            "A striking red curved diwan for wedding stages and statement lounge settings."
        ),
    },
    "white-diwan": {
        "name": "White Diwan",
        "description": (
            "A classic white diwan with a graceful draped finish for elegant event arrangements."
        ),
    },
    "yellow-modern-velvet-curved-diwan": {
        "name": "Yellow Modern Velvet Curved Diwan",
        "description": (
            "A bright yellow velvet curved diwan that adds warmth and character to event spaces."
        ),
    },
    "arm-acrylic-louis-ghost-chairs": {
        "name": "Arm Acrylic Louis Ghost Chairs",
        "description": (
            "Transparent acrylic chairs with armrests for modern dining and sophisticated "
            "event arrangements."
        ),
    },
    "armless-acrylic-iron-chairs": {
        "name": "Armless Acrylic Iron Chairs",
        "description": (
            "A clear armless chair with a classic backrest design for contemporary event seating."
        ),
    },
    "armless-acrylic-oval-chairs": {
        "name": "Armless Acrylic Oval Chairs",
        "description": (
            "Transparent oval-back chairs for stylish dining layouts and elegant celebrations."
        ),
    },
    "chiavari-fiber-chairs": {
        "name": "Chiavari Fiber Chairs",
        "description": (
            "Classic black Chiavari-style chairs with white cushions for weddings and "
            "formal occasions."
        ),
    },
    "fancy-wooden-chairs": {
        "name": "Fancy Wooden Chairs",
        "description": (
            "Elegant wooden chairs with woven back detailing for classic and refined "
            "event settings."
        ),
    },
    "gold-chameleon-metal-chairs": {
        "name": "Gold Chameleon Metal Chairs",
        "description": (
            "Distinctive gold metal chairs with geometric back detailing for stylish "
            "event arrangements."
        ),
    },
    "gold-chiavari-fiber-chairs": {
        "name": "Gold Chiavari Fiber Chairs",
        "description": (
            "Gold Chiavari-style chairs with cushioned seats for weddings and special celebrations."
        ),
    },
    "gold-chiavari-iron-chairs": {
        "name": "Gold Chiavari Iron Chairs",
        "description": (
            "Gold iron Chiavari chairs for elegant dining arrangements and grand occasions."
        ),
    },
    "golden-banquet-chairs": {
        "name": "Golden Banquet Chairs",
        "description": (
            "Ornate golden banquet chairs with cushioned seating for grand wedding and "
            "reception settings."
        ),
    },
    "golden-king-chairs": {
        "name": "Golden King Chairs",
        "description": (
            "Statement king-style chairs with elegant gold detailing for distinguished "
            "seating arrangements."
        ),
    },
    "golden-stainless-chairs": {
        "name": "Golden Stainless Chairs",
        "description": (
            "Gold-finish stainless steel chairs with an oval backrest for sophisticated "
            "event spaces."
        ),
    },
    "governor-chairs": {
        "name": "Governor Chairs",
        "description": (
            "Classic governor-style wooden chairs with upholstered seating for formal and "
            "traditional settings."
        ),
    },
    "hi-back-cushion-blue-chair": {
        "name": "Hi Back Cushion Blue Chair",
        "description": (
            "A blue high-back cushioned chair for comfortable and stylish guest seating."
        ),
    },
    "hi-back-cushion-white-chair": {
        "name": "Hi Back Cushion White Chair",
        "description": (
            "A white high-back cushioned chair for elegant seating at weddings and formal events."
        ),
    },
    "hi-bar-black-chairs": {
        "name": "Hi Bar Black Chairs",
        "description": (
            "Black high-bar chairs with a contemporary design for cocktail counters and "
            "social spaces."
        ),
    },
    "hi-bar-white-chairs": {
        "name": "Hi Bar White Chairs",
        "description": (
            "White high-bar chairs for modern bar counters, networking spaces and event lounges."
        ),
    },
    "low-raise-chairs-1": {
        "name": "Low Raise Chairs 1",
        "description": (
            "An ornate low-rise chair with decorative gold detailing for traditional event seating."
        ),
    },
    "low-raise-chairs-2": {
        "name": "Low Raise Chairs 2",
        "description": (
            "A decorative low-rise chair with an elaborate backrest for ceremonial arrangements."
        ),
    },
    "low-raise-chairs-3": {
        "name": "Low Raise Chairs 3",
        "description": (
            "A grand ornamental low-rise chair for distinctive wedding and stage settings."
        ),
    },
    "low-raise-chairs-4": {
        "name": "Low Raise Chairs 4",
        "description": (
            "A traditional dark wooden low-rise chair for classic and cultural event arrangements."
        ),
    },
    "low-raise-chairs-5": {
        "name": "Low Raise Chairs 5",
        "description": (
            "An intricately designed low-rise chair with an elegant sculpted backrest for "
            "special occasions."
        ),
    },
    "low-raise-chairs-6": {
        "name": "Low Raise Chairs 6",
        "description": (
            "A gold-finish low-rise chair with a traditional design for wedding and "
            "ceremonial seating."
        ),
    },
    "rosegold-banquet-chairs": {
        "name": "Rosegold Banquet Chairs",
        "description": (
            "Elegant rose-gold banquet chairs with cushioned seating for stylish wedding "
            "and event dining arrangements."
        ),
    },
}


def lookup_product(stem_or_name, catalogue):
    key = slugify(stem_or_name or "")
    if not key:
        return None
    if key in catalogue:
        return catalogue[key]
    # Tolerate minor stem differences (ampersand, extra spaces already handled by slugify)
    for cand, data in catalogue.items():
        if cand.replace("-", "") == key.replace("-", ""):
            return data
    return None
