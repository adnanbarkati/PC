#!/usr/bin/env python3
"""Builds the Sigdi website from data/menu.json.

Edit data/menu.json (dishes, prices, Arabic names) or the FACTS below,
then run:  python3 build.py
Every page is written next to this file. Old page names are kept so
existing links to sigdimadinah.com keep working.
"""
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

FACTS = {
    "name": "Sigdi",
    "address": "3rd Floor, As Safiyyah Museum & Park, Madinah 42311, Saudi Arabia",
    "address_short": "3rd floor, As Safiyyah Museum & Park",
    "hours": "Daily, 12 noon to 1 am",
    "phone_display": "+966 50 838 1469",
    "phone_tel": "+966508381469",
    "email": "sigdiksa@gmail.com",
    "instagram": "https://www.instagram.com/sigdimadinah/",
    "map": "https://www.google.com/maps/search/?api=1&query=Sigdi+Restaurant+As+Safiyyah+Museum+%26+Park+Madinah",
    "founder": "Kumail Sayed",
}

# Menu pages, in nav order. "file" keeps the old site's page names.
MENUS = [
    {"key": "Mughlai-Cuisine.html", "file": "Mughlai-Cuisine.html", "title": "Indian cuisine", "short": "Indian",
     "line": "Mughlai cooking from the tandoor and the handi: kebabs, curries, biryani and breads.",
     "lead": "assets/menu/mughlai/Mutton-Seekh-Kabab.jpg"},
    {"key": "Chinese-Cuisine.html", "file": "Chinese-Cuisine.html", "title": "Chinese cuisine", "short": "Chinese",
     "line": "Indo-Chinese from the wok: soups, crisp starters, gravies, rice and noodles.",
     "lead": "assets/menu/chinese/Apple-Chicken.jpg"},
    {"key": "Tawa-Dishes.html", "file": "Tawa-Dishes.html", "title": "Tawa dishes", "short": "Tawa",
     "line": "Off the flat iron griddle: rolls, baida roti and tawa masala mains.",
     "lead": "assets/menu/tawa/Katakat.jpg"},
    {"key": "kids-menu.html", "file": "kids-menu.html", "title": "Kids menu", "short": "Kids",
     "line": "Mild, small plates for younger guests.",
     "lead": None},
    {"key": "Desserts-Juices-Beverages.html", "file": "Desserts-Juices-Beverages.html", "title": "Desserts, juices and drinks", "short": "Desserts and drinks",
     "line": "Firni, gulab jamun, fresh juices, lassi, mojitos, chai and coffee.",
     "lead": "assets/menu/desserts/Gulab-Jamun.jpg"},
]

PAGES_NAV = [("Dinning-Menu.html", "Menu"), ("about.html", "About"), ("gallery.html", "Gallery"), ("contact-us.html", "Visit")]

e = html.escape


def price(p):
    p = re.sub(r"\b0(\d)\b", r"\1", p.strip())
    return p


def variants(name, p):
    """'Fried Rice - Chicken / Prawns / Mix' + 'Chicken - 38 / Prawns - 44 / Mix - 45'
    -> ('Fried Rice', [('Chicken','38'), ...]); otherwise (name, None)."""
    pairs = re.findall(r"([A-Za-z][A-Za-z ]*?)\s*-\s*(\d+(?:\.\d+)?)", p)
    if len(pairs) < 2 or " - " not in name:
        return name, None
    return name.split(" - ")[0].strip(), [(a.strip(), price(b)) for a, b in pairs]


def img_ok(path):
    return bool(path) and path.startswith("assets/menu/") and os.path.exists(os.path.join(HERE, path))


def load_menu():
    data = json.load(open(os.path.join(HERE, "data", "menu.json"), encoding="utf-8"))
    return data


def find(menu, img_tail):
    for page in menu.values():
        for sec in page:
            for it in sec["items"]:
                if it.get("img") and it["img"].endswith(img_tail):
                    return it
    raise KeyError(img_tail)



# ---------------------------------------------------------------- shared chrome

FONTS = "https://fonts.googleapis.com/css2?family=Forum&family=DM+Sans:ital,wght@0,400;0,500;0,600;1,400&family=Noto+Naskh+Arabic:wght@400;500;600&display=swap"


def head(title, desc, page):
    return f"""<!DOCTYPE html>
<html lang="en" data-page="{page}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0d0a08">
<link rel="icon" href="assets/brand/sigdi-icon.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<script>document.documentElement.classList.add('js');</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="curtain" aria-hidden="true"><img src="assets/brand/sigdi-logo.png" width="238" height="150" alt=""></div>
"""


def nav(current):
    links = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a></li>'
        for href, label in PAGES_NAV
    )
    big = "".join(
        f'<li style="--i:{i}"><a href="{href}">{label}</a></li>' for i, (href, label) in enumerate(PAGES_NAV)
    )
    return f"""<header class="nav" data-nav>
  <a class="nav__mark" href="index.html" aria-label="Sigdi, home"><img src="assets/brand/sigdi-logo.png" width="238" height="150" alt="Sigdi"></a>
  <nav aria-label="Main"><ul class="nav__links">{links}</ul></nav>
  <a class="btn btn--ember nav__book" href="tel:{FACTS['phone_tel']}" data-magnetic><span>Book a table</span></a>
  <button class="nav__burger" type="button" aria-expanded="false" aria-controls="overlay" data-burger><span></span><span></span><span class="sr">Open the menu</span></button>
</header>
<div class="overlay" id="overlay" data-overlay hidden>
  <ul class="overlay__links">{big}</ul>
  <div class="overlay__foot">
    <a class="btn btn--ember" href="tel:{FACTS['phone_tel']}">Call {FACTS['phone_display']}</a>
    <p>{FACTS['hours']}</p>
  </div>
</div>
"""


def footer():
    return f"""<footer class="footer">
  <div class="wrap">
    <div class="footer__cta" data-reveal>
      <p class="kicker">Tables every day, 12 noon to 1 am</p>
      <a class="footer__call" href="tel:{FACTS['phone_tel']}" data-magnetic><span>{FACTS['phone_display']}</span></a>
    </div>
    <div class="footer__grid">
      <blockquote class="footer__quote" data-reveal>
        <p>“Our personalised service ensures that you feel like a part of the family. Your home away from home.”</p>
        <cite>{FACTS['founder']}, founder</cite>
      </blockquote>
      <ul class="footer__links" data-reveal>
        <li><a href="Dinning-Menu.html">Menu</a></li>
        <li><a href="about.html">About</a></li>
        <li><a href="gallery.html">Gallery</a></li>
        <li><a href="contact-us.html">Visit</a></li>
      </ul>
      <ul class="footer__links" data-reveal>
        <li><a href="{FACTS['instagram']}">Instagram</a></li>
        <li><a href="mailto:{FACTS['email']}">{FACTS['email']}</a></li>
        <li><a href="{FACTS['map']}">Directions</a></li>
      </ul>
      <div class="footer__halal" data-reveal>
        <img src="assets/brand/Halal-logo.png" width="72" height="72" alt="Halal">
        <p>Halal meat and chicken, locally slaughtered.<br><span lang="ar" dir="rtl">لحم ودجاج حلال مذبوح محلياً</span></p>
      </div>
    </div>
    <p class="footer__word" aria-hidden="true">Sigdi</p>
    <p class="footer__legal">© 2026 Sigdi Restaurant, Madinah. {e(FACTS['address'])}.</p>
  </div>
</footer>
"""


def tail():
    return footer() + '<div class="peek" aria-hidden="true"><img alt=""></div>\n<script src="site.js" defer></script>\n</body>\n</html>\n'


def banner(title, lead, img=None, crumb=None, extra=""):
    bg = (f'<div class="banner__bg" aria-hidden="true"><img src="{img}" alt="" fetchpriority="high"></div>' if img else "")
    cr = f'<p class="kicker" data-rise>{crumb}</p>' if crumb else ""
    return f"""  <section class="banner{' banner--photo' if img else ''}" aria-labelledby="t">
    {bg}
    <div class="wrap banner__in">
      {cr}
      <h1 id="t" data-split>{e(title)}</h1>
      <p class="lead" data-rise>{lead}</p>
      {extra}
    </div>
  </section>"""


def card(item, i=0):
    return (f'<figure class="card" data-reveal style="--i:{i}">'
            f'<div class="card__img"><img src="{item["img"]}" width="1600" height="1066" alt="{e(item["name"])}" loading="lazy"></div>'
            f'<figcaption><span class="card__name">{e(item["name"])}</span>'
            f'<span class="card__price">SAR {e(price(item["price"][0]))}</span>'
            f'<span class="card__ar" lang="ar" dir="rtl">{e(item["name_ar"])}</span></figcaption></figure>')


# ---------------------------------------------------------------- pages

def page_home(menu):
    kebab = find(menu, "mughlai/Mutton-Seekh-Kabab.jpg")
    names = []
    for page in menu.values():
        for sec in page:
            for it in sec["items"]:
                if img_ok(it.get("img")) and len(names) < 18 and not re.search(r"[A-Za-z]", it["name_ar"] or "x"):
                    names.append(it)
    ribbon = "".join(f'<span>{e(variants(it["name"], it["price"][0])[0])}</span><i>✦</i><span lang="ar" dir="rtl">{e(it["name_ar"].split(" - ")[0])}</span><i>✦</i>' for it in names[::2])

    kitchens = [
        ("Indian", "Mughlai-Cuisine.html", "From the tandoor and the handi", "mughlai/Jhinga-Biryani.jpg"),
        ("Chinese", "Chinese-Cuisine.html", "Indo-Chinese, from the wok", "chinese/Hakka-Noodles.jpg"),
        ("Tawa", "Tawa-Dishes.html", "Off the flat iron griddle", "tawa/Katakat.jpg"),
    ]
    kit = "".join(f"""
      <a class="kitchen" href="{href}" data-reveal style="--i:{i}">
        <img src="{find(menu, img)['img']}" alt="" loading="lazy">
        <span class="kitchen__no">{name}</span>
        <span class="kitchen__line">{line}</span>
        <span class="kitchen__go">Open the {name.lower()} menu <b aria-hidden="true">→</b></span>
      </a>""" for i, (name, href, line, img) in enumerate(kitchens))

    rail_picks = ["mughlai/Mutton-Seekh-Kabab.jpg", "mughlai/Jhinga-Biryani.jpg", "mughlai/Murgh-Tikka-Masala.jpg",
                  "chinese/Apple-Chicken.jpg", "mughlai/Murgh-Malai-Tikka.jpg", "chinese/Teriyaki-Prawns.jpg",
                  "tawa/Mutton-Kheema-Baida-Roti.jpg", "tawa/Jhinga-Tawase.jpg", "desserts/Gulab-Jamun.jpg"]
    rail = "".join(card(find(menu, p), i) for i, p in enumerate(rail_picks))

    body = f"""{nav('index.html')}
<main id="main">
  <section class="hero" aria-labelledby="hero-title" data-hero>
    <div class="hero__bg" aria-hidden="true"><img src="{kebab['img']}" alt="" fetchpriority="high"></div>
    <canvas class="hero__sparks" aria-hidden="true" data-sparks></canvas>
    <div class="wrap hero__in">
      <p class="kicker" data-rise>As Safiyyah Museum &amp; Park, Madinah</p>
      <h1 id="hero-title" data-split>The royal kitchen, over charcoal.</h1>
      <p class="lead" data-rise>Mughlai and Indo-Chinese cooking. Kebabs off the coals, biryani sealed in the handi, noodles tossed in the wok.</p>
      <div class="actions" data-rise>
        <a class="btn btn--ember" href="tel:{FACTS['phone_tel']}" data-magnetic><span>Book a table</span></a>
        <a class="btn btn--ghost" href="Dinning-Menu.html" data-magnetic><span>See the menu</span></a>
      </div>
    </div>
    <p class="hero__tag" data-rise><span>Mutton seekh kebab</span><b>SAR {price(kebab['price'][0])}</b></p>
  </section>

  <div class="ribbon" aria-hidden="true"><div class="ribbon__track" data-ribbon>{ribbon}</div></div>

  <section class="statement" aria-label="About Sigdi">
    <div class="wrap">
      <p class="kicker" data-reveal>Sigdi means the coal stove</p>
      <p class="statement__text" data-scrub>Sigdi carries the legacy of the royal kitchen. Recipes passed down from one generation to the next, spices toasted whole, biryani cooked slow in the dum pukht style, and every kebab finished over live coals.</p>
    </div>
  </section>

  <section class="kitchens" aria-labelledby="k-title">
    <div class="wrap">
      <div class="sechead"><p class="kicker" data-reveal>Three kitchens</p><h2 id="k-title" data-split>One table, three fires.</h2></div>
      <div class="kitchens__row">{kit}</div>
    </div>
  </section>

  <section class="rail" aria-labelledby="r-title" data-rail>
    <div class="rail__sticky">
      <div class="wrap rail__head">
        <p class="kicker">From the menu</p>
        <h2 id="r-title">Nine plates to start with</h2>
        <a class="link" href="Dinning-Menu.html">See all five menus</a>
      </div>
      <div class="rail__track" data-rail-track>{rail}</div>
      <div class="rail__bar" aria-hidden="true"><span data-rail-bar></span></div>
    </div>
  </section>

  <section class="halal" aria-labelledby="halal-title">
    <div class="wrap halal__in">
      <img class="halal__seal" src="assets/brand/Halal-logo.png" width="120" height="120" alt="" data-reveal>
      <h2 id="halal-title" data-split>100% halal. Meat and chicken slaughtered locally.</h2>
      <p class="halal__ar" lang="ar" dir="rtl" data-reveal>نقدم لحومًا ودجاجًا حلالاً ومذبوحة محلياً.</p>
    </div>
  </section>

  <section class="room" aria-labelledby="room-title">
    <div class="wrap room__grid">
      <div class="room__text">
        <p class="kicker" data-reveal>Third floor, above the park</p>
        <h2 id="room-title" data-split>A dining room for the whole family.</h2>
        <p class="lead" data-reveal>Wooden tables under carved screens, a view over the museum atrium, and tables for groups.</p>
        <a class="btn btn--ghost" href="{FACTS['map']}" data-magnetic data-reveal><span>Get directions</span></a>
      </div>
      <figure class="room__a" data-speed="-0.08"><div class="frame" data-reveal><img src="assets/venue/image-1.jpg" width="570" height="570" alt="Sigdi's dining room looking over the atrium" loading="lazy"></div></figure>
      <figure class="room__b" data-speed="0.1"><div class="frame" data-reveal><img src="assets/venue/about-image-2.jpg" width="350" height="550" alt="Wooden tables under a carved screen" loading="lazy"></div></figure>
    </div>
  </section>
</main>
"""
    return head("Sigdi, Mughlai and Indo-Chinese restaurant in Madinah",
                "Sigdi serves Mughlai Indian and Indo-Chinese food on the 3rd floor of As Safiyyah Museum & Park, Madinah. Open daily, 12 noon to 1 am.", "home") + body + tail()


def page_menu_index(menu):
    rows = ""
    for i, m in enumerate(MENUS):
        secs = menu[m["key"]]
        n = sum(len(s["items"]) for s in secs)
        peek = f' data-peek="{m["lead"]}"' if m["lead"] else ""
        thumb = f'<img class="mlist__thumb" src="{m["lead"]}" alt="" loading="lazy">' if m["lead"] else ""
        rows += f"""
      <li data-reveal style="--i:{i}"><a class="mlist__row" href="{m['file']}"{peek}>
        <span class="mlist__name">{e(m['title'])}</span>
        <span class="mlist__line">{e(m['line'])}</span>
        <span class="mlist__n">{n} dishes <b aria-hidden="true">→</b></span>{thumb}
      </a></li>"""
    body = f"""{nav('Dinning-Menu.html')}
<main id="main">
{banner("The menu", "Five menus, every dish in English and Arabic. Prices in Saudi riyals.", find(menu, "mughlai/Murgh-Malai-Tikka.jpg")["img"], "Sigdi, Madinah")}
  <section class="mlist">
    <div class="wrap"><ul>{rows}
    </ul></div>
  </section>
</main>
"""
    return head("Menu, Sigdi Madinah", "Sigdi's menus: Indian (Mughlai), Indo-Chinese, tawa dishes, kids, desserts and drinks, with prices in SAR.", "menus") + body + tail()


def page_menu(menu, m):
    secs = menu[m["key"]]
    tabs = "".join(f'<li><a href="#s{i}">{e(s["section"])}</a></li>' for i, s in enumerate(secs))
    out = ""
    for i, s in enumerate(secs):
        rows = ""
        for j, it in enumerate(s["items"]):
            base, var = variants(it["name"], it["price"][0])
            ar = it["name_ar"].split(" - ")[0].strip() if var else it["name_ar"]
            note = ""
            if re.fullmatch(r"[ -~]+", ar or ""):
                labels, cuts = [x.strip() for x in ar.split("/")], [price(x) for x in it["price"][0].split("/")]
                if not var and len(labels) == len(cuts) > 1:
                    var = list(zip(labels, cuts))
                else:
                    note = ar
                ar = ""
            if var:
                cost = '<span class="dish__var">' + "".join(f'<span>{e(a)} <b>{e(b)}</b></span>' for a, b in var) + "</span>"
                lead_price = ""
            else:
                cost = ""
                lead_price = f'<span class="dish__price">{e(price(it["price"][0]))}</span>'
            has = img_ok(it.get("img"))
            thumb = f'<img class="dish__thumb" src="{it["img"]}" alt="" loading="lazy">' if has else ""
            peek = f' data-peek="{it["img"]}"' if has else ""
            desc_en = it["desc"][0] if it["desc"] else ""
            desc_ar = it["desc"][1] if len(it["desc"]) > 1 else ""
            desc = f'<p class="dish__desc">{e(desc_en)}</p>' if desc_en else ""
            desc += f'<p class="dish__desc" lang="ar" dir="rtl">{e(desc_ar)}</p>' if desc_ar else ""
            rows += f"""
          <li class="dish{' dish--photo' if has else ''}"{peek} data-reveal style="--i:{j % 6}">{thumb}
            <div class="dish__body">
              <p class="dish__top"><span class="dish__name">{e(base)}</span><span class="dish__dots" aria-hidden="true"></span>{lead_price}</p>
              {f'<p class="dish__ar" lang="ar" dir="rtl">{e(ar)}</p>' if ar else ''}{f'<p class="dish__note">{e(note)}</p>' if note else ''}
              {cost}{desc}
            </div>
          </li>"""
        out += f"""
    <section class="msec" id="s{i}" aria-labelledby="h{i}">
      <div class="wrap">
        <header class="msec__head"><h2 id="h{i}" data-split>{e(s['section'])}</h2><p>{len(s['items'])} {'dish' if len(s['items']) == 1 else 'dishes'}</p></header>
        <ul class="msec__list">{rows}
        </ul>
      </div>
    </section>"""
    others = "".join(f'<li><a href="{o["file"]}" data-magnetic><span>{e(o["title"])}</span></a></li>' for o in MENUS if o is not m)
    body = f"""{nav('Dinning-Menu.html')}
<main id="main">
{banner(m['title'], e(m['line']) + ' Prices in Saudi riyals.', m['lead'], '<a href="Dinning-Menu.html">The menu</a>')}
  <nav class="tabs" aria-label="Sections of this menu" data-tabs><div class="tabs__scroll"><ul>{tabs}</ul><span class="tabs__ink" aria-hidden="true"></span></div></nav>
{out}
  <section class="more" aria-labelledby="more-t">
    <div class="wrap">
      <h2 id="more-t" data-split>The other menus</h2>
      <ul class="more__list">{others}</ul>
    </div>
  </section>
</main>
"""
    return head(f"{m['title']}, Sigdi Madinah",
                f"Sigdi's {m['title'].lower()} menu with prices in SAR and dish names in English and Arabic.", "menu") + body + tail()


def page_about():
    body = f"""{nav('about.html')}
<main id="main">
{banner("The legacy of the royal kitchen", "Recipes passed down from one generation to the next.", "assets/menu/mughlai/Jhinga-Biryani.jpg", "About Sigdi")}
  <section class="statement" aria-label="Our story">
    <div class="wrap">
      <p class="statement__text" data-scrub>Biryani is cooked in its earthenware handi, in the dum pukht style. Mughlai cooking is rich with spices, dried fruits and nuts, and its recipes are Sigdi’s much guarded inheritance.</p>
      <p class="statement__by" data-reveal>{FACTS['founder']}, founder</p>
    </div>
  </section>
  <section class="values" aria-labelledby="v-title">
    <div class="wrap">
      <div class="sechead"><p class="kicker" data-reveal>What we hold to</p><h2 id="v-title" data-split>Three promises.</h2></div>
      <ul class="values__list">
        <li data-reveal style="--i:0"><h3>Hygienic</h3><p>A clean kitchen and a fresh dining room.</p></li>
        <li data-reveal style="--i:1"><h3>100% halal</h3><p>Meat and chicken slaughtered locally.</p></li>
        <li data-reveal style="--i:2"><h3>Family service</h3><p>Personal service that makes it a home away from home.</p></li>
      </ul>
    </div>
  </section>
  <section class="room" aria-labelledby="room-title">
    <div class="wrap room__grid">
      <div class="room__text">
        <p class="kicker" data-reveal>{e(FACTS['address_short'])}</p>
        <h2 id="room-title" data-split>Come and sit with us.</h2>
        <a class="btn btn--ghost" href="contact-us.html" data-magnetic data-reveal><span>How to find us</span></a>
      </div>
      <figure class="room__a" data-speed="-0.08"><div class="frame" data-reveal><img src="assets/venue/restaurant.jpg" width="525" height="629" alt="Tables along the brick wall" loading="lazy"></div></figure>
      <figure class="room__b" data-speed="0.1"><div class="frame" data-reveal><img src="assets/venue/about-image-1.jpg" width="350" height="196" alt="The brass plaque at the entrance" loading="lazy"></div></figure>
    </div>
  </section>
</main>
"""
    return head("About Sigdi, Madinah", "The story of Sigdi: Mughlai cooking in the dum pukht style, recipes passed down through generations, halal and family service in Madinah.", "about") + body + tail()


def page_gallery(menu):
    picks = ["mughlai/Jhinga-Biryani.jpg", "mughlai/Mutton-Seekh-Kabab.jpg", "chinese/Apple-Chicken.jpg",
             "mughlai/Murgh-Tikka-Masala.jpg", "tawa/Katakat.jpg", "chinese/Teriyaki-Prawns.jpg",
             "mughlai/Jhinga-Dum-Missa.jpg", "mughlai/Garlic-Naan.jpg", "desserts/Gulab-Jamun.jpg",
             "mughlai/Murgh-Malai-Tikka.jpg", "chinese/Hakka-Noodles.jpg", "tawa/Jhinga-Tawase.jpg"]
    room = [("assets/venue/image-1.jpg", "The dining room over the atrium"), ("assets/venue/about-image-2.jpg", "Tables under a carved screen"),
            ("assets/venue/restaurant.jpg", "Tables along the brick wall")]
    tiles = ""
    seq = []
    for i, p in enumerate(picks):
        it = find(menu, p)
        seq.append((it["img"], f'{it["name"]}, SAR {price(it["price"][0])}'))
        if i in (1, 5, 9):
            seq.append(room[(i - 1) // 4])
    for i, (src, cap) in enumerate(seq):
        tiles += f'<figure class="tile" data-reveal style="--i:{i % 3}"><button type="button" data-lightbox="{src}" data-cap="{e(cap)}"><img src="{src}" alt="{e(cap)}" loading="lazy"></button><figcaption>{e(cap)}</figcaption></figure>'
    body = f"""{nav('gallery.html')}
<main id="main">
{banner("The room and the plates", "Photographs from Sigdi. Tap a picture to see it large.", "assets/menu/chinese/Apple-Chicken.jpg", "Gallery")}
  <section class="gallery" aria-label="Photographs">
    <div class="wrap gallery__cols">{tiles}</div>
  </section>
</main>
<dialog class="lightbox" data-lightbox-dialog><img alt=""><p></p><button type="button" class="lightbox__close" aria-label="Close">×</button></dialog>
"""
    return head("Gallery, Sigdi Madinah", "Photographs of Sigdi's dining room and dishes at As Safiyyah Museum & Park, Madinah.", "gallery") + body + tail()


def page_contact():
    body = f"""{nav('contact-us.html')}
<main id="main">
{banner("Visit Sigdi", "Third floor of As Safiyyah Museum &amp; Park. Book by phone.", "assets/menu/tawa/Katakat.jpg", "Contact")}
  <section class="visit" aria-label="Details">
    <div class="wrap visit__grid">
      <dl class="facts">
        <div data-reveal style="--i:0"><dt>Address</dt><dd>{e(FACTS['address'])}</dd></div>
        <div data-reveal style="--i:1"><dt>Open</dt><dd>Every day, 12 noon to 1 am</dd></div>
        <div data-reveal style="--i:2"><dt>Bookings</dt><dd><a href="tel:{FACTS['phone_tel']}">{FACTS['phone_display']}</a></dd></div>
        <div data-reveal style="--i:3"><dt>Email</dt><dd><a href="mailto:{FACTS['email']}">{FACTS['email']}</a></dd></div>
        <div data-reveal style="--i:4"><dt>Instagram</dt><dd><a href="{FACTS['instagram']}">@sigdimadinah</a></dd></div>
      </dl>
      <figure class="visit__photo" data-speed="-0.06"><div class="frame" data-reveal><img src="assets/venue/restaurant.jpg" width="525" height="629" alt="Sigdi's dining room" loading="lazy"></div>
        <a class="btn btn--ember" href="{FACTS['map']}" data-magnetic><span>Open in Google Maps</span></a></figure>
    </div>
  </section>
</main>
"""
    return head("Visit and contact, Sigdi Madinah", "Sigdi, 3rd floor, As Safiyyah Museum & Park, Madinah. Open daily 12 noon to 1 am. Book on +966 50 838 1469.", "contact") + body + tail()


def main():
    menu = load_menu()
    pages = {
        "index.html": page_home(menu),
        "Dinning-Menu.html": page_menu_index(menu),
        "about.html": page_about(),
        "gallery.html": page_gallery(menu),
        "contact-us.html": page_contact(),
    }
    for m in MENUS:
        pages[m["file"]] = page_menu(menu, m)
    for name, text in pages.items():
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
            f.write(text)
    print("wrote", len(pages), "pages:", ", ".join(pages))


if __name__ == "__main__":
    main()
