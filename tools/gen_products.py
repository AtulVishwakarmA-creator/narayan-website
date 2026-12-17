#!/usr/bin/env python3
"""Product catalogue from the company PDF: site/products/... plus product photos and landing-page product strips."""
import sys, os, json, html, re, shutil, urllib.parse
from PIL import Image, ImageChops
SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site"))
PDFIMG = sys.argv[2] if len(sys.argv) > 2 else None
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_pages as G   # regenerates landing pages
from catalog_data import CATS, P as PR, FEATURE

CN = {c: n for c, n, _ in CATS}
CD = {c: d for c, _, d in CATS}
BY = {p["slug"]: p for p in PR}

# ---------- photos ----------
OUT = os.path.join(SITE, "img", "products")
os.makedirs(OUT, exist_ok=True)
def make_photo(p):
    if p["img"].startswith("img:"):
        p["src"] = p["img"][4:]; p["photo"] = False; return
    ph = os.path.join(HERE, "photos", p["slug"] + ".jpg")
    if os.path.exists(ph):
        shutil.copy(ph, os.path.join(OUT, p["slug"] + ".jpg"))
        p["src"] = "products/" + p["slug"] + ".jpg"; p["photo"] = True; return
    if not PDFIMG:
        print("WARNING: no photo for", p["slug"], "- add tools/photos/" + p["slug"] + ".jpg"); p["src"] = "hero.jpg"; p["photo"] = False; return
    pg, n = p["img"].split("-")
    src = Image.open(os.path.join(PDFIMG, f"img-{pg}-{n}.png")).convert("RGB")
    mask = os.path.join(PDFIMG, f"img-{pg}-{int(n)+1:03d}.png")
    if os.path.exists(mask):
        m = Image.open(mask)
        if m.mode == "L" and m.size == src.size:
            bg = Image.new("RGB", src.size, "white"); bg.paste(src, (0, 0), m); src = bg
    # trim white border
    diff = ImageChops.difference(src, Image.new("RGB", src.size, "white")).convert("L").point(lambda v: 255 if v > 18 else 0)
    box = diff.getbbox()
    if box: src = src.crop(box)
    W, H = 800, 600
    s = min((W * .84) / src.width, (H * .84) / src.height)
    im = src.resize((max(1, round(src.width * s)), max(1, round(src.height * s))), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H), "white")
    canvas.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
    canvas.save(os.path.join(OUT, p["slug"] + ".jpg"), quality=84, optimize=True, progressive=True)
    p["src"] = "products/" + p["slug"] + ".jpg"; p["photo"] = True
for p in PR: make_photo(p)

def wa_link(name): return f"https://wa.me/{G.WA}?text=" + urllib.parse.quote(f"Hi Narayan Equipments, I'd like a quote for: {name}.")
def origin(p): return "Made in our Mumbai workshop" if p["fab"] else "Supplied & installed"

def head(title, desc, depth, ld, img, path):
    up = "../" * depth
    return f'''<!DOCTYPE html>
<html lang="en-IN" data-look="steel">
<head>
<meta charset="utf-8">
<script>try{{var t=new URLSearchParams(location.search).get("theme");document.documentElement.dataset.look=t||"steel"}}catch(e){{}}</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta property="og:type" content="website"><meta property="og:locale" content="en_IN"><meta property="og:site_name" content="Narayan Equipments">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{G.abs_url("/img/" + img)}"><meta property="og:url" content="{G.abs_url(path)}">
<link rel="canonical" href="{G.abs_url(path)}">
<meta name="theme-color" content="#f2f4f7">
<link rel="icon" type="image/png" href="{up}img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700&family=Bodoni+Moda:ital,opsz,wght@1,6..96,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/page.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{up}"><img src="{up}img/logo-mark.png" alt="Narayan Equipments logo" width="42" height="42"><span>Narayan Equipments<small>Equipment &amp; Design Zone</small></span></a>
<nav aria-label="Main"><a href="{up}products/">Products</a><a href="{up}#services">Services</a><a href="{up}#projects">Projects</a><a href="{up}#story">About us</a><a href="{up}#contact">Contact</a><a class="q" href="#quote">Get a quote</a></nav>
</div></header>
'''

def tail(depth, wa):
    up = "../" * depth
    return f'''<div class="wrap"><div class="cta" id="quote">
<div><h2>Get a free site visit and quote</h2><p>Send us the products and sizes you need, or ask us to visit and plan the whole kitchen.</p>
<div class="ctas"><a class="btn wa" href="{wa}" target="_blank" rel="noopener">{G.WA_SVG}WhatsApp us</a><a class="btn ghost" href="mailto:narayanequipments135@gmail.com">Email us</a></div></div>
<ul><li><small>Contact person</small><a href="tel:+918356073584">Rahul Rane · +91 83560 73584</a></li><li><small>Contact person</small><a href="tel:+917900033892">Chandru · +91 79000 33892</a></li><li><small>Also call</small><a href="tel:+918976762323">+91 89767 62323</a></li><li><small>Office</small>{G.ADDR}</li><li><small>Factory</small>{G.FACTORY}</li></ul>
</div></div>
</main>
<footer><div class="wrap fg">
<div><b style="color:var(--ink)">{html.escape(G.NAME)}</b><p>Commercial kitchen equipment manufacturer in Mumbai, serving all of India.</p><p><a href="{up}products/">Full product catalogue</a></p><p>Office: {G.ADDR}<br>Factory: {G.FACTORY}<br>GSTIN 27BWDPR1886H1Z3</p></div>
{G.footer_links(up)}
</div></footer>
<div class="side" aria-label="Quick contact"><a class="wa" href="{wa}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{G.WA_SVG}</a><a class="call" href="tel:{G.TEL}" aria-label="Call Narayan Equipments">{G.CALL_SVG}</a></div>
'''

def keyspec(p):
    if p["specs"]: return p["specs"][0][0] + ": " + p["specs"][0][1]
    h, rows = p["variants"]; return f"{len(rows)} models available"

def card(p, up):
    cls = "ph w" if p["photo"] else "ph"
    return f'''<article class="pc" data-c="{p["cat"]}"><div class="{cls}"><img src="{up}img/{p["src"]}" alt="{html.escape(p["name"])}" loading="lazy" width="800" height="600"><b>{CN[p["cat"]]}</b></div>
<div class="bd"><h3><a href="{up}products/{p["slug"]}/">{html.escape(p["name"])}</a></h3><p>{html.escape(p["short"])}</p><ul><li>{html.escape(keyspec(p))}</li><li>{origin(p)}</li></ul>
<div class="act"><a class="btn wa" href="{wa_link(p["name"])}" target="_blank" rel="noopener">Enquire</a><a class="btn ghost" href="{up}products/{p["slug"]}/">Details</a></div></div></article>'''

# ---------- catalogue ----------
def catalogue():
    counts = {c: sum(1 for p in PR if p["cat"] == c) for c, _, _ in CATS}
    btns = f'<button type="button" data-f="all" aria-pressed="true">All products <span>{len(PR)}</span></button>' + "".join(
        f'<button type="button" data-f="{c}" aria-pressed="false">{n} <span>{counts[c]}</span></button>' for c, n, _ in CATS)
    sections = "".join(
        f'<section class="cg" data-c="{c}" id="{c}"><div class="cgh"><h2>{n}</h2><p>{d}</p></div><div class="grid">{"".join(card(p, "../") for p in PR if p["cat"] == c)}</div></section>'
        for c, n, d in CATS)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": "Commercial kitchen equipment catalogue", "description": "Commercial kitchen equipment from Narayan Equipments, Mumbai."},
        {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p["name"], "url": G.abs_url(f'/products/{p["slug"]}/')} for i, p in enumerate(PR)]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": G.abs_url("/")}, {"@type": "ListItem", "position": 2, "name": "Products", "item": G.abs_url("/products/")}]}]}
    out = head("Commercial Kitchen Equipment Catalogue | Narayan Equipments, Mumbai",
               f"Browse {len(PR)} commercial kitchen products: burner ranges, bain-maries, chapati puffers, work tables, sinks, trolleys, pizza ovens, fryers, bakery ovens, refrigerators, freezers and more. Mumbai, delivered across India.", 1, ld, "products/four-burner-range.jpg", "/products/")
    out += f'''<main><div class="wrap hero">
<ol class="crumbs"><li><a href="../">Home</a></li><li aria-current="page">Products</li></ol>
<div class="hgrid"><div><span class="eyebrow"><i></i>Product catalogue</span><h1>Commercial kitchen <em class="s">equipment</em></h1></div>
<div><p class="lead">{len(PR)} products for restaurants, hotels, canteens, bakeries and fast-food outlets. Stainless-steel equipment is made to size in our Mumbai workshop. Tap <b>Enquire</b> to ask for a quote on WhatsApp.</p></div></div>
<div class="cat"><nav class="catnav" aria-label="Product categories"><h2>Categories</h2>{btns}</nav>
<div id="cats">{sections}</div></div>
<p class="note2">Dimensions are in inches. Stainless-steel items can be made to custom sizes. Specifications of supplied equipment may vary by model and availability; we confirm them with your quote.</p>
</div>
'''
    out += tail(1, f"https://wa.me/{G.WA}?text=" + urllib.parse.quote("Hi Narayan Equipments, I'd like a quote for kitchen equipment."))
    out += '''<script>
const bs=[...document.querySelectorAll('.catnav button')],cs=[...document.querySelectorAll('#cats .cg')];
function f(k,scroll){bs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===k));cs.forEach(c=>c.hidden=!(k==='all'||c.dataset.c===k));history.replaceState(null,'',k==='all'?location.pathname:'#'+k);if(scroll)document.getElementById('cats').scrollIntoView({behavior:'smooth',block:'start'})}
bs.forEach(b=>b.addEventListener('click',()=>f(b.dataset.f,innerWidth<860)));
const h=location.hash.slice(1);if(bs.some(b=>b.dataset.f===h))f(h,false);
</script>
</body>
</html>
'''
    d = os.path.join(SITE, "products")
    if os.path.isdir(d): shutil.rmtree(d)
    os.makedirs(d)
    open(os.path.join(d, "index.html"), "w").write(out)

# ---------- product pages ----------
def product(p):
    wa = wa_link(p["name"])
    kw = f' ({p["kw"]})' if p["kw"] else ""
    title = f'{p["name"]}{" Manufacturer" if p["fab"] else ""} in Mumbai | Narayan Equipments'
    desc = f'{p["name"]}{kw}: {p["short"]} {"Made in stainless steel in our Mumbai workshop" if p["fab"] else "Supplied and installed by Narayan Equipments, Mumbai"}, delivered across India. Get a quote on WhatsApp.'
    about = ("Fabricated in stainless steel in our own workshop in Saki Naka, Andheri East, Mumbai. Standard sizes are listed below; we can also build it to the size of your kitchen."
             if p["fab"] else
             "Supplied, installed and serviced by Narayan Equipments as part of your kitchen. We help you choose the right model and confirm specifications with your quote.")
    rows = list(p["specs"])
    spec = "".join(f"<tr><th>{html.escape(a)}</th><td>{html.escape(b)}</td></tr>" for a, b in rows)
    var = ""
    if p["variants"]:
        h, vr = p["variants"]
        var = '<h2 class="vh">Models &amp; sizes</h2><div class="vt"><table class="spec var"><thead><tr>' + "".join(f"<th>{html.escape(x)}</th>" for x in h) + "</tr></thead><tbody>" + \
              "".join("<tr>" + "".join(f"<td>{html.escape(x)}</td>" for x in r) + "</tr>" for r in vr) + "</tbody></table></div>"
    base = [("Category", CN[p["cat"]]), ("Material", "Stainless steel" if p["fab"] or p["cat"] in ("restaurant",) else "As per model"),
            ("Made / supplied", "Made in our Mumbai workshop" if p["fab"] else "Supplied & installed"),
            ("Delivery", "Mumbai and across India")]
    if p["cat"] in ("refrigeration", "fastfood", "bakery", "utility") or not p["fab"]:
        base = [b for b in base if b[0] != "Material"]
    basehtml = "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in base)
    props = [{"@type": "PropertyValue", "name": a, "value": b} for a, b in rows]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "name": p["name"], "description": p["short"], "image": f'../../img/{p["src"]}', "category": CN[p["cat"]],
         "brand": {"@type": "Brand", "name": "Narayan Equipments"},
         **({"manufacturer": {"@type": "Organization", "name": G.NAME}} if p["fab"] else {}),
         **({"additionalProperty": props} if props else {})},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": G.abs_url("/")},
            {"@type": "ListItem", "position": 2, "name": "Products", "item": G.abs_url("/products/")},
            {"@type": "ListItem", "position": 3, "name": p["name"], "item": G.abs_url(f'/products/{p["slug"]}/')}]}]}
    rel = [q for q in PR if q["cat"] == p["cat"] and q is not p][:4]
    cls = "pimg w" if p["photo"] else "pimg"
    out = head(title, desc, 2, ld, p["src"], f"/products/{p['slug']}/")
    out += f'''<main><div class="wrap hero">
<ol class="crumbs"><li><a href="../../">Home</a></li><li><a href="../">Products</a></li><li><a href="../#{p["cat"]}">{CN[p["cat"]]}</a></li><li aria-current="page">{html.escape(p["name"])}</li></ol>
<div class="pd">
<div class="{cls}"><img src="../../img/{p["src"]}" alt="{html.escape(p["name"])}" width="800" height="600" fetchpriority="high"></div>
<div><span class="eyebrow"><i></i>{CN[p["cat"]]}</span><h1>{html.escape(p["name"])}</h1><p class="lead">{html.escape(p["short"])} {about}</p>
<div class="ctas"><a class="btn wa" href="{wa}" target="_blank" rel="noopener">{G.WA_SVG}Enquire on WhatsApp</a><a class="btn ink" href="tel:{G.TEL}">{G.CALL_SVG}Call {G.PHONE}</a></div>
<table class="spec">{spec}{basehtml}</table>
{var}
<p class="note2">Dimensions are in inches. Share your sizes or kitchen drawing and we'll confirm the exact specification and price.</p>
</div></div>
</div>
<section class="b"><div class="wrap">
<div class="sh"><div><span class="tag">More in {CN[p["cat"]]}</span><h2>Related products</h2></div><p class="lead"><a href="../#{p["cat"]}">See all {CN[p["cat"]].lower()} →</a></p></div>
<div class="grid g4">{"".join(card(q, "../../") for q in rel)}</div>
</div></section>
'''
    out += tail(2, wa) + "</body>\n</html>\n"
    d = os.path.join(SITE, "products", p["slug"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(out)

catalogue()
for p in PR: product(p)

# ---------- featured products on landing pages ----------
for slug, items in FEATURE.items():
    f = os.path.join(SITE, slug, "index.html"); s = open(f).read()
    block = ('<section class="b"><div class="wrap"><div class="sh"><div><span class="tag">From our catalogue</span><h2>Popular products</h2></div>'
             '<p class="lead"><a href="../products/">Browse all products →</a></p></div><div class="grid g3">' +
             "".join(card(BY[x], "../") for x in items) + '</div></div></section>\n\n')
    marker = '<section class="b"><div class="wrap prose">'
    assert marker in s, slug
    s = s.replace(marker, block + marker, 1)
    open(f, "w").write(s)

# ---------- sitemap.xml ----------
import datetime
pages = []
for root, dirs, files in os.walk(SITE):
    if "index.html" in files:
        rel = os.path.relpath(root, SITE).replace(os.sep, "/")
        pages.append("/" if rel == "." else "/" + rel + "/")
pages.sort(key=lambda u: (u != "/", u.count("/"), u))
today = datetime.date.today().isoformat()
def pri(u): return "1.0" if u == "/" else "0.9" if u == "/products/" else "0.6" if u.startswith("/products/") else "0.8"
xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
xml += [f"  <url><loc>{G.abs_url(u)}</loc><lastmod>{today}</lastmod><priority>{pri(u)}</priority></url>" for u in pages]
xml.append("</urlset>")
open(os.path.join(SITE, "sitemap.xml"), "w").write("\n".join(xml) + "\n")
print(len(pages), "pages in sitemap.xml")

print(len(PR), "products,", sum(1 for p in PR if p["photo"]), "with catalogue photos")
