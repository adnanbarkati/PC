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


def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#171819">
<link rel="icon" href="assets/brand/sigdi-icon.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Forum&family=DM+Sans:wght@400;500;600&family=Noto+Naskh+Arabic:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<script>document.documentElement.classList.add('js');</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def nav(current):
    links = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a></li>'
        for href, label in PAGES_NAV
    )
    return f"""<header class="nav">
  <div class="nav__pill">
    <a class="nav__mark" href="index.html" aria-label="Sigdi, home"><img src="assets/brand/sigdi-logo.png" width="238" height="150" alt="Sigdi"></a>
    <nav aria-label="Main"><ul class="nav__links">{links}</ul></nav>
    <a class="btn btn--primary btn--small" href="tel:{FACTS['phone_tel']}">Call to book</a>
    <details class="nav__menu">
      <summary>Menu and pages</summary>
      <ul>{links}<li><a href="tel:{FACTS['phone_tel']}">Call to book</a></li></ul>
    </details>
  </div>
</header>
"""


def bar():
    return f"""<aside class="bookbar" aria-label="Book a table">
  <p class="bookbar__hours">{FACTS['hours']}</p>
  <a class="btn btn--primary btn--small" href="tel:{FACTS['phone_tel']}">Call {FACTS['phone_display']}</a>
</aside>
"""


def footer():
    return f"""<footer class="footer">
  <div class="container footer__grid">
    <div class="footer__letter">
      <p class="footer__sign">“Our personalised service ensures that you feel like a part of the family. Your home away from home.”</p>
      <p class="footer__by">{FACTS['founder']}, founder</p>
    </div>
    <div class="footer__cols">
      <ul>
        <li><a href="Dinning-Menu.html">Menu</a></li>
        <li><a href="about.html">About</a></li>
        <li><a href="gallery.html">Gallery</a></li>
        <li><a href="contact-us.html">Visit</a></li>
      </ul>
      <ul>
        <li><a href="{FACTS['instagram']}">Instagram</a></li>
        <li><a href="mailto:{FACTS['email']}">{FACTS['email']}</a></li>
        <li><a href="{FACTS['map']}">Directions</a></li>
      </ul>
    </div>
    <div class="footer__halal">
      <img src="assets/brand/Halal-logo.png" width="90" height="90" alt="">
      <p>Halal meat and chicken, locally slaughtered.<br><span lang="ar" dir="rtl">لحم ودجاج حلال مذبوح محلياً</span></p>
    </div>
    <p class="footer__legal">© 2026 Sigdi Restaurant, Madinah. {FACTS['address']}.</p>
  </div>
</footer>
"""


SCRIPT = """<script>
document.querySelectorAll('.nav__menu').forEach((d) => d.addEventListener('keydown', (ev) => { if (ev.key === 'Escape') { d.open = false; d.querySelector('summary').focus(); } }));
</script>
"""


def tail():
    return footer() + bar() + SCRIPT + "</body>\n</html>\n"


def dish_figure(item, sizes="(min-width: 60rem) 55vw, 100vw", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<figure class="dish">'
            f'<div class="dish__photo" data-slot="dish"><img src="{item["img"]}" width="800" height="533" alt="{e(item["name"])}" {load}></div>'
            f'<figcaption><span class="dish__name">{e(item["name"])}</span>'
            f'<span class="dish__ar" lang="ar" dir="rtl">{e(item["name_ar"])}</span>'
            f'<span class="dish__price">SAR {e(price(item["price"][0]))}</span></figcaption></figure>')


def find(menu, img_tail):
    for page in menu.values():
        for sec in page:
            for it in sec["items"]:
                if it.get("img") and it["img"].endswith(img_tail):
                    return it
    raise KeyError(img_tail)


# ---------------------------------------------------------------- pages

def page_home(menu):
    kebab = find(menu, "mughlai/Mutton-Seekh-Kabab.jpg")
    stacks = [
        ("Indian", "Mughlai-Cuisine.html", "From the tandoor and the handi.",
         "Kebabs off the charcoal, curries cooked slow, biryani sealed in its pot.",
         ["mughlai/Jhinga-Biryani.jpg", "mughlai/Murgh-Tikka-Masala.jpg", "mughlai/Murgh-Malai-Tikka.jpg"]),
        ("Chinese", "Chinese-Cuisine.html", "From the wok, Indo-Chinese.",
         "Crisp starters, sweet and spicy gravies, fried rice and Hakka noodles.",
         ["chinese/Apple-Chicken.jpg", "chinese/Teriyaki-Prawns.jpg", "chinese/Hakka-Noodles.jpg"]),
        ("Tawa", "Tawa-Dishes.html", "From the flat iron tawa.",
         "Rolls and baida roti to start, then katakat and tawa masala.",
         ["tawa/Katakat.jpg", "tawa/Mutton-Kheema-Baida-Roti.jpg", "tawa/Jhinga-Tawase.jpg"]),
    ]
    stack_html = ""
    for i, (name, href, head_, line, imgs) in enumerate(stacks):
        figs = "".join(dish_figure(find(menu, t)) for t in imgs)
        stack_html += f"""
    <section class="stack" aria-labelledby="stack-{i}">
      <div class="container stack__grid">
        <div class="stack__pane">
          <p class="stack__kitchen">{name}</p>
          <h2 id="stack-{i}">{head_}</h2>
          <p class="lead">{line}</p>
          <a class="btn btn--line" href="{href}">The {name.lower()} menu</a>
        </div>
        <div class="stack__scroll">{figs}</div>
      </div>
    </section>"""

    body = f"""{nav('index.html')}
<main id="main">
  <section class="hero" aria-labelledby="hero-title">
    <div class="container hero__grid">
      <div class="hero__text">
        <h1 id="hero-title">Mughlai and Indo-Chinese, by As Safiyyah Park</h1>
        <p class="lead">Kebabs off the charcoal, biryani in the handi, noodles from the wok.</p>
        <div class="actions">
          <a class="btn btn--primary" href="tel:{FACTS['phone_tel']}">Call to book a table</a>
          <a class="btn btn--line" href="Dinning-Menu.html">See the menu</a>
        </div>
      </div>
      <figure class="hero__photo">
        <div class="photo" data-slot="hero"><img src="{kebab['img']}" width="1600" height="1066" alt="Mutton seekh kebabs on a black platter with mint chutney" fetchpriority="high"></div>
        <figcaption><span>Mutton seekh kebab, off the charcoal</span><span class="dish__price">SAR {price(kebab['price'][0])}</span></figcaption>
      </figure>
    </div>
  </section>

  <section class="room" aria-label="The restaurant">
    <div class="container room__grid">
      <figure class="room__main"><div class="photo" data-slot="room"><img src="assets/venue/about-image-2.jpg" width="350" height="550" alt="Sigdi's dining room, wooden tables under a carved screen" loading="lazy"></div></figure>
      <figure class="room__side"><div class="photo" data-slot="room-2"><img src="assets/venue/restaurant.jpg" width="525" height="629" alt="Tables along the brick wall" loading="lazy"></div></figure>
      <div class="room__note">
        <p class="room__where">{FACTS['address_short']}, Madinah.</p>
        <p>Third floor, above the park. Come with family; tables for groups.</p>
      </div>
    </div>
  </section>
{stack_html}

  <section class="halal" aria-labelledby="halal-title">
    <div class="container halal__grid grained">
      <h2 id="halal-title" class="halal__head">Halal meat and chicken, slaughtered locally.</h2>
      <p class="halal__ar" lang="ar" dir="rtl">نقدم لحومًا ودجاجًا حلالاً ومذبوحة محلياً.</p>
    </div>
  </section>

  <section class="visit" aria-labelledby="visit-title">
    <div class="container visit__grid">
      <div class="visit__text">
        <h2 id="visit-title">Book by phone</h2>
        <dl class="hours">
          <div><dt>Every day</dt><dd>12 noon to 1 am</dd></div>
          <div><dt>Call</dt><dd><a href="tel:{FACTS['phone_tel']}">{FACTS['phone_display']}</a></dd></div>
          <div><dt>Find us</dt><dd>{FACTS['address_short']}. <a href="{FACTS['map']}">Directions</a></dd></div>
        </dl>
      </div>
      <figure class="visit__photo"><div class="photo" data-slot="close"><img src="assets/venue/about-image-1.jpg" width="350" height="196" alt="The brass plaque at Sigdi's entrance: a name known for flavour" loading="lazy"></div></figure>
    </div>
  </section>
</main>
"""
    return head("Sigdi, Mughlai and Indo-Chinese restaurant in Madinah",
                "Sigdi serves Mughlai Indian and Indo-Chinese food on the 3rd floor of As Safiyyah Museum & Park, Madinah. Open daily, 12 noon to 1 am.") + body + tail()


def page_menu_index(menu):
    rows = ""
    for m in MENUS:
        secs = menu[m["key"]]
        names = ", ".join(s["section"] for s in secs[:4]) + ("…" if len(secs) > 4 else "")
        pic = (f'<div class="photo" data-slot="menu-{m["short"].split()[0].lower()}"><img src="{m["lead"]}" width="800" height="533" alt="" loading="lazy"></div>'
               if m["lead"] else '<div class="menuidx__plain grained" aria-hidden="true"></div>')
        rows += f"""
      <li class="menuidx__row">
        <a href="{m['file']}">
          {pic}
          <span class="menuidx__text"><span class="menuidx__name">{e(m['title'])}</span><span class="menuidx__line">{e(m['line'])}</span><span class="menuidx__secs">{e(names)}</span></span>
        </a>
      </li>"""
    body = f"""{nav('Dinning-Menu.html')}
<main id="main">
  <section class="banner" aria-labelledby="t">
    <div class="container">
      <h1 id="t">The menu</h1>
      <p class="lead">Five menus, each dish in English and Arabic.</p>
    </div>
  </section>
  <section class="menuidx">
    <div class="container"><ul class="menuidx__list">{rows}
    </ul></div>
  </section>
</main>
"""
    return head("Menu, Sigdi Madinah", "Sigdi's menus: Indian (Mughlai), Indo-Chinese, tawa dishes, kids, desserts and drinks, with prices in SAR.") + body + tail()


def page_menu(menu, m):
    secs = menu[m["key"]]
    chips = "".join(f'<li><a href="#s{i}">{e(s["section"])}</a></li>' for i, s in enumerate(secs))
    out = ""
    for i, s in enumerate(secs):
        rows = ""
        with_img = any(img_ok(it.get("img")) for it in s["items"])
        for it in s["items"]:
            ph = "" if not with_img else (f'<img class="row__img" src="{it["img"]}" width="800" height="533" alt="" loading="lazy">'
                  if img_ok(it.get("img")) else '<span class="row__img row__img--none" aria-hidden="true"></span>')
            desc_en = it["desc"][0] if it["desc"] else ""
            desc_ar = it["desc"][1] if len(it["desc"]) > 1 else ""
            more = ""
            if desc_en:
                more = (f'<details class="row__more"><summary>More</summary>'
                        f'<p>{e(desc_en)}</p>' + (f'<p lang="ar" dir="rtl">{e(desc_ar)}</p>' if desc_ar else "") + '</details>')
            base, var = variants(it["name"], it["price"][0])
            ar = it["name_ar"].split(" - ")[0].strip() if var else it["name_ar"]
            note = ""
            if re.fullmatch(r"[ -~]+", ar or ""):  # the source put an English option list in the Arabic field
                labels, cuts = [x.strip() for x in ar.split("/")], [price(x) for x in it["price"][0].split("/")]
                if not var and len(labels) == len(cuts) > 1:
                    var = list(zip(labels, cuts))
                else:
                    note = ar
                ar = ""
            cost = (('<dl class="row__price row__price--var">' + "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in var) + "</dl>")
                    if var else f'<p class="row__price">{e(price(it["price"][0]))}</p>')
            rows += f"""
          <li class="row{'' if with_img else ' row--plain'}">{ph}
            <div class="row__body">
              <h3 class="row__name">{e(base)}</h3>
              {f'<p class="row__ar" lang="ar" dir="rtl">{e(ar)}</p>' if ar else ''}{f'<p class="row__note">{e(note)}</p>' if note else ''}
              {more}
            </div>
            {cost}
          </li>"""
        out += f"""
    <section class="msec" id="s{i}" aria-labelledby="h{i}">
      <div class="container msec__grid">
        <h2 id="h{i}" class="msec__head">{e(s['section'])}</h2>
        <ul class="msec__rows">{rows}
        </ul>
      </div>
    </section>"""
    others = "".join(f'<li><a href="{o["file"]}">{e(o["title"])}</a></li>' for o in MENUS if o is not m)
    body = f"""{nav('Dinning-Menu.html')}
<main id="main">
  <section class="banner banner--menu" aria-labelledby="t">
    <div class="container">
      <p class="crumb"><a href="Dinning-Menu.html">Menu</a></p>
      <h1 id="t">{e(m['title'])}</h1>
      <p class="lead">{e(m['line'])} Prices in Saudi riyals.</p>
      <nav class="chips" aria-label="Sections of this menu"><ul>{chips}</ul></nav>
    </div>
  </section>
{out}
  <section class="more" aria-labelledby="more-t">
    <div class="container">
      <h2 id="more-t">The other menus</h2>
      <ul class="more__list">{others}</ul>
    </div>
  </section>
</main>
"""
    return head(f"{m['title']}, Sigdi Madinah", f"Sigdi's {m['title'].lower()} menu with prices in SAR. {m['line']}") + body + tail()


def page_about():
    body = f"""{nav('about.html')}
<main id="main">
  <section class="banner" aria-labelledby="t">
    <div class="container">
      <h1 id="t">The legacy of the royal kitchen</h1>
      <p class="lead">Recipes passed down from one generation to the next.</p>
    </div>
  </section>
  <section class="story" aria-label="Our story">
    <div class="container story__grid">
      <figure class="story__photo"><div class="photo" data-slot="about"><img src="assets/venue/about-image-1.jpg" width="350" height="196" alt="The brass plaque at the entrance: a name known for flavour, Mughlai and Indo-Chinese cuisine" loading="lazy"></div></figure>
      <div class="story__text">
        <p>Sigdi carries the legacy of the royal kitchen. Biryani is cooked in its earthenware handi, in the dum pukht style.</p>
        <p>Mughlai cooking is rich with spices, dried fruits and nuts. Its recipes are Sigdi’s much guarded inheritance.</p>
        <p class="story__by">{FACTS['founder']}, founder</p>
      </div>
    </div>
  </section>
  <section class="strengths" aria-labelledby="st">
    <div class="container strengths__grid">
      <h2 id="st">What we hold to</h2>
      <dl class="hours">
        <div><dt>Hygienic</dt><dd>A clean kitchen and a fresh dining room.</dd></div>
        <div><dt>100% halal</dt><dd>Meat and chicken slaughtered locally.</dd></div>
        <div><dt>Family service</dt><dd>Personal service that makes it a home away from home.</dd></div>
      </dl>
    </div>
  </section>
  <section class="room" aria-label="The dining room">
    <div class="container room__grid room__grid--about">
      <figure class="room__main"><div class="photo" data-slot="room"><img src="assets/venue/image-1.jpg" width="570" height="570" alt="Sigdi's dining room with a view over the museum's atrium" loading="lazy"></div></figure>
      <figure class="room__side"><div class="photo" data-slot="room-2"><img src="assets/venue/restaurant.jpg" width="525" height="629" alt="Tables along the brick wall" loading="lazy"></div></figure>
      <div class="room__note"><p class="room__where">{FACTS['address_short']}.</p><p><a href="contact-us.html">How to find us</a></p></div>
    </div>
  </section>
</main>
"""
    return head("About Sigdi, Madinah", "The story of Sigdi: Mughlai cooking in the dum pukht style, recipes passed down through generations, halal and family service in Madinah.") + body + tail()


def page_gallery(menu):
    picks = ["mughlai/Jhinga-Biryani.jpg", "mughlai/Mutton-Seekh-Kabab.jpg", "chinese/Apple-Chicken.jpg",
             "mughlai/Murgh-Tikka-Masala.jpg", "tawa/Katakat.jpg", "chinese/Teriyaki-Prawns.jpg",
             "mughlai/Jhinga-Dum-Missa.jpg", "mughlai/Garlic-Naan.jpg", "desserts/Gulab-Jamun.jpg"]
    food = "".join(dish_figure(find(menu, p), sizes="(min-width: 60rem) 33vw, 100vw") for p in picks)
    body = f"""{nav('gallery.html')}
<main id="main">
  <section class="banner" aria-labelledby="t">
    <div class="container">
      <h1 id="t">The room and the plates</h1>
      <p class="lead">Photographs from Sigdi, each dish with its menu price.</p>
    </div>
  </section>
  <section class="room" aria-label="The dining room">
    <div class="container room__grid">
      <figure class="room__main"><div class="photo" data-slot="g-room"><img src="assets/venue/image-1.jpg" width="570" height="570" alt="The dining room looking out over the atrium" loading="lazy"></div></figure>
      <figure class="room__side"><div class="photo" data-slot="g-room-2"><img src="assets/venue/about-image-2.jpg" width="350" height="550" alt="Wooden tables under a carved screen" loading="lazy"></div></figure>
      <div class="room__note"><p class="room__where">The dining room, third floor.</p></div>
    </div>
  </section>
  <section class="gallery" aria-label="Dishes">
    <div class="container gallery__grid">{food}</div>
  </section>
</main>
"""
    return head("Gallery, Sigdi Madinah", "Photographs of Sigdi's dining room and dishes at As Safiyyah Museum & Park, Madinah.") + body + tail()


def page_contact():
    body = f"""{nav('contact-us.html')}
<main id="main">
  <section class="banner" aria-labelledby="t">
    <div class="container">
      <h1 id="t">Visit Sigdi</h1>
      <p class="lead">Third floor of As Safiyyah Museum &amp; Park. Book by phone.</p>
    </div>
  </section>
  <section class="visit visit--page" aria-label="Details">
    <div class="container visit__grid">
      <dl class="hours">
        <div><dt>Address</dt><dd>{FACTS['address']}</dd></div>
        <div><dt>Open</dt><dd>Every day, 12 noon to 1 am</dd></div>
        <div><dt>Bookings</dt><dd><a href="tel:{FACTS['phone_tel']}">{FACTS['phone_display']}</a></dd></div>
        <div><dt>Email</dt><dd><a href="mailto:{FACTS['email']}">{FACTS['email']}</a></dd></div>
        <div><dt>Instagram</dt><dd><a href="{FACTS['instagram']}">@sigdimadinah</a></dd></div>
      </dl>
      <figure class="visit__photo"><div class="photo" data-slot="contact"><img src="assets/venue/restaurant.jpg" width="525" height="629" alt="Sigdi's dining room" loading="lazy"></div>
        <figcaption><a class="btn btn--line" href="{FACTS['map']}">Open in Google Maps</a></figcaption></figure>
    </div>
  </section>
</main>
"""
    return head("Visit and contact, Sigdi Madinah", "Sigdi, 3rd floor, As Safiyyah Museum & Park, Madinah. Open daily 12 noon to 1 am. Book on +966 50 838 1469.") + body + tail()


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
