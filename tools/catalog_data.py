"""Product data taken from the Narayan Equipments catalogue PDF (dimensions in inches)."""

CATS = [
    ("restaurant", "Restaurant & catering", "Cooking ranges, bain-maries, chapati puffers, shawarma machines, cutters and mincers."),
    ("steel", "Stainless-steel products", "Work tables, sinks, trolleys, racks, counters, dining tables and GN pans."),
    ("fastfood", "Fast food equipment", "Grillers, pizza ovens, toasters, salamanders, fryers, waffle bakers and warmers."),
    ("bakery", "Bakery equipment", "Bread slicers, dough sheeters, deck ovens and cake display counters."),
    ("refrigeration", "Refrigeration", "Visi coolers, kitchen refrigerators, under-counters, pizza make lines, ice makers and freezers."),
    ("ventilation", "Ventilation", "Exhaust hoods, baffle filters and ducting, made to order."),
    ("utility", "Utility & crowd control", "Dustbins and queue stands."),
]

# fields: cat, slug, name, img (pdf image id or img/ path), fab (made in our workshop?), short, specs (list of (label, value)) or variants (header, rows)
P = []
def p(cat, slug, name, img, fab, short, specs=None, variants=None, keywords=""):
    if isinstance(variants, str): keywords, variants = variants, None
    P.append(dict(cat=cat, slug=slug, name=name, img=img, fab=fab, short=short, specs=specs or [], variants=variants, kw=keywords))

D = "Dimensions"
# ---------------- Restaurant & catering ----------------
p("restaurant","single-burner-range","Single Burner Range","005-006",True,"Heavy-duty single-burner gas range with undershelf.",[(D,"24 × 24 × 32")])
p("restaurant","two-burner-range","2 Burner Range","005-005",True,"Two high-flame burners with splash back and pot rest, ideal for Chinese and Indian cooking.",[(D,"28 × 54 × 32")],"chinese range")
p("restaurant","three-burner-range","3 Burner Range","005-007",True,"Three-burner gas range with splash back and undershelf.",[(D,"24 × 72 × 32")])
p("restaurant","four-burner-range","4 Burner Range","005-008",True,"Four-burner Indian range with pot rests and undershelf for high-volume cooking.",[(D,"24 × 96 × 32")],"indian range")
p("restaurant","four-burner-continental-range","4 Burner Continental Range","005-009",True,"Square four-burner range for continental cooking.",[(D,"48 × 48 × 32")])
p("restaurant","bain-marie","Bain Marie (8 & 10 Pot)","006-015",True,"Floor-standing stainless-steel bain-marie that keeps cooked food hot for service.",
  variants=(["Model",D],[["8 pot","24 × 48 × 32"],["10 pot","24 × 60 × 32"]]))
p("restaurant","table-top-electric-bain-marie-4-pan","Table Top Electric Bain Marie – 4 Pan","006-018",False,"Counter-top electric bain-marie with four pans and drain tap.",[(D,"30 × 30 × 11")])
p("restaurant","electric-bain-marie-with-glass","Table Top Electric Bain Marie with Glass","006-017",False,"Electric bain-marie with sneeze-guard glass for counters and buffets.",
  variants=(["Model",D],[["5 pan","14 × 60 × 12"],["6 pan","14 × 72 × 12"]]))
p("restaurant","table-top-electric-bain-marie-3-pan","Table Top Electric Bain Marie – 3 Pan","006-019",False,"Compact three-pan electric bain-marie.",[(D,"23 × 18 × 11")])
p("restaurant","chapati-puffer","Chapati Puffer","007-024",True,"Gas chapati plate with puffing grill, in six sizes.",
  variants=(["Model",D],[["1","15 × 24 × 13"],["2","15 × 30 × 13"],["3","15 × 36 × 13"],["4","15 × 42 × 13"],["5","24 × 36 × 13"],["6","24 × 48 × 13"]]),keywords="dosa plate tawa")
p("restaurant","rumali-roti-machine","Rumali Roti Machine (Table Top)","007-025",False,"Table-top gas rumali roti dome.",[("Diameter",'15"')])
p("restaurant","pulveriser","Pulveriser","007-026",False,"Stainless-steel pulveriser for grinding spices and grains.",variants=(["Model","Power"],[["2 HP","2 HP"],["3 HP","3 HP"],["5 HP","5 HP"]]))
p("restaurant","dough-kneader","Dough Kneader","007-028",False,"Spiral dough kneader with stainless-steel bowl.",variants=(["Model","Capacity"],[["5 kg","5 kg"],["10 kg","10 kg"],["20 kg","20 kg"],["30 kg","30 kg"],["40 kg","40 kg"]]))
p("restaurant","shawarma-machine-2-burner","Shawarma Machine – 2 Burner (Gas)","008-033",False,"Gas shawarma machine with two burners.",[(D,"16 × 11 × 20")])
p("restaurant","electric-shawarma-machine","Electric Shawarma Machine","008-034",False,"Electric vertical shawarma broiler.",[(D,"21 × 24 × 38"),("Volts","3N~380V"),("Power","8 kW")])
p("restaurant","vegetable-cutter","Vegetable Cutter","008-035",False,"Electric vegetable cutter with multiple feed tubes.",[("Power","1 HP")])
p("restaurant","meat-mincer","Meat Mincer","008-037",False,"Electric meat mincer, 120 kg per hour.",[(D,"16 × 7 × 16"),("Voltage","220V / 50Hz"),("Power","0.55 kW"),("Output","120 kg/h")])

# ---------------- Stainless steel ----------------
p("steel","work-table","Work Table (2 Undershelves)","010-043",True,"Stainless-steel work table with splash back and two undershelves.",[(D,"24 × 36 × 32"),("Size","Custom sizes available")])
p("steel","work-table-with-cabinet","Work Table with Cabinet","010-045",True,"Work table with drawers and sliding-door cabinet storage.",[(D,"Customised")])
p("steel","work-table-with-overshelf","Work Table with Overshelf","010-048",True,"Work table with undershelves and two overshelves.",[(D,"24 × 60 × 32 + 15 + 12")])
p("steel","preparation-table","Preparation Table","010-047",True,"Prep table with GN-pan overshelf for ingredients.",[(D,"Customised")])
p("steel","masala-trolley","Masala Trolley","010-049",True,"Mobile spice trolley with eight masala containers.",[(D,"24 × 36 × 32")])
p("steel","serving-trolley","Serving Trolley","010-050",True,"Three-tier stainless-steel serving trolley on castors.",[(D,"24 × 36 × 32")])
p("steel","storage-rack","Storage Rack","011-055",True,"Stainless-steel storage rack with four or five shelves.",variants=(["Model",D],[["4 shelves","22 × 45 × 66"],["5 shelves","22 × 45 × 66"]]))
p("steel","dining-table-with-folding-stools","Dining Table with Folding Stools","011-056",True,"Canteen dining table with six attached folding stools.",[(D,"71 × 31 × 31")],"canteen table")
p("steel","two-sink-with-work-table","2 Sink with Work Table","011-058",True,"Double sink with attached work table, sink on the left or right.",variants=(["Model",D],[["Sink on right","24 × 60 × 32"],["Sink on left","24 × 60 × 32"]]))
p("steel","single-sink","Single Sink","011-059",True,"Single-bowl stainless-steel sink unit.",[(D,"24 × 24 × 32")])
p("steel","corner-sink","Corner Sink","011-061",True,"L-shaped corner sink that uses corner space.",[(D,"24 × 28 × 32")])
p("steel","sink-with-work-table","Sink with Work Table","011-062",True,"Double sink with drainboard and undershelf.",[(D,"24 × 48 × 32")])
p("steel","pani-puri-counter","Pani Puri Counter","012-067",True,"Pani puri counter with glass display and pani dispensers.",[(D,"Customised")])
p("steel","barbeque-trolley","Barbeque Trolley","012-068",True,"Charcoal barbeque trolley with canopy.",[(D,"15 × 36 × 32 + 40")])
p("steel","chaat-counter","Chaat Counter","012-071",True,"Mobile chaat counter with canopy and storage cabinet.",[(D,"Customised")])
p("steel","counter-top-barbeque","Counter Top Barbeque","012-073",True,"Counter-top charcoal barbeque with skewers.",[(D,"Customised")])
p("steel","gn-pans","GN Pans (Gastronorm)","012-075",False,"Stainless-steel gastronorm pans and lids in full and fractional sizes.",
  variants=(["Size","Thickness (mm)"],[["1/1 × 20","0.6"],["1/1 × 40","0.6"],["1/1 × 65","0.6"],["1/1 × 100","0.7"],["1/1 × 150","0.7"],["1/6 × 65","0.6"],["1/6 × 100","0.7"],["1/6 × 150","0.7"],["1/6 × 200","0.7"],["Cover for 1/6","0.7"],["1/9 × 65","0.6"]]))

# ---------------- Fast food ----------------
p("fastfood","hot-dog-grill","Hot Dog Grill","014-082",False,"Electric roller grill for hot dogs and sausages.",[(D,"22 × 10 × 7"),("Volts","220V / 50Hz"),("Power","1 kW")])
p("fastfood","sandwich-griller-double","Sandwich Griller Double","014-080",False,"Double contact grill for sandwiches and panini.",[(D,"23 × 16 × 6"),("Grill plate","9.5 × 19"),("Volts","220V / 50Hz"),("Power","1.8 kW + 1.8 kW")])
p("fastfood","pizza-oven-stone","Pizza Oven (Stone)","014-083",False,"Two-deck electric pizza oven with stone base.",[(D,"22 × 22 × 17"),("Stone size","16 × 16, 2 pcs"),("Temperature","0–350°C"),("Volts","220–240V / 50–60Hz"),("Power","2 kW + 2 kW")])
p("fastfood","electric-gas-pizza-oven","Electric / Gas Pizza Oven","014-084",False,"Double-deck pizza oven in electric or LPG versions.",
  variants=(["","Electric","Gas"],[[D,"35 × 31 × 30","36 × 31 × 30"],["Stone / inner size","24 × 24","24 × 24"],["Volts","3N~380V","220V~50Hz"],["Power / fuel","8.4 kW","LPG"]]))
p("fastfood","conveyor-pizza-oven","Electric / Gas Conveyor Pizza Oven","014-085",False,"Conveyor pizza oven for continuous baking, electric or LPG.",
  variants=(["","Electric","Gas"],[[D,"43 × 22 × 15","43 × 22 × 17"],["Volts","220–240V / 50–60Hz","220V~50Hz"],["Power / fuel","6.7 kW","LPG"],["Workstation","14 × 39","14 × 39"]]))
p("fastfood","four-slice-toaster","4 Slice Toaster","015-091",False,"Commercial four-slice pop-up toaster.",[("Size","14 × 8 × 9"),("Power","2.3 kW")])
p("fastfood","salamander","Salamander","015-092",False,"Wall or counter salamander for grilling and gratinating.",
  variants=(["Model",D,"Volts","Power"],[["Small","18 × 18 × 19","220–240V / 50–60Hz","2.8 kW"],["Large","24 × 18 × 19","220–240V","4 kW"]]))
p("fastfood","salamander-grill","Salamander with Grill","015-094",False,"Salamander with lower grill plate.",[(D,"19 × 19 × 32"),("Volts","220–240V / 50–60Hz"),("Power","0.65 kW")])
p("fastfood","electric-conveyor-toaster","Electric Conveyor Toaster","015-093",False,"Conveyor toaster for buffets and breakfast service.",
  variants=(["Model",D,"Volts","Power"],[["Standard","11 × 17 × 15","220–240V / 50–60Hz","1.3 kW"],["ECT-527","19 × 17 × 15","220–240V / 50–60Hz","2.2 kW"]]))
p("fastfood","electric-fryer-with-stand","1 Tank 2 Basket Electric Fryer with Stand","015-095",False,"Floor-standing electric fryer, 30 litres.",[("Capacity","30 L"),("Power","10 kW"),("Volts","380V")])
p("fastfood","electric-fryer-with-tap","1 Tank 2 Basket Electric Fryer with Tap","015-096",False,"Counter-top electric fryer with oil drain taps.",[("Capacity","12 L"),("Power","3.25 kW + 3.25 kW"),("Volts","220–240V / 50–60Hz")])
p("fastfood","two-tank-electric-fryer","2 Tank 2 Basket Electric Fryer","015-097",False,"Twin-tank counter-top electric fryer.",[("Capacity","6 L"),("Power","2.5 kW + 2.5 kW"),("Volts","220–240V / 50–60Hz")])
p("fastfood","stick-waffle-baker","Stick Waffle Baker","016-105",False,"Six-stick waffle baker.",[(D,"14 × 13 × 10"),("Voltage","220–240V / 50–60Hz"),("Power","1.55 kW"),("Model","SW-1111, 6 stick")])
p("fastfood","square-waffle-baker","Square Waffle Baker","016-106",False,"Square waffle baker.",[(D,"11 × 15 × 9"),("Voltage","220–240V / 50–60Hz"),("Power","1.23 kW")])
p("fastfood","induction-cooker","Induction Cooker","016-107",False,"Commercial induction cooker, 3.6 kW, with timer.",[(D,"17 × 14 × 4"),("Power","3.6 kW"),("Volts","220–240V / 50–60Hz"),("Temperature","60–270°C"),("Timer","0–24 hrs, LED display"),("Settings","13 power levels (0.4–3.6 kW), 13 temperature settings")])
p("fastfood","food-warming-tray","Food Warming Tray","016-108",False,"Heated pass shelf with overhead warming lamps.",[(D,"29 × 23 × 22"),("Power","0.8 kW"),("Volts","220–240V / 50–60Hz")])
p("fastfood","food-display-warmer","Food Display Warmer","016-109",False,"Curved-glass heated display for snacks.",[(D,"27 × 18 × 26"),("Power","1.85 kW"),("Volts","220–240V / 50–60Hz")])
p("fastfood","pizza-display-warmer","Pizza Display Warmer","016-110",False,"Three-shelf heated display for pizza and snacks.",[(D,"19 × 19 × 32"),("Volts","220–240V / 50–60Hz"),("Power","0.65 kW")])

# ---------------- Bakery ----------------
p("bakery","bread-slicer","Bread Slicer","018-118",False,"Electric bread slicer, 32 slices of 12 mm.",[(D,"26 × 29 × 30"),("Volts","220V / 50Hz"),("Power","250 W"),("Slices","32 pcs, 12 mm")])
p("bakery","dough-sheeter","Table Top Dough Sheeter","018-119",False,"Table-top dough sheeter for pastry and puff.",[(D,"82 × 35 × 24"),("Conveyor belt","20 × 79"),("Power","0.55 kW"),("Volts","220V / 380V / 50Hz"),("Working position W/H","82 / 24"),("Resting position W/H","30 / 33"),("Roller gap","1–35 mm"),("Max. dough","5 kg")])
p("bakery","electric-deck-oven-3-deck","Electric Deck Oven – 3 Deck / 6 Tray","018-120",False,"Three-deck electric bakery oven, six trays.",[(D,"48 × 32 × 60"),("Tray size","16 × 24"),("Volts","3N~380V / 50Hz"),("Power","4.5 kW + 4.5 kW + 4.5 kW")])
p("bakery","electric-deck-oven-1-deck","Electric Deck Oven – 1 Deck","018-121",False,"Single-deck electric bakery oven, one or two trays.",
  variants=(["Model",D,"Tray size","Power"],[["1 deck / 1 tray (BEEB-670E)","35 × 23 × 14","16 × 24","3 kW"],["1 deck / 2 tray (BEEB-671E)","48 × 32 × 23","16 × 24","4.5 kW"]]))
p("bakery","display-showcase-wave","Refrigerated Display Showcase – Wave Shape","018-128",False,"Refrigerated cake and pastry showcase with wave-shape front.",variants=(["Model",D],[["4 ft","48 × 26 × 48"],["5 ft","60 × 26 × 48"]]),keywords="cake display counter")
p("bakery","display-showcase-curved","Refrigerated Display Showcase – Curved Glass","018-124",False,"Refrigerated cake showcase with curved front glass.",variants=(["Model",D],[["4 ft","48 × 26 × 48"],["5 ft","60 × 26 × 48"]]),keywords="cake display counter")

# ---------------- Refrigeration ----------------
p("refrigeration","visi-cooler-single-door","Visi Cooler – Single Door","020-137",False,"Glass-door beverage cooler, 380 litres.",[("Capacity","380 L"),(D,"24 × 25 × 79"),("Temperature","0–10°C"),("Power","200 W"),("Volts","220V / 50Hz")])
p("refrigeration","visi-cooler-double-door","Visi Cooler – Double Door","020-138",False,"Two-door glass beverage cooler, 700 or 1000 litres.",
  variants=(["Capacity",D,"Temperature","Power"],[["700 L","42 × 25 × 81","0–10°C","280 W"],["1000 L","59 × 25 × 81","0–10°C","450 W"]]))
p("refrigeration","six-door-vertical-refrigerator","6 Door Vertical Refrigerator","020-139",False,"Six-door stainless-steel kitchen refrigerator / freezer.",[(D,"71 × 28 × 75"),("Power","490 W"),("Volts","220V / 50Hz"),("Temperature","−6 to −12°C / 0–10°C")])
p("refrigeration","two-door-vertical-refrigerator","2 Door Vertical Refrigerator","020-141",False,"Two-door stainless-steel kitchen refrigerator, 400 litres.",[("Capacity","400 L"),(D,"27 × 27 × 81"),("Power","190 W"),("Volts","220V / 50Hz"),("Temperature","0–10°C")])
p("refrigeration","water-cooler","Water Cooler","020-140",False,"Stainless-steel drinking water cooler.",variants=(["Capacity",D],[["100 L","22 × 22 × 50"],["150 L","24 × 22 × 50"],["200 L","26 × 22 × 50"]]))
p("refrigeration","pizza-make-line","Pizza Make Line","021-147",False,"Refrigerated pizza prep counter with topping pans.",
  variants=(["Model",D,"Power","Temperature"],[["5 ft","59 × 28 × 37","220 W","0–10°C"],["6 ft","71 × 28 × 37","250 W","0–10°C"]]))
p("refrigeration","cold-bain-marie","Cold Bain Marie","021-148",False,"Refrigerated topping display with glass cover, six pans.",[(D,"53 × 12 (6 pans)"),("Volts","220V / 50Hz"),("Power","370 W"),("Temperature","0–10°C")],"salad counter")
p("refrigeration","under-counter-refrigerator","Under Counter Refrigerator","021-149",False,"Stainless-steel under-counter refrigerator with work top.",
  variants=(["Model",D,"Power","Temperature"],[["5 ft","59 × 24 × 31","160 W","−5 to +5°C"],["6 ft","71 × 31 × 31","175 W","−5 to +5°C"]]))
p("refrigeration","fried-ice-cream-machine","Fried Ice Cream Machine","021-150",False,"Cold-plate rolled ice cream machine with topping pans.",[(D,"39 × 26 × 35"),("Volts","220V / 50Hz"),("Input power","2.4 kW")])
p("refrigeration","ice-maker","Ice Maker","021-151",False,"Self-contained cube ice maker.",
  variants=(["Model",D,"Daily output","Storage","Power"],[["20 kg","16 × 18 × 30","20 kg / 24 h","8 kg","0.22 kW"],["35 kg","20 × 20 × 31","35 kg / 24 h","15 kg","0.35 kW"]]))
p("refrigeration","curved-glass-chest-freezer","Curved Glass Door Chest Freezer","022-157",False,"Display chest freezer with curved sliding glass lids.",
  variants=(["Capacity",D,"Temperature"],[["298 L","48 × 24 × 36","−15 to −23°C"],["528 L","64 × 25 × 35","−15 to −23°C"],["668 L","75 × 26 × 35","−15 to −23°C"]]))
p("refrigeration","hard-top-chest-freezer","Hard Top Chest Freezer","022-159",False,"Chest freezer with solid hinged lid.",variants=(["Capacity",D],[["285 L","43 × 26 × 33"],["395 L","54 × 29 × 33"],["465 L","61 × 29 × 33"]]))

# ---------------- Ventilation (made to order) ----------------
p("ventilation","kitchen-exhaust-hood","Kitchen Exhaust Hood","img:hoods.jpg",True,"Wall and island canopy hoods made to the length of your cooking line.",[("Types","Wall canopy, island canopy"),(D,"Made to order"),("Filters","Baffle grease filters")])
p("ventilation","baffle-grease-filter","Baffle Grease Filter","img:hoods.jpg",True,"Removable stainless-steel grease filters for hoods.",[(D,"Standard and custom sizes"),("Use","New hoods and replacements")])
p("ventilation","exhaust-fresh-air-ducting","Exhaust & Fresh-Air Ducting","img:hoods.jpg",True,"Duct runs from the hood to your exhaust point, plus fresh-air supply.",[("Scope","Fabrication and installation on site")])

# ---------------- Utility ----------------
p("utility","dustbin","Dustbins","023-166",False,"Stainless-steel twin bins and wheeled or dual-colour plastic bins.",[("Types","SS twin bin, wheeled plastic bin, dual wet/dry bin"),(D,"Standard")])
p("utility","queue-stand","Queue Stand","023-171",False,"Rope queue stands in steel or gold finish, and barricades.",[("Types","Steel rope stand, gold rope stand, barricade"),(D,"Standard")])

# products to feature on each landing page
FEATURE = {
 "hotel-kitchen-equipment": ["four-burner-range","two-burner-range","bain-marie","six-door-vertical-refrigerator","work-table-with-overshelf","kitchen-exhaust-hood"],
 "restaurant-kitchen-equipment": ["two-burner-range","three-burner-range","chapati-puffer","work-table","sink-with-work-table","under-counter-refrigerator"],
 "canteen-kitchen-equipment": ["four-burner-range","bain-marie","chapati-puffer","dining-table-with-folding-stools","dough-kneader","water-cooler"],
 "hospital-kitchen-equipment": ["serving-trolley","bain-marie","two-door-vertical-refrigerator","storage-rack","sink-with-work-table","work-table"],
 "college-hostel-kitchen-equipment": ["four-burner-range","chapati-puffer","dining-table-with-folding-stools","bain-marie","water-cooler","dough-kneader"],
 "cloud-kitchen-equipment": ["two-burner-range","electric-fryer-with-tap","under-counter-refrigerator","preparation-table","induction-cooker","storage-rack"],
 "kitchen-exhaust-hood": ["kitchen-exhaust-hood","baffle-grease-filter","exhaust-fresh-air-ducting","four-burner-range","two-burner-range","three-burner-range"],
 "commercial-cooking-range": ["single-burner-range","two-burner-range","three-burner-range","four-burner-range","four-burner-continental-range","chapati-puffer"],
 "stainless-steel-kitchen-equipment": ["work-table","work-table-with-cabinet","single-sink","corner-sink","storage-rack","masala-trolley"],
 "commercial-kitchen-design": ["four-burner-range","work-table-with-overshelf","sink-with-work-table","kitchen-exhaust-hood","storage-rack","under-counter-refrigerator"],
 "kitchen-equipment-pune": ["four-burner-range","bain-marie","work-table","pizza-make-line","visi-cooler-double-door","electric-deck-oven-3-deck"],
 "kitchen-equipment-thane-navi-mumbai": ["two-burner-range","work-table","electric-fryer-with-tap","pizza-oven-stone","under-counter-refrigerator","chaat-counter"],
}
