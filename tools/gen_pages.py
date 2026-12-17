#!/usr/bin/env python3
"""Generate SEO landing pages for Narayan Equipments into site/<slug>/index.html."""
import json, os, re, html, sys, urllib.parse

SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site"))
DOMAIN = os.environ.get("DOMAIN", "https://narayanequipments.com").rstrip("/")  # e.g. https://www.narayanequipments.com

NAME = "Narayan Equipment & Design Zone"
PHONE = "+91 83560 73584"
TEL = "+918356073584"
WA = "918356073584"
ADDR = "2/9 Amar Bahadur Singh Compound, JVLR Road, Jogeshwari East, Mumbai 400060"
FACTORY = "Barnad Market, A.G. Link Road, near RR Steel, Saki Naka, Andheri East, Mumbai 400072"

STEPS = [("Site visit", "We measure the space and understand your menu, meals per day and budget."),
         ("Layout & quote", "A kitchen layout with an itemised equipment list and price."),
         ("Fabrication", "Equipment built in stainless steel to the approved drawing."),
         ("Installation", "Delivery, fitting and a working check on site."),
         ("Service", "Maintenance and repairs from the team that built it.")]

P = []
def page(**k): P.append(k)

# ---------------- SECTOR PAGES ----------------
page(slug="hotel-kitchen-equipment", group="sector", short="Hotel kitchens",
 title="Hotel Kitchen Equipment Manufacturer in Mumbai | Narayan Equipments",
 desc="Hotel and resort kitchen equipment made in Mumbai: cooking ranges, exhaust hoods, banquet and room-service counters, prep and wash areas. Design, fabrication and installation across India.",
 eyebrow="Hotels & resorts", h1="Hotel kitchen equipment, built for <em class='s'>every</em> outlet",
 lead="A hotel runs several kitchens at once: the main production kitchen, the all-day restaurant, banquets and room service. We design and build the equipment for each, in stainless steel, so they work as one system.",
 img="range-line.jpg", alt="Stainless-steel cooking line in a hotel kitchen",
 cards=[("Main production kitchen","Indian, Chinese and continental cooking lines with bulk cookers for high volumes."),
        ("Banquet kitchen","Bulk cooking, holding and dispatch counters sized for wedding and conference service."),
        ("Restaurant & coffee shop","Show-kitchen counters, griddles and pick-up passes for à la carte service."),
        ("Room-service pantry","Compact prep, hot-holding and trolley parking close to the service lift."),
        ("Bakery & pastry","Ovens on stands, marble-top or steel work tables and tray racks."),
        ("Pot wash & dishwash","Soak sinks, dish landing tables and racks laid out for a one-way flow.")],
 plan_h="What to plan in a hotel kitchen",
 plan=[("One flow, raw to plated","Receiving, stores, prep, cooking and dispatch should move in one direction so raw and cooked food never cross."),
       ("Banquet peaks","Banquet kitchens see the biggest rush. Bulk cookers and holding counters are sized for the largest event you host."),
       ("Ventilation per line","Each cooking line needs its own hood and ducting sized to the heat it produces."),
       ("Room to clean","Equipment on legs or castors and continuous splashbacks make daily deep-cleaning quicker.")],
 faqs=[("What kitchen equipment does a hotel need?","A hotel usually needs a main production kitchen with Indian, Chinese and continental cooking ranges, a banquet kitchen with bulk cookers and holding counters, a restaurant kitchen with a pick-up pass, a room-service pantry, a bakery section, and pot-wash and dishwash areas, all under suitable exhaust hoods."),
       ("Do you supply equipment for new hotels and renovations?","Yes. We plan and build complete hotel kitchens for new projects and also replace or add equipment in running kitchens."),
       ("Can you work with our architect or hotel consultant?","Yes. We can build to your consultant's layout or prepare the layout ourselves, and coordinate gas, water, drainage and exhaust points with your site team."),
       ("Do you install hotel kitchens outside Mumbai?","Yes. We manufacture in Mumbai and install across India, including Goa and Madhya Pradesh.")],
 related=["restaurant-kitchen-equipment","commercial-cooking-range","kitchen-exhaust-hood","commercial-kitchen-design"],
 wa="Hi Narayan Equipments, I need a quote for hotel kitchen equipment.")

page(slug="restaurant-kitchen-equipment", group="sector", short="Restaurant kitchens",
 title="Restaurant Kitchen Equipment Manufacturer in Mumbai | Narayan Equipments",
 desc="Restaurant and café kitchen equipment made to fit your space: Chinese and Indian ranges, tandoors, exhaust hoods, work tables, sinks and pick-up counters. Free site visit in Mumbai.",
 eyebrow="Restaurants & cafés", h1="Restaurant kitchen equipment that fits <em class='s'>your</em> menu",
 lead="Most restaurant kitchens are tight, hot and busy. We build every piece to your exact measurements and lay out the line around your menu, so the team can cook fast without getting in each other's way.",
 img="prep-line.jpg", alt="Chef working at a stainless-steel restaurant cooking line",
 cards=[("Cooking ranges","Chinese ranges, Indian ranges and bhatti, and gas burners sized to your dishes."),
        ("Tandoor & grill","Tandoor stations and griddles positioned under the hood with prep space beside them."),
        ("Exhaust hood","Canopy hoods with baffle grease filters and ducting to your exhaust point."),
        ("Prep tables & sinks","Stainless-steel work tables with undershelves, and single or double-bowl sinks."),
        ("Pick-up counter","Hot pass and pick-up counters between the kitchen and your service staff."),
        ("Racks & storage","Dry-store shelving, tray racks and wall shelves for small kitchens.")],
 plan_h="What to plan in a restaurant kitchen",
 plan=[("Start from the menu","A Chinese, North Indian or multi-cuisine menu needs a different line. We size burners and counters to the dishes you sell most."),
       ("Use every centimetre","Custom sizes let equipment fit odd corners and columns, which standard sizes waste."),
       ("Keep the pass clear","Orders move faster when the pick-up counter sits between the line and the service door."),
       ("Hood and fire safety","The hood should cover the whole cooking line, with filters that are easy to remove and clean.")],
 faqs=[("What equipment do I need to open a restaurant kitchen?","You need cooking equipment for your menu (gas ranges, Chinese or Indian ranges, tandoor or griddle), an exhaust hood over the cooking line, stainless-steel work tables, sinks for washing and prep, storage racks and a pick-up counter. We make a list for your exact menu and space after a site visit."),
       ("Can you build equipment for a small restaurant or café?","Yes. Because we fabricate in-house, we build to your measurements, which helps most in compact kitchens."),
       ("How do I get a price for my restaurant kitchen?","Call or WhatsApp +91 83560 73584. We visit your site, draw a layout and send an itemised quote at no cost."),
       ("Do you also service the equipment after installation?","Yes. The same team that builds and installs your kitchen handles maintenance and repairs.")],
 related=["cloud-kitchen-equipment","commercial-cooking-range","kitchen-exhaust-hood","stainless-steel-kitchen-equipment"],
 wa="Hi Narayan Equipments, I need a quote for restaurant kitchen equipment.")

page(slug="canteen-kitchen-equipment", group="sector", short="Canteen kitchens",
 title="Canteen Kitchen Equipment for Industrial & Corporate Canteens | Narayan Equipments",
 desc="Industrial and corporate canteen kitchen equipment: bulk cookers, idli and rice steamers, chapati and dosa stations, serving counters and wash areas. Manufactured in Mumbai, installed across India.",
 eyebrow="Industrial & corporate canteens", h1="Canteen kitchen equipment for <em class='s'>hundreds</em> of meals a day",
 lead="Factory, office and institutional canteens cook large batches to fixed meal times. We build bulk cooking, holding and serving equipment so every shift is served hot and on time.",
 img="ovens.jpg", alt="Commercial cooking equipment in a large canteen kitchen",
 cards=[("Bulk cookers & boiling pans","For dal, rice, sabzi and gravies in large batches."),
        ("Idli & rice steamers","Steam cooking for breakfast and lunch volumes."),
        ("Chapati & dosa stations","Griddles and plates with prep tables alongside."),
        ("Serving counters","Bain-maries and self-service counters with tray slides."),
        ("Vegetable prep area","Prep tables and sinks for washing and cutting in bulk."),
        ("Dishwash & plate return","Plate return counters, soak sinks and drying racks.")],
 plan_h="What to plan in a canteen kitchen",
 plan=[("Size to the peak shift","Equipment is sized for the largest meal served at one time, not the daily total."),
       ("Hold food hot","Bain-maries and holding counters keep food at serving temperature through the meal."),
       ("Separate serving and returns","A separate plate return route keeps the serving line moving."),
       ("Built for daily heavy use","Heavy-gauge stainless steel and simple, cleanable designs suit long hours.")],
 faqs=[("What equipment is needed for an industrial canteen?","An industrial canteen typically needs bulk cookers or boiling pans, rice and idli steamers, chapati or dosa griddles, a vegetable prep area with sinks, bain-marie serving counters with tray slides, a plate return counter and a dishwash area, all under exhaust hoods."),
       ("Can you plan a canteen for a fixed number of meals?","Yes. Tell us the meals per shift and the menu, and we size the cooking and serving equipment to match."),
       ("Do you supply corporate cafeterias as well?","Yes. We build kitchens and serving counters for corporate cafeterias, factories, hostels and institutions."),
       ("Can you take on a canteen outside Maharashtra?","Yes. We manufacture in Mumbai and install across India.")],
 related=["college-hostel-kitchen-equipment","hospital-kitchen-equipment","commercial-cooking-range","stainless-steel-kitchen-equipment"],
 wa="Hi Narayan Equipments, I need a quote for canteen kitchen equipment.")

page(slug="hospital-kitchen-equipment", group="sector", short="Hospital kitchens",
 title="Hospital Kitchen Equipment Manufacturer | Narayan Equipments, Mumbai",
 desc="Hospital kitchen equipment for patient, staff and visitor meals: easy-clean stainless-steel prep and cooking lines, diet kitchens, food trolleys and wash areas. Designed and built in Mumbai.",
 eyebrow="Hospitals & healthcare", h1="Hospital kitchen equipment that is <em class='s'>easy</em> to keep clean",
 lead="A hospital kitchen feeds patients, staff and visitors, often with special diets, every day of the year. We build stainless-steel equipment with smooth, cleanable surfaces and plan the kitchen so meals reach the wards on time.",
 img="racks.jpg", alt="Stainless-steel tray racks in a hospital kitchen",
 cards=[("Main cooking line","Ranges, bulk cookers and steamers for patient and staff meals."),
        ("Diet kitchen","A separate prep and cooking area for special and therapeutic diets."),
        ("Tray assembly","Work tables and racks to plate and check patient trays."),
        ("Food trolleys","Stainless-steel trolleys for moving meals to wards."),
        ("Prep & wash","Separate sinks for vegetables, meat and pots."),
        ("Storage","Racks and shelving for dry stores and clean utensils.")],
 plan_h="What to plan in a hospital kitchen",
 plan=[("Hygiene first","Smooth welds, rounded edges and equipment on legs reduce places where dirt collects."),
       ("Separate diets","A separate diet section keeps special meals apart from general cooking."),
       ("Ward delivery","Trolley parking and a clear route to the service lift keep delivery on time."),
       ("Runs all year","Simple, robust equipment and local service support keep the kitchen running.")],
 faqs=[("What equipment does a hospital kitchen need?","A hospital kitchen usually needs a main cooking line, a separate diet kitchen, tray assembly tables, food trolleys for ward delivery, separate sinks for vegetables, meat and pots, and storage racks, all in easy-to-clean stainless steel."),
       ("Can you plan a separate diet kitchen?","Yes. We lay out a separate prep and cooking section for special diets as part of the kitchen design."),
       ("Do you make food trolleys for hospitals?","Yes. We fabricate stainless-steel trolleys to suit your trays and ward routes."),
       ("Do you service hospital kitchens after installation?","Yes. Our team handles maintenance and repairs after handover.")],
 related=["canteen-kitchen-equipment","stainless-steel-kitchen-equipment","commercial-kitchen-design","college-hostel-kitchen-equipment"],
 wa="Hi Narayan Equipments, I need a quote for hospital kitchen equipment.")

page(slug="college-hostel-kitchen-equipment", group="sector", short="College & hostel kitchens",
 title="College, Hostel & School Kitchen Equipment | Narayan Equipments, Mumbai",
 desc="Kitchen equipment for college messes, hostels, schools and hotel management training kitchens. Bulk cooking, serving counters and training kitchen lines, made in Mumbai.",
 eyebrow="Colleges, hostels & schools", h1="Mess and training kitchens for <em class='s'>colleges</em> and hostels",
 lead="Hostel messes cook three meals a day for hundreds of students. Hospitality colleges need training kitchens where students learn on real equipment. We build both, and we have delivered kitchens for Rizvi Hotel Management College in Mumbai.",
 img="design.jpg", alt="Stainless-steel kitchen equipment in an institutional kitchen",
 cards=[("Mess kitchen","Bulk cookers, steamers and chapati stations for daily meals."),
        ("Serving counters","Bain-maries and self-service counters with tray slides."),
        ("Training kitchen","Individual cooking stations and demonstration counters for hospitality students."),
        ("Bakery training","Ovens on stands, work tables and racks for bakery classes."),
        ("Dishwash","Plate return, soak sinks and drying racks."),
        ("Stores","Dry-store shelving and racks.")],
 plan_h="What to plan in a college or hostel kitchen",
 plan=[("Size to the mess hall","Equipment matches the number of students served in each sitting."),
       ("Training layouts","Training kitchens need stations where each student can work and the instructor can see everyone."),
       ("Tough, simple equipment","Students and large teams need equipment that is robust and easy to clean."),
       ("Budget planning","An itemised quote lets institutions plan the kitchen in phases if needed.")],
 faqs=[("Have you built kitchens for colleges?","Yes. We have delivered kitchens for Rizvi Hotel Management College in Mumbai, among other institutional projects."),
       ("What equipment is needed for a hostel mess?","A hostel mess usually needs bulk cookers, rice and idli steamers, chapati griddles, a vegetable prep area, bain-marie serving counters, a plate return counter and a dishwash area."),
       ("Can you build training kitchens for hotel management colleges?","Yes. We build training kitchens with individual cooking stations, demonstration counters and bakery sections."),
       ("Do you work with schools?","Yes. We build kitchens for schools, hostels, colleges and other institutions across India.")],
 related=["canteen-kitchen-equipment","hospital-kitchen-equipment","commercial-cooking-range","commercial-kitchen-design"],
 wa="Hi Narayan Equipments, I need a quote for a college or hostel kitchen.")

page(slug="cloud-kitchen-equipment", group="sector", short="Cloud kitchens",
 title="Cloud Kitchen Equipment Setup in Mumbai | Narayan Equipments",
 desc="Cloud kitchen equipment made to fit small spaces: compact cooking lines, exhaust hoods, prep tables, packing counters and racks. Custom-built in Mumbai for delivery-only brands.",
 eyebrow="Cloud kitchens", h1="Cloud kitchen equipment for <em class='s'>small</em> spaces",
 lead="Delivery kitchens run in compact spaces, often with more than one brand on the same line. We build to your exact measurements and plan a short path from cooking to packing to the delivery handover window.",
 img="shelving.jpg", alt="Shelving and utensils in a compact commercial kitchen",
 cards=[("Compact cooking line","Ranges and griddles sized to the brands you run."),
        ("Exhaust hood","Hood and ducting to suit small or basement spaces."),
        ("Prep tables","Work tables with undershelves and wall shelves above."),
        ("Packing counter","A dedicated counter for packing and labelling orders."),
        ("Handover window","A pick-up counter or window for delivery partners."),
        ("Racks","Racks for packaging stock and dry stores.")],
 plan_h="What to plan in a cloud kitchen",
 plan=[("Multiple brands, one line","Shared equipment is arranged so each brand's dishes can be cooked without clashing."),
       ("Packing is a station","A clear packing area prevents order mix-ups at peak time."),
       ("Use the walls","Wall shelves and racks free up floor space."),
       ("Ventilation","Small kitchens get hot quickly, so the hood and ducting matter even more.")],
 faqs=[("What equipment do I need for a cloud kitchen?","A cloud kitchen needs a compact cooking line suited to its menu, an exhaust hood, stainless-steel prep tables, a packing counter, racks for packaging and stores, and a handover counter for delivery partners."),
       ("Can you fit a cloud kitchen into a very small space?","Yes. We fabricate to your measurements, so equipment can fit spaces where standard sizes do not."),
       ("Can one kitchen run several brands?","Yes. We plan the line so the equipment can be shared across brands."),
       ("How quickly can you visit my site?","Call or WhatsApp +91 83560 73584 to fix a site visit time.")],
 related=["restaurant-kitchen-equipment","kitchen-exhaust-hood","stainless-steel-kitchen-equipment","commercial-kitchen-design"],
 wa="Hi Narayan Equipments, I need a quote for cloud kitchen equipment.")

# ---------------- PRODUCT / SERVICE PAGES ----------------
page(slug="kitchen-exhaust-hood", group="product", short="Kitchen exhaust hoods",
 title="Commercial Kitchen Exhaust Hood Manufacturer in Mumbai | Narayan Equipments",
 desc="Stainless-steel commercial kitchen exhaust hoods with baffle grease filters and ducting. Wall and island canopy hoods made to size in Mumbai and installed across India.",
 eyebrow="Ventilation", h1="Commercial kitchen exhaust hoods, <em class='s'>made</em> to size",
 lead="A good hood keeps smoke, heat and grease out of the kitchen and makes it safer to work in. We fabricate wall and island canopy hoods in stainless steel, fit baffle grease filters and run ducting to your exhaust point.",
 img="hoods.jpg", alt="Stainless-steel commercial kitchen exhaust hood with baffle filters",
 cards=[("Wall canopy hoods","For cooking lines placed against a wall."),
        ("Island canopy hoods","For cooking lines in the middle of the kitchen."),
        ("Baffle grease filters","Removable stainless-steel filters that trap grease and are easy to wash."),
        ("Ducting","Duct runs from the hood to your exhaust fan or outlet."),
        ("Fresh-air supply","Fresh-air ducting to replace the air the hood removes."),
        ("Lighting provision","Space for lights in the hood so the cooking line is well lit.")],
 plan_h="How to choose a kitchen exhaust hood",
 plan=[("Cover the whole line","The hood should extend over the full length of the cooking equipment, with an overhang on the open sides."),
       ("Match the heat","Tandoors, Chinese ranges and bulk cookers produce more heat and smoke, so they need more extraction."),
       ("Filters you can clean","Baffle filters lift out for washing, which keeps the hood working and reduces fire risk."),
       ("Plan the duct route","A short, direct duct route works better than long runs with many bends.")],
 faqs=[("What is a commercial kitchen exhaust hood?","A commercial kitchen exhaust hood is a stainless-steel canopy over the cooking line that captures smoke, heat and grease. Grease filters trap oil, and ducting carries the air out of the building through an exhaust fan."),
       ("What size exhaust hood do I need?","The hood should cover the full length of your cooking line with an overhang on the open sides. The exact size depends on the equipment under it, so we measure on site."),
       ("What are baffle filters?","Baffle filters are removable stainless-steel panels in the hood that make the air change direction so grease separates out. They are washed regularly."),
       ("Do you make hoods for existing kitchens?","Yes. We make hoods to fit existing kitchens as well as new ones.")],
 related=["commercial-cooking-range","restaurant-kitchen-equipment","hotel-kitchen-equipment","stainless-steel-kitchen-equipment"],
 wa="Hi Narayan Equipments, I need a quote for a kitchen exhaust hood.")

page(slug="commercial-cooking-range", group="product", short="Cooking ranges",
 title="Commercial Cooking Range, Chinese Range & Bhatti Manufacturer | Narayan Equipments",
 desc="Commercial gas cooking ranges made in Mumbai: Chinese ranges, Indian ranges and bhatti, 1 to 4 burner ranges, bulk cookers, tandoors and dosa plates for hotels, restaurants and canteens.",
 eyebrow="Cooking equipment", h1="Commercial cooking ranges for <em class='s'>Indian</em> kitchens",
 lead="Indian commercial kitchens cook at high heat and in large volumes. We build Chinese ranges, Indian ranges and bhatti, multi-burner gas ranges and bulk cookers in stainless steel, sized to your menu and line length.",
 img="range-line.jpg", alt="Commercial gas burner range with stainless-steel bain-marie",
 cards=[("Chinese range","High-flame wok burners for Chinese and Indo-Chinese cooking."),
        ("Indian range & bhatti","Burners for kadhai cooking, gravies and tadka."),
        ("Gas ranges (1 to 4 burner)","General cooking ranges for every kitchen size."),
        ("Bulk cookers","Large-capacity burners and boiling pans for canteens and banquets."),
        ("Tandoor","Tandoor stations for breads and kebabs."),
        ("Dosa plate & griddle","Flat cooking plates for dosas, chapatis and grills.")],
 plan_h="How to choose a commercial cooking range",
 plan=[("Match burners to dishes","Wok cooking needs high-flame Chinese burners; gravies and dal need steady Indian burners."),
       ("Line length","Ranges are built to fit the exact length of your cooking line and hood."),
       ("Volume","Canteens and banquets need bulk cookers, while restaurants need more individual burners."),
       ("Under a hood","Every range should sit fully under the exhaust hood.")],
 faqs=[("What is the difference between a Chinese range and an Indian range?","A Chinese range has high-flame wok burners for fast, very hot stir-fry cooking. An Indian range has burners suited to kadhai cooking, gravies and slow simmering. Many kitchens use both on the same line."),
       ("What is a bhatti in a commercial kitchen?","A bhatti is a heavy-duty Indian burner used for large kadhais and bulk cooking in restaurants, caterers and canteens."),
       ("Can you build a cooking range to a custom size?","Yes. We fabricate ranges to fit your cooking line and the number of burners you need."),
       ("Do you also supply tandoors and dosa plates?","Yes. We build and supply tandoor stations, dosa plates and griddles as part of the cooking line.")],
 related=["kitchen-exhaust-hood","restaurant-kitchen-equipment","canteen-kitchen-equipment","hotel-kitchen-equipment"],
 wa="Hi Narayan Equipments, I need a quote for a commercial cooking range.")

page(slug="stainless-steel-kitchen-equipment", group="product", short="Stainless-steel equipment",
 title="Stainless Steel Kitchen Equipment Manufacturer in Mumbai | Work Tables, Sinks, Racks",
 desc="Stainless-steel commercial kitchen equipment fabricated in Mumbai: work tables, sinks, pot-wash tables, racks, trolleys, shelving and service counters, made to your sizes.",
 eyebrow="Stainless-steel fabrication", h1="Stainless-steel kitchen equipment, <em class='s'>fabricated</em> in Mumbai",
 lead="We fabricate stainless-steel commercial kitchen equipment in our own workshop in Saki Naka, Andheri East, Mumbai. Because we make it ourselves, every table, sink, rack and counter can be built to the size your kitchen needs.",
 img="prep-line.jpg", alt="Long stainless-steel prep and cooking counter",
 cards=[("Work tables","With undershelves, drawers or splashbacks, in any length."),
        ("Sinks","Single, double and three-bowl sinks, with drainboards."),
        ("Pot-wash & dishwash tables","Landing tables and soak sinks for washing areas."),
        ("Racks & shelving","Tray and pan racks, dry-store shelving and wall shelves."),
        ("Trolleys","Utility, plate and food trolleys on castors."),
        ("Counters","Pick-up, pass-through, buffet and service counters.")],
 plan_h="Why stainless steel for commercial kitchens",
 plan=[("Hygienic","Stainless steel has a non-porous surface that is easy to wash and sanitise."),
       ("Durable","It stands up to heat, water and daily heavy use."),
       ("Made to size","Fabrication lets equipment fit around columns, corners and existing services."),
       ("Easy to maintain","Simple designs mean fewer places for dirt and easier repairs.")],
 faqs=[("Why is stainless steel used in commercial kitchens?","Stainless steel is used because it is hygienic, easy to clean, resistant to heat and water, and durable under daily heavy use."),
       ("Can you make stainless-steel tables and sinks to custom sizes?","Yes. We fabricate in our own Mumbai workshop, so tables, sinks, racks and counters are made to your measurements."),
       ("Do you deliver stainless-steel equipment outside Mumbai?","Yes. We deliver and install across India."),
       ("Can I order a single piece of equipment?","Yes. Call or WhatsApp +91 83560 73584 with your requirement and sizes.")],
 related=["kitchen-exhaust-hood","commercial-cooking-range","commercial-kitchen-design","restaurant-kitchen-equipment"],
 wa="Hi Narayan Equipments, I need a quote for stainless-steel kitchen equipment.")

page(slug="commercial-kitchen-design", group="product", short="Kitchen design & setup",
 title="Commercial Kitchen Design & Setup in Mumbai | Narayan Equipments",
 desc="Commercial kitchen design and turnkey setup: layout planning around your menu and staff flow, equipment fabrication, installation and service. Free site visit and itemised quote.",
 eyebrow="Design & turnkey setup", h1="Commercial kitchen design and <em class='s'>complete</em> setup",
 lead="A good kitchen starts with the layout. We plan where every piece goes around your menu, team and utility points, then build the equipment and install it, so one team is responsible from drawing to handover.",
 img="design.jpg", alt="Commercial kitchen equipment laid out to a planned design",
 cards=[("Site survey","We measure the space and note gas, water, drainage, power and exhaust points."),
        ("Layout drawing","A plan showing each zone and piece of equipment."),
        ("Itemised quote","Every item listed with its size and price."),
        ("Fabrication","Equipment made in our Mumbai workshop to the approved drawing."),
        ("Installation","Delivery, fitting and a working check on site."),
        ("After-sales service","Maintenance and repairs from the same team.")],
 plan_h="The principles we design by",
 plan=[("One-way flow","Food moves from receiving to stores, prep, cooking and dispatch without crossing back."),
       ("Zones","Separate areas for raw prep, cooking, service and washing."),
       ("Short distances","Things used together sit together, so staff walk less."),
       ("Ready for growth","Space and utility points are planned for equipment you may add later.")],
 faqs=[("What does commercial kitchen design include?","Commercial kitchen design includes a site survey, a layout showing each zone and piece of equipment, an equipment list, and planning of gas, water, drainage, power and exhaust points."),
       ("Do you offer turnkey commercial kitchen setup?","Yes. We design the layout, fabricate and supply the equipment, install it and service it afterwards."),
       ("Is the site visit free?","Yes. The site visit, layout and itemised quote are free."),
       ("Can you redesign an existing kitchen?","Yes. We can re-plan and upgrade a running kitchen, including in phases to limit downtime.")],
 related=["hotel-kitchen-equipment","restaurant-kitchen-equipment","stainless-steel-kitchen-equipment","kitchen-exhaust-hood"],
 wa="Hi Narayan Equipments, I need help designing a commercial kitchen.")

# ---------------- LOCATION PAGES ----------------
page(slug="kitchen-equipment-pune", group="place", short="Pune",
 title="Commercial Kitchen Equipment Supplier in Pune | Narayan Equipments",
 desc="Commercial kitchen equipment for hotels, restaurants, canteens and institutions in Pune, manufactured in Mumbai and installed on site. Design, fabrication, installation and service.",
 eyebrow="Pune", h1="Commercial kitchen equipment in <em class='s'>Pune</em>",
 lead="We design and build commercial kitchens for businesses in Pune and across Maharashtra. Equipment is fabricated in our Mumbai workshop, then delivered and installed by our own team.",
 img="range-line.jpg", alt="Commercial cooking line built for a Pune kitchen",
 cards=[("Hotels","Production, banquet and restaurant kitchens."),
        ("Restaurants & cafés","Cooking lines, hoods and prep areas made to fit."),
        ("Industrial canteens","Bulk cooking and serving for factories."),
        ("IT & corporate cafeterias","Kitchens and serving counters for office campuses."),
        ("Colleges & hostels","Mess kitchens and training kitchens."),
        ("Hospitals","Easy-clean kitchens with diet sections.")],
 plan_h="How we work in Pune",
 plan=[("Site visit","We visit your site in Pune to measure and understand the requirement."),
       ("Made in Mumbai","Equipment is fabricated in our Saki Naka workshop."),
       ("Delivered and installed","Our own team delivers and installs on site."),
       ("Service support","We continue to support the kitchen after handover.")],
 faqs=[("Do you supply commercial kitchen equipment in Pune?","Yes. We design, manufacture, deliver and install commercial kitchen equipment for hotels, restaurants, canteens, institutions and hospitals in Pune."),
       ("Where is the equipment made?","In our workshop at Saki Naka, Andheri East, Mumbai."),
       ("Do you visit sites in Pune?","Yes. Call or WhatsApp +91 83560 73584 to arrange a site visit.")],
 related=["kitchen-equipment-thane-navi-mumbai","canteen-kitchen-equipment","hotel-kitchen-equipment","commercial-kitchen-design"],
 wa="Hi Narayan Equipments, I need kitchen equipment in Pune.")

page(slug="kitchen-equipment-thane-navi-mumbai", group="place", short="Thane & Navi Mumbai",
 title="Commercial Kitchen Equipment in Thane & Navi Mumbai | Narayan Equipments",
 desc="Commercial kitchen equipment manufacturer serving Thane, Navi Mumbai and the Mumbai region: hotels, restaurants, cloud kitchens, canteens and hospitals. Free site visit.",
 eyebrow="Thane & Navi Mumbai", h1="Kitchen equipment in <em class='s'>Thane</em> and Navi Mumbai",
 lead="From our workshop in Saki Naka, Andheri East, we serve kitchens across the Mumbai region, including Thane, Navi Mumbai, Bhiwandi, Kalyan and Panvel, with design, fabrication, installation and service.",
 img="prep-line.jpg", alt="Stainless-steel commercial kitchen line",
 cards=[("Restaurants & cafés","Cooking lines, hoods and prep areas made to fit."),
        ("Cloud kitchens","Compact lines and packing counters."),
        ("Hotels & banquets","Production and banquet kitchens."),
        ("Industrial canteens","For factories and warehouses in Thane, Bhiwandi and Navi Mumbai."),
        ("Hospitals","Easy-clean kitchens and food trolleys."),
        ("Schools & colleges","Mess and training kitchens.")],
 plan_h="Why a local manufacturer helps",
 plan=[("Quick site visits","We are in the same region, so visits and measurements are easy to arrange."),
       ("Made to measure","Equipment is fabricated to your exact sizes."),
       ("Fast service","Our team can reach you quickly for maintenance and repairs."),
       ("One team","Design, fabrication, installation and service from one team.")],
 faqs=[("Do you supply kitchen equipment in Thane and Navi Mumbai?","Yes. We design, manufacture, install and service commercial kitchen equipment across Thane, Navi Mumbai and the wider Mumbai region."),
       ("Where are your office and factory?","Our office is at 2/9 Amar Bahadur Singh Compound, JVLR Road, Jogeshwari East, Mumbai 400060, and our factory is at Barnad Market, A.G. Link Road, near RR Steel, Saki Naka, Andheri East, Mumbai 400072."),
       ("How do I book a site visit?","Call or WhatsApp +91 83560 73584.")],
 related=["kitchen-equipment-pune","cloud-kitchen-equipment","restaurant-kitchen-equipment","stainless-steel-kitchen-equipment"],
 wa="Hi Narayan Equipments, I need kitchen equipment in Thane / Navi Mumbai.")

BY = {p["slug"]: p for p in P}

def strip(t): return html.unescape(re.sub("<[^>]+>", "", t))
def abs_url(path): return (DOMAIN + path) if DOMAIN else path

WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.08c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.23 1.36.2 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35zM12.05 21.5h-.01a9.43 9.43 0 0 1-4.8-1.32l-.35-.2-3.57.93.95-3.48-.22-.36a9.4 9.4 0 0 1-1.45-5.03c0-5.2 4.24-9.44 9.46-9.44a9.4 9.4 0 0 1 9.44 9.45c0 5.21-4.24 9.45-9.45 9.45zm8.04-17.49A11.3 11.3 0 0 0 12.05.7C5.78.7.68 5.8.68 12.06c0 2 .52 3.96 1.52 5.68L.58 23.3l5.7-1.5a11.33 11.33 0 0 0 5.77 1.47c6.27 0 11.37-5.1 11.37-11.36 0-3.04-1.18-5.89-3.33-8.04z"/></svg>'
CALL_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'

def footer_links(prefix):
    cols = {"sector": "Kitchens by sector", "product": "Equipment & services", "place": "Areas we serve"}
    out = []
    for g, h in cols.items():
        items = "".join(f'<li><a href="{prefix}{p["slug"]}/">{p["short"]}</a></li>' for p in P if p["group"] == g)
        if g == "product":
            items += f'<li><a href="{prefix}guides/">Guides</a></li>'
        if g == "place":
            items = '<li><a href="' + prefix + '#india">Pan India</a></li>'
        out.append(f'<div><h4>{h}</h4><ul>{items}</ul></div>')
    return "".join(out)

def render(p):
    wa = f"https://wa.me/{WA}?text=" + urllib.parse.quote(p["wa"])
    path = f'/{p["slug"]}/'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": strip(p["h1"]), "serviceType": p["short"], "description": p["desc"],
         "provider": {"@type": "LocalBusiness", "name": NAME, "telephone": "+91-8356073584",
                      "address": {"@type": "PostalAddress", "streetAddress": "2/9 Amar Bahadur Singh Compound, JVLR Road, Jogeshwari East",
                                  "addressLocality": "Mumbai", "addressRegion": "Maharashtra", "postalCode": "400060", "addressCountry": "IN"}},
         "areaServed": ({"@type": "City", "name": p["eyebrow"]} if p["group"] == "place" else {"@type": "Country", "name": "India"})},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": abs_url("/")},
            {"@type": "ListItem", "position": 2, "name": p["short"], "item": abs_url(path)}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]}]}
    canon = f'<link rel="canonical" href="{abs_url(path)}">\n' if DOMAIN else ""
    ogimg = abs_url("/img/" + p["img"]) if DOMAIN else "../img/" + p["img"]
    cards = "".join(f'<div class="card"><h3>{h}</h3><p>{t}</p></div>' for h, t in p["cards"])
    plan = "".join(f'<li><b>{h}</b>{t}</li>' for h, t in p["plan"])
    steps = "".join(f'<li><b>{h}</b><span>{t}</span></li>' for h, t in STEPS)
    faqs = "".join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in p["faqs"])
    rel = "".join(f'<a href="../{s}/">{BY[s]["short"]}</a>' for s in p["related"]) + '<a href="../products/">Full product catalogue</a>'
    return f'''<!DOCTYPE html>
<html lang="en-IN" data-look="steel">
<head>
<meta charset="utf-8">
<script>try{{var t=new URLSearchParams(location.search).get("theme");document.documentElement.dataset.look=t||"steel"}}catch(e){{}}</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(p["title"])}</title>
<meta name="description" content="{html.escape(p["desc"])}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
{canon}<meta name="geo.region" content="IN-MH">
<meta name="geo.placename" content="Mumbai">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="Narayan Equipments">
<meta property="og:title" content="{html.escape(p["title"])}">
<meta property="og:description" content="{html.escape(p["desc"])}">
<meta property="og:image" content="{ogimg}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f2f4f7">
<link rel="icon" type="image/png" href="../img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700&family=Bodoni+Moda:ital,opsz,wght@1,6..96,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/page.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="../"><img src="../img/logo-mark.png" alt="Narayan Equipments logo" width="42" height="42"><span>Narayan Equipments<small>Equipment &amp; Design Zone</small></span></a>
<nav aria-label="Main"><a href="../products/">Products</a><a href="../#services">Services</a><a href="../#projects">Projects</a><a href="../#story">About us</a><a href="../#contact">Contact</a><a class="q" href="#quote">Get a quote</a></nav>
</div></header>
<main>
<div class="wrap hero">
<ol class="crumbs"><li><a href="../">Home</a></li><li aria-current="page">{p["short"]}</li></ol>
<div class="hgrid">
<div><span class="eyebrow"><i></i>{p["eyebrow"]}</span><h1>{p["h1"]}</h1></div>
<div><p class="lead">{p["lead"]}</p>
<div class="ctas"><a class="btn wa" href="{wa}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a><a class="btn ink" href="tel:{TEL}">{CALL_SVG}Call {PHONE}</a></div></div>
</div>
<div class="hpic"><img src="../img/{p["img"]}" alt="{html.escape(p["alt"])}" width="1600" height="900" fetchpriority="high"></div>
</div>

<section class="b"><div class="wrap">
<div class="sh"><div><span class="tag">What we build</span><h2>Equipment for {p["short"].lower() if p["group"]!="place" else "kitchens in " + p["short"]}</h2></div>
<p class="lead">Every piece is fabricated in stainless steel in our Mumbai workshop and made to fit your space.</p></div>
<div class="cards">{cards}</div>
</div></section>

<section class="b"><div class="wrap prose">
<div><span class="tag">Planning guide</span><h2>{p["plan_h"]}</h2><p class="lead" style="margin-top:16px">We plan these with you at the site visit, before anything is built.</p></div>
<ul>{plan}</ul>
</div></section>

<section class="b"><div class="wrap">
<div class="sh"><div><span class="tag">How we work</span><h2>Five steps, one team</h2></div><p class="lead">From the first measurement to service after handover, you deal with the people who build your kitchen.</p></div>
<ol class="steps">{steps}</ol>
</div></section>

<section class="b"><div class="wrap">
<div class="sh"><div><span class="tag">Questions</span><h2>Frequently asked questions</h2></div></div>
<div class="faq">{faqs}</div>
</div></section>

<section class="b"><div class="wrap">
<span class="tag">Related</span><div class="rel">{rel}</div>
</div></section>

<div class="wrap"><div class="cta" id="quote">
<div><h2>Get a free site visit and quote</h2><p>Tell us about your kitchen. We'll visit, draw a layout and send an itemised quote.</p>
<div class="ctas"><a class="btn wa" href="{wa}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a><a class="btn ghost" href="mailto:narayanequipments135@gmail.com?subject={urllib.parse.quote("Enquiry: " + p["short"])}">Email us</a></div></div>
<ul><li><small>Contact person</small><a href="tel:+918356073584">Rahul Rane · +91 83560 73584</a></li><li><small>Contact person</small><a href="tel:+917900033892">Chandru · +91 79000 33892</a></li><li><small>Also call</small><a href="tel:+918976762323">+91 89767 62323</a></li><li><small>Office</small>{ADDR}</li><li><small>Factory</small>{FACTORY}</li></ul>
</div></div>
</main>
<footer><div class="wrap fg">
<div><b style="color:var(--ink)">{html.escape(NAME)}</b><p>Commercial kitchen equipment manufacturer in Mumbai, serving all of India.</p><p><a href="../products/">Full product catalogue</a></p><p>Office: {ADDR}<br>Factory: {FACTORY}<br>GSTIN 27BWDPR1886H1Z3</p></div>
{footer_links("../")}
</div></footer>
<div class="side" aria-label="Quick contact"><a class="wa" href="{wa}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{WA_SVG}</a><a class="call" href="tel:{TEL}" aria-label="Call Narayan Equipments">{CALL_SVG}</a></div>
</body>
</html>
'''

for p in P:
    d = os.path.join(SITE, p["slug"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(render(p))

# footer block for the home page
open(os.path.join(SITE, "..", "home-footer-links.html"), "w").write(footer_links(""))
print(len(P), "pages")
