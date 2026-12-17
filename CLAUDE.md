# Narayan Equipments — website & marketing

Brief for any agent working in this repository. Read it fully before changing anything.

## The business
- **Name:** Narayan Equipments (letterhead: "Narayan Equipment & Design Zone")
- **What:** commercial kitchen equipment manufacturer, Mumbai. Design, stainless-steel fabrication, supply, installation and service for hotels, restaurants, hospitals, colleges/hostels, canteens, cloud kitchens and airports. Serves **Pan India**.
- **Address:** 2/9 Amar Bahadur Singh Compound, JVLR Road, Jogeshwari East, Mumbai 400060 (the PDF catalogue says "Caves Road, Pratap Nagar" — unconfirmed, do not change without the owner).
- **Factory / workshop:** Barnad Market, A.G. Link Road, near RR Steel, Saki Naka, Andheri East, Mumbai 400072 (from the owner, Dec 2026). Owner: "office in Jogeshwari East, workshop in Sakinaka".
- **GSTIN:** 27BWDPR1886H1Z3
- **Contacts:** Rahul Rane +91 83560 73584 (main number, WhatsApp, all Call buttons) · Chandru +91 79000 33892 · also +91 89767 62323
- **Email:** narayanequipments135@gmail.com · **Instagram:** instagram.com/narayanequipments2323_
- **Domain:** https://narayanequipments.com (bought at Spaceship; main address without www).
- **Hosting:** WordPress on narayanequipments.com runs the custom theme "Narayan Equipments". It downloads this
  repository's `site/` folder from GitHub (repo must stay **public**) every hour and serves it as-is. So anything
  pushed to `main` goes live within an hour. An admin can force it at https://narayanequipments.com/?narayan_sync=1
  (also a "Refresh now" button on the WordPress Dashboard). WordPress posts/pages are NOT used for the website.

## Rules from the owner
- Cold outreach is **email only**. Never include the recipient's company name in the deck or emails.
- Never claim products or projects that aren't real. Bought-in machines say "Supplied & installed"; only stainless-steel fabrication says "Made in our Mumbai workshop".
- Areas: say "Pan India" — no long city lists in the footer.
- Keep the site short; the owner removed the Kitchen Planner for length.
- Design is **Option 2 "Steel & Navy"** (chosen by owner). Do not switch designs unasked.

## Repository layout
```
site/            The live website (WordPress theme serves this folder from GitHub). 89 pages.
  index.html     Homepage — HAND-EDITED, not generated. Inline CSS/JS.
  assets/page.css  Shared stylesheet for every other page.
  products/…     GENERATED catalogue + 75 product pages.
  *-equipment/, commercial-*/, kitchen-*/  GENERATED SEO landing pages (12).
  img/           Images. img/products/ is GENERATED from tools/photos/.
  robots.txt, llms.txt  (llms.txt = fact sheet for AI assistants)
tools/
  catalog_data.py  THE product list: categories, 75 products, specs, sizes, `fab` flag.
  gen_pages.py     The 12 landing pages (content, FAQs, nav, footer, JSON-LD).
  gen_products.py  Catalogue + product pages + photos; also runs gen_pages.
  photos/<slug>.jpg  Product photos (studio finish, 1200x900).
  studio.py        Gives a raw photo the studio look: python3 tools/studio.py in.png out.jpg
  themes.css       Design-theme tokens (already merged into the site).
deck/project/    Cold-email company profile deck (slides/*.html, deck.css, deck.json).
linkedin/        LinkedIn kit: setup guide + banner, logo, cover images.
```

## How to make changes
- **Rebuild generated pages** (after editing anything in tools/):
  `python3 tools/gen_products.py` — needs Pillow (`pip install pillow`). Writes into site/.
  Never hand-edit generated pages; edit the generator and rebuild.
- **Add a product:** add an entry to `P` in tools/catalog_data.py (copy a neighbour), put its photo at
  `tools/photos/<slug>.jpg` (run studio.py on a raw photo first), rebuild.
- **Contact/address changes:** update site/index.html (several places: JSON-LD, contact section, FAQ,
  footer, quote form text), tools/gen_pages.py constants, site/llms.txt, deck/project/slides/next.html,
  and linkedin/linkedin-setup.md. grep the old value to find every spot.
- **Theme:** the `<html>` attribute is `data-look="steel"` (NOT data-theme — the claude.ai preview
  overwrites data-theme). Colour tokens: --bg --ink --mute --panel --panel2 --line --brand --acc --cit.

## SEO / AEO / GEO
- Every page has a title, meta description, JSON-LD (LocalBusiness, FAQPage, Product, Breadcrumb…).
- Domain is built in: gen_pages.py defaults DOMAIN to https://narayanequipments.com, so every generated page gets a
  canonical tag, og:url and absolute og:image, and gen_products.py rewrites site/sitemap.xml from every index.html
  under site/ (new guides are picked up automatically on rebuild). New hand-written pages (homepage, guides) need
  their own canonical/og:url with the full https://narayanequipments.com/... address. Rebuild after adding pages.
- Blog/guide posts help ranking: answer one real buyer question each, link to relevant products,
  mention Mumbai/Pan India naturally, no keyword stuffing.

## Before you finish
- Rebuild, then check pages at 390px and 1440px wide: no sideways scroll, no console errors.
- The site uses relative links ending in `/` (the WordPress theme serves them).
