#!/usr/bin/env python3
"""Builds the Zaitoon Restaurant site (look A, "Olive Grove") from data/menu.json.

Run:  python3 build.py   -> writes index.html, menu.html, about.html, gallery.html, contact.html
"""
import html
import json
import os
from urllib.parse import quote_plus

HERE = os.path.dirname(os.path.abspath(__file__))
e = html.escape
MENU = json.load(open(os.path.join(HERE, "data", "menu.json"), encoding="utf-8"))

ORDER = "https://zaitoon.foodics.online/"
TEL, TEL_SHOW = "+966543163461", "+966 54 316 3461"
MAIL = "info@zaitoonksa.com"
SOCIAL = [
    ("Instagram", "https://www.instagram.com/zaitoonksa/"),
    ("Facebook", "https://www.facebook.com/Zaitoonksa/"),
    ("Tripadvisor", "https://www.tripadvisor.com/Restaurant_Review-g298551-d26345704-Reviews-Zaitoon_Restaurant-Medina_Al_Madinah_Province.html"),
]
FONTS = ("https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&"
         "family=Noto+Kufi+Arabic:wght@500;700&family=Marcellus&display=swap")

SECTIONS = [
    # key in menu.json, anchor, label, Arabic, intro
    ("Rice Item", "rice", "Rice", "الأرز", "Biryani, mandi and kabsa, slow-cooked so every grain carries the spice."),
    ("Curries", "curries", "Curries", "الكاري", "Karahi, korma, nihari and butter dishes, cooked the Pakistani and Indian way."),
    ("BBQ", "bbq", "BBQ", "المشويات", "Tikka, seekh kabab and malai boti, grilled over real charcoal."),
    ("Burgers", "burgers", "Burgers & sides", "البرغر", "Crispy zinger, beef and chicken burgers, with fries and nuggets on the side."),
]
BRANCHES = [
    ("Taiba Commercial Center", "Shop 141, first floor, King Fahd Rd, Madinah", "Open", "Taiba Commercial Center King Fahd Road Madinah"),
    ("As Safiyyah Museum & Park", "Shop 66, third floor, Madinah", "Open", "Safiyyah Museum and Park Madinah"),
    ("Jabal Omar, Makkah", "Near the Holy Mosque, Makkah", "Coming soon", None),
]
HOURS = [("Sun to Thu", "11 am to 10:30 pm"), ("Fri and Sat", "11 am to 11 pm")]
PAGES = [("index.html", "Home"), ("menu.html", "Menu"), ("about.html", "About"), ("gallery.html", "Gallery"), ("contact.html", "Contact")]
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def dish(name):
    return next(it for it in MENU if it["name"] == name)


def maps(q):
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(q)


# ------------------------------------------------------------------ shared pieces
def card(it, j):
    photo = "" if it.get("cutout", True) else " card__plate--photo"
    return (f'<a class="card" href="{e(it["order"])}" style="--i:{j}">'
            f'<span class="card__plate{photo}"><img src="{e(it["img"])}" alt="" loading="lazy" width="400" height="400"></span>'
            f'<span class="card__name">{e(it["name"])}</span><span class="card__price">{it["price"]} SAR</span>'
            f'<span class="card__go">Order {ARROW}</span></a>')


def grid(items):
    return '<div class="grid">' + "".join(card(it, j) for j, it in enumerate(items)) + "</div>"


def items_in(key):
    return [x for x in MENU if x["section"] == key]


def nav(current):
    links = "".join(f'<li><a href="{h}"{" aria-current=page" if h == current else ""}>{n}</a></li>' for h, n in PAGES[1:])
    sheet = "".join(f'<a href="{h}">{n}</a>' for h, n in PAGES)
    return (f'<header class="nav" data-nav><a class="logo" href="index.html" aria-label="Zaitoon Restaurant, home">'
            f'<img src="assets/brand/logo-dark.png" alt="" width="1015" height="478"></a>'
            f'<ul>{links}</ul><a class="btn btn--olive" href="{ORDER}">Order online</a>'
            f'<button class="burger" type="button" data-burger aria-expanded="false" aria-controls="sheet" aria-label="Menu"><span></span></button>'
            f'<nav class="sheet" id="sheet" aria-label="Pages">{sheet}<a class="btn btn--olive" href="{ORDER}">Order online</a></nav></header>')


def footer():
    pages = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in PAGES)
    soc = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{n}</a></li>' for n, u in SOCIAL)
    hrs = "".join(f"<li>{d}: {t}</li>" for d, t in HOURS)
    return f"""<footer><div class="wrap">
 <div class="cols">
  <div><img src="assets/brand/logo-light.png" alt="Zaitoon Restaurant" width="1015" height="478" loading="lazy"><p>Pakistani, Indian and Arabic food in Madinah. Halal-certified meat, real charcoal, family portions.</p></div>
  <div><h3>Pages</h3><ul>{pages}</ul></div>
  <div><h3>Hours</h3><ul>{hrs}</ul><h3 style="margin-top:22px">Follow</h3><ul>{soc}</ul></div>
  <div><h3>Talk to us</h3><ul><li><a href="tel:{TEL}">{TEL_SHOW}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li><a href="{ORDER}">Order online</a></li></ul></div>
 </div>
 <span class="giant" lang="ar" aria-hidden="true">زيتون</span>
 <div class="fine"><span>© 2026 Zaitoon Restaurant, Madinah</span><span>Prices in Saudi riyals</span></div>
</div></footer>"""


def page(fname, title, desc, body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#f6f1e6">
<link rel="icon" href="assets/brand/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{nav(fname)}
<main id="main">
{body}
</main>
{footer()}
<script src="site.js" defer></script>
</body>
</html>
"""


def head(kicker, title, lead, plate):
    return (f'<section class="head"><img class="head__plate" src="{plate}" alt="" data-spin="0.06">'
            f'<div class="wrap"><p class="kicker" data-reveal>{kicker}</p><h1 data-split>{e(title)}</h1>'
            f'<p data-reveal style="--i:2">{lead}</p></div></section>')


def strip():
    names = [x["name"] for x in MENU if x["section"] != "Burgers"][:14]
    parts = []
    for i, n in enumerate(names):
        parts.append(f"<span>{e(n)}</span><i>✺</i>")
        if i == 6:
            parts.append('<span lang="ar">مطعم زيتون</span><i>✺</i>')
    return f'<div class="strip" aria-label="Some of our dishes"><div data-marquee>{"".join(parts)}</div></div>'


def band(title, text, plate):
    return (f'<section class="sec sec--tight"><div class="wrap"><div class="band" data-reveal>'
            f'<div><h2>{e(title)}</h2><p>{text}</p><div class="acts" style="margin:0">'
            f'<a class="btn btn--cream" href="{ORDER}">Order online {ARROW}</a></div></div>'
            f'<img class="band__plate" src="{plate}" alt="" loading="lazy" data-spin="0.05"></div></div></section>')


def branches():
    out = ""
    for i, (name, addr, state, q) in enumerate(BRANCHES):
        soon = state != "Open"
        more = f'<a class="more" href="{maps(q)}" rel="noopener" target="_blank">Get directions</a>' if q else '<span>Opening soon in Makkah.</span>'
        out += (f'<article class="branch" data-reveal style="--i:{i}"><span class="tag{" tag--soon" if soon else ""}">{state}</span>'
                f'<h3>{e(name)}</h3><p>{e(addr)}</p>{more}</article>')
    return f'<div class="branches">{out}</div>'


# ------------------------------------------------------------------ pages
def home():
    hero = dish("Chicken Biryani")
    tabs_btn = "".join(f'<button role="tab" type="button" id="t-{a}" aria-controls="p-{a}" aria-selected="{str(i == 0).lower()}" tabindex="{0 if i == 0 else -1}">{lab}</button>'
                       for i, (_, a, lab, _ar, _t) in enumerate(SECTIONS))
    panels = ""
    for i, (key, a, *_rest) in enumerate(SECTIONS):
        items = items_in(key)[:6]
        panels += (f'<div role="tabpanel" id="p-{a}" aria-labelledby="t-{a}" tabindex="0"{" hidden" if i else ""}>{grid(items)}</div>')
    favs = [("Mutton Mandi", "Tender mutton on fragrant mandi rice, made to share."),
            ("Chicken Tikka", "Marinated overnight, charred over charcoal."),
            ("Butter Chicken", "Smoky chicken in a mild, creamy tomato gravy."),
            ("Zinger Burger", "Crunchy fried chicken, cheese and fresh lettuce.")]
    fav_html = ""
    for i, (n, line) in enumerate(favs):
        it = dish(n)
        fav_html += (f'<a class="fav" href="{e(it["order"])}" data-reveal style="--i:{i}">'
                     f'<span class="fav__plate" data-drift="{(-0.04, 0.03, -0.05, 0.04)[i]}"><img src="{it["img"]}" alt="" loading="lazy" width="400" height="400">'
                     f'<b>{it["price"]}<small>SAR</small></b></span><h3>{e(n)}</h3><p>{line}</p></a>')
    body = f"""<section class="hero"><div class="hero__ar" lang="ar" aria-hidden="true">زيتون</div>
 <div class="wrap hero__grid">
  <div><p class="kicker" data-reveal>Pakistani, Indian &amp; Arabic</p>
   <h1 data-split>Biryani, mandi and charcoal BBQ in Madinah.</h1>
   <p data-reveal style="--i:2">Slow-cooked rice, grills over real charcoal and halal meat, served to families near the Holy Mosque.</p>
   <div class="acts" data-reveal style="--i:3"><a class="btn btn--olive" href="{ORDER}">Order online {ARROW}</a><a class="btn btn--line" href="menu.html">See the menu</a></div></div>
  <div class="plate" data-spin="0.08"><img src="{hero['img']}" alt="A plate of chicken biryani" width="600" height="600" fetchpriority="high"><a class="price-tag" href="{e(hero['order'])}">Chicken biryani<b>{hero['price']} SAR</b></a></div>
 </div></section>
{strip()}
<section class="sec"><div class="wrap">
 <div class="sec__top"><div><h2 data-split>House favourites</h2><p class="lead" data-reveal>The plates our guests order again and again. Tap one to order it.</p></div></div>
 <div class="favs">{fav_html}</div>
</div></section>
<section class="sec sec--tight" id="menu"><div class="wrap">
 <div class="sec__top"><div><h2 data-split>From our kitchen</h2><p class="lead" data-reveal>Pick a section. Prices in Saudi riyals.</p></div><a class="btn btn--line" href="menu.html" data-reveal>Full menu {ARROW}</a></div>
 <div class="tabs" data-tabs><div role="tablist" class="tablist" aria-label="Menu sections">{tabs_btn}</div>{panels}</div>
</div></section>
<section class="sec"><div class="wrap split">
 <div class="photo" data-drift="-0.07" data-reveal><img src="assets/photo/bbq-grill.jpg" alt="Skewers of meat and vegetables over charcoal" loading="lazy" width="1600" height="1200"></div>
 <div><h2 data-split>Real charcoal, honest cooking.</h2><p data-reveal>Marinated meat, crisp vegetables and the smoke of real charcoal. Every meat we serve is halal-certified, and our rice is cooked slowly, the way it is at home.</p>
  <div class="facts"><div data-reveal style="--i:0"><b>2 in Madinah</b>Makkah coming soon</div><div data-reveal style="--i:1"><b>Delivery</b>Around the Holy Mosque</div><div data-reveal style="--i:2"><b>Catering</b>Families and events</div></div>
  <div class="acts"><a class="btn btn--line" href="about.html" data-reveal style="--i:3">Our story {ARROW}</a></div></div>
</div></section>
<section class="sec sec--tight"><div class="wrap">
 <div class="sec__top"><div><h2 data-split>Find us</h2><p class="lead" data-reveal>Two branches in Madinah, and one on the way in Makkah.</p></div><a class="btn btn--line" href="contact.html" data-reveal>Hours and contact {ARROW}</a></div>
 {branches()}
</div></section>
{band("Hungry now? We deliver.", "Order from our online menu and we bring it to you around the Holy Mosque area, hot and fresh.", dish("Chicken Mandi")["img"])}"""
    return page("index.html", "Zaitoon Restaurant · Biryani, mandi and BBQ in Madinah",
                "Zaitoon Restaurant serves Pakistani, Indian and Arabic food in Madinah: biryani, mandi, curries and charcoal BBQ, with online ordering.", body)


def menu_page():
    chips = "".join(f'<li><a href="#{a}">{lab}</a></li>' for _, a, lab, _ar, _t in SECTIONS)
    courses = ""
    for key, a, lab, ar, intro in SECTIONS:
        courses += (f'<section class="course" id="{a}"><div class="course__top"><h2 data-split>{lab}</h2>'
                    f'<span lang="ar" data-reveal>{ar}</span><p data-reveal>{intro}</p></div>{grid(items_in(key))}</section>')
    body = (head("Our menu", "Everything we cook, in one place.",
                 "Tap any dish to order it online. All prices are in Saudi riyals.", dish("Chicken Mandi")["img"])
            + f'<nav class="chips" aria-label="Menu sections" data-spy><div class="wrap"><ul>{chips}</ul></div></nav>'
            + f'<div class="wrap">{courses}<p class="note" data-reveal>Have an allergy or need a dish made milder? Call us on <a href="tel:{TEL}">{TEL_SHOW}</a> before you order and we will help.</p></div>'
            + band("Ready to order?", "Our online menu has everything on this page, with delivery around the Holy Mosque area.", dish("Butter Chicken")["img"]))
    return page("menu.html", "Menu · Zaitoon Restaurant", "The full Zaitoon menu: rice, curries, charcoal BBQ and burgers, with prices in Saudi riyals.", body)


def about():
    body = (head("About Zaitoon", "Food from home, near the Holy Mosque.",
                 "Zaitoon brings the kitchens of Pakistan, India and Arabia to Madinah, for pilgrims, visitors and families who live here.", dish("Mutton Mandi")["img"])
            + f"""<section class="sec sec--tight"><div class="wrap split">
 <div class="photo" data-drift="-0.06" data-reveal><img src="assets/photo/mandi.jpg" alt="Chicken mandi on a bed of rice" loading="lazy" width="1600" height="1200"></div>
 <div><h2 data-split>Three kitchens, one table.</h2>
  <p data-reveal>Our menu brings together the dishes people miss most when they travel: a proper biryani, a slow nihari, a karahi cooked to order, and Arabic mandi and kabsa for the whole family.</p>
  <p data-reveal style="--i:1">We cook with halal-certified meat and fresh spices, and we grill over real charcoal for the smoky taste you can only get from fire.</p></div>
</div></section>
<section class="sec"><div class="wrap split split--flip">
 <div class="photo" data-drift="-0.06" data-reveal><img src="assets/photo/counter.jpg" alt="The Zaitoon counter and open kitchen" loading="lazy" width="1069" height="598"></div>
 <div><h2 data-split>Made for families.</h2>
  <p data-reveal>Most of our plates are made to share. Big trays of mandi, pots of curry and mixed grills fill the table, so everyone eats together.</p>
  <div class="facts"><div data-reveal style="--i:0"><b>Halal</b>Certified meat and chicken</div><div data-reveal style="--i:1"><b>Charcoal</b>For every grill</div><div data-reveal style="--i:2"><b>Catering</b>For events and groups</div></div></div>
</div></section>
<section class="sec sec--tight"><div class="wrap"><div class="sec__top"><div><h2 data-split>Where to find us</h2></div></div>{branches()}</div></section>"""
            + band("Taste it for yourself.", "Order online, or visit one of our branches in Madinah.", dish("Chicken Tikka")["img"]))
    return page("about.html", "About · Zaitoon Restaurant", "Zaitoon serves Pakistani, Indian and Arabic food in Madinah, with halal meat and charcoal grills.", body)


def gallery():
    shots = [
        ("assets/photo/bbq-grill.jpg", "Skewers over charcoal", 1600, 1200),
        ("assets/gallery/prawn-chowmein.jpg", "Prawn chowmein", 1000, 1200),
        ("assets/photo/counter.jpg", "The Zaitoon counter", 1069, 598),
        ("assets/gallery/mojito.jpg", "Mojitos", 857, 1200),
        ("assets/photo/mandi.jpg", "Chicken mandi", 1600, 1200),
        ("assets/gallery/favourites.jpg", "Biryani and chowmein", 1024, 512),
        ("assets/gallery/pizza.jpg", "Our pizzas", 1024, 512),
        ("assets/photo/beef-kabab-roll.jpg", "Beef kabab roll", 576, 362),
    ]
    tiles = "".join(f'<a href="{s}" data-shot data-alt="{e(alt)}" data-reveal style="--i:{i % 3}"><img src="{s}" alt="{e(alt)}" loading="lazy" width="{w}" height="{h}"></a>'
                    for i, (s, alt, w, h) in enumerate(shots))
    body = (head("Gallery", "A look inside our kitchen.", "Plates, posters and the grill. Tap a picture to see it bigger.", dish("Chicken Tikka")["img"])
            + f'<section class="sec sec--tight"><div class="wrap"><div class="shots">{tiles}</div></div></section>'
            + '<dialog class="lightbox" data-lightbox aria-label="Picture viewer"><figure><img src="" alt="">'
            + '<div class="bar"><figcaption></figcaption><button type="button" data-prev aria-label="Previous picture">←</button>'
            + '<button type="button" data-next aria-label="Next picture">→</button><button type="button" data-close aria-label="Close">✕</button></div></figure></dialog>'
            + band("Hungry after all that?", "Everything you see here is on our online menu.", dish("Chicken Biryani")["img"]))
    return page("gallery.html", "Gallery · Zaitoon Restaurant", "Pictures of Zaitoon Restaurant's food and kitchen in Madinah.", body)


def contact():
    hrs = "".join(f"<dt>{d}</dt><dd>{t}</dd>" for d, t in HOURS)
    soc = "".join(f'<a class="btn btn--line" href="{u}" rel="noopener" target="_blank">{n}</a>' for n, u in SOCIAL)
    faq = [
        ("Do you deliver?", "Yes, around the Holy Mosque area in Madinah. Order through our online menu."),
        ("Can I book a table?", "We don't take reservations. Just come in, and we will seat you as soon as a table is free."),
        ("Do you cater events?", f"Yes. We cater for families, groups and events. Call us on {TEL_SHOW} to plan the menu."),
        ("Is your meat halal?", "Yes. All the meat and chicken we serve is halal-certified."),
        ("What food do you serve?", "Pakistani, Indian and Arabic dishes: biryani, mandi, kabsa, curries, charcoal BBQ, burgers and more."),
    ]
    faq_html = "".join(f'<details data-reveal style="--i:{i}"><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(faq))
    body = (head("Contact", "Come hungry. We're open every day.", "Call, write, or come and see us at one of our branches.", dish("Butter Chicken")["img"])
            + f"""<section class="sec sec--tight"><div class="wrap">
 {branches()}
 <div class="info">
  <div data-reveal><h3>Opening hours</h3><dl>{hrs}</dl></div>
  <div data-reveal style="--i:1"><h3>Call or write</h3><a class="big" href="tel:{TEL}">{TEL_SHOW}</a><br><a class="big" style="font-size:1.3rem" href="mailto:{MAIL}">{MAIL}</a><div class="social">{soc}</div></div>
 </div>
</div></section>
<section class="sec"><div class="wrap"><h2 data-split>Questions we hear a lot</h2><div class="faq">{faq_html}</div></div></section>"""
            + band("Skip the queue.", "Order online and we deliver around the Holy Mosque area.", dish("Chicken Biryani")["img"]))
    return page("contact.html", "Contact · Zaitoon Restaurant", "Zaitoon Restaurant branches, opening hours, phone and email in Madinah.", body)


if __name__ == "__main__":
    for name, fn in [("index.html", home), ("menu.html", menu_page), ("about.html", about), ("gallery.html", gallery), ("contact.html", contact)]:
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
            f.write(fn())
    print("built", ", ".join(p for p, _ in PAGES))
