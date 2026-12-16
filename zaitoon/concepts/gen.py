#!/usr/bin/env python3
"""Writes three look concepts for Zaitoon (a.html, b.html, c.html) from ../data/menu.json."""
import html, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
e = html.escape
MENU = json.load(open(os.path.join(HERE, "..", "data", "menu.json"), encoding="utf-8"))
ORDER = "https://zaitoon.foodics.online/"
TEL = "+966543163461"
SECTIONS = ["Rice Item", "Curries", "BBQ", "Burgers"]
LABEL = {"Rice Item": "Rice", "Curries": "Curries", "BBQ": "BBQ", "Burgers": "Burgers"}
FONTS = ("https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600;700&family=Poppins:wght@400;500;600&"
         "family=Noto+Kufi+Arabic:wght@500;700&family=Marcellus&display=swap")


def dish(name):
    return next(it for it in MENU if it["name"] == name)


def tabs(card):
    btn = "".join(f'<button role="tab" type="button" aria-selected="{str(i == 0).lower()}">{LABEL[s]}</button>' for i, s in enumerate(SECTIONS))
    pan = ""
    for i, s in enumerate(SECTIONS):
        cards = "".join(card(it, j) for j, it in enumerate(x for x in MENU if x["section"] == s))
        pan += f'<div role="tabpanel" class="grid{" in" if i == 0 else ""}"{" hidden" if i else ""}>{cards}</div>'
    return f'<div class="tabs" data-tabs><div role="tablist" class="tablist">{btn}</div>{pan}</div>'


def page(theme, title, css, body):
    return f"""<!DOCTYPE html>
<html lang="en" class="t-{theme}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<style>{BASE}{css}</style>
</head>
<body>
{body}
<script src="concept.js" defer></script>
</body>
</html>
"""


BASE = """
*,*::before,*::after{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;-webkit-font-smoothing:antialiased;overflow-x:clip}
img{display:block;max-width:100%;height:auto}h1,h2,h3,p,ul,figure{margin:0}ul{padding:0;list-style:none}a{color:inherit}
[lang=ar]{font-family:"Noto Kufi Arabic",sans-serif}
.wrap{width:min(100% - 2*clamp(20px,4vw,56px),1280px);margin-inline:auto}
.w{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.06em;margin-bottom:-.06em}
.js .w>span{display:inline-block;transform:translateY(105%);transition:transform 1s cubic-bezier(.16,1,.3,1) var(--d)}
.js .in .w>span{transform:none}
.js [data-reveal]{opacity:0;transform:translateY(40px);transition:opacity .9s cubic-bezier(.16,1,.3,1),transform 1.1s cubic-bezier(.16,1,.3,1);transition-delay:calc(var(--i,0)*90ms)}
.js [data-reveal].in{opacity:1;transform:none}
.tablist{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:40px}
.tablist button{cursor:pointer;font:inherit;border:0}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
.grid.in>*{animation:plate-in .9s cubic-bezier(.16,1,.3,1) both;animation-delay:calc(var(--i)*70ms)}
@keyframes plate-in{from{opacity:0;transform:translateY(40px) rotate(-8deg) scale(.92)}}
.marquee{overflow:hidden;white-space:nowrap}.marquee>div{display:inline-flex;gap:40px;animation:mq 40s linear infinite;padding-right:40px}
@keyframes mq{to{transform:translateX(-50%)}}
.cycle{display:inline-block;transition:opacity .35s,transform .35s}.cycle.out{opacity:0;transform:translateY(-30%)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 28px;border-radius:99px;font-weight:600;text-decoration:none;transition:transform .3s,background-color .3s,color .3s}
.btn:active{transform:scale(.97)}
@media (max-width:900px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.grid{grid-template-columns:1fr 1fr;gap:16px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.js [data-reveal],.js .w>span{opacity:1;transform:none}}
"""


# ------------------------------------------------------------ A: Olive Grove (light)
def concept_a():
    hero = dish("Chicken Biryani")
    card = lambda it, j: f"""<a class="card" href="{it['order']}" style="--i:{j}"><span class="card__plate"><img src="../{it['img']}" alt="{e(it['name'])}" loading="lazy"></span><span class="card__name">{e(it['name'])}</span><span class="card__price">{it['price']} SAR</span><span class="card__go">Order</span></a>"""
    css = """
:root{--paper:#f6f1e6;--paper-2:#ece5d4;--olive:#899b3a;--olive-d:#3f4a18;--ink:#1b1c14;--ink-2:#55574a}
body{background:var(--paper);color:var(--ink-2);font:400 1rem/1.6 Poppins,sans-serif}
h1,h2{font-family:Marcellus,serif;font-weight:400;color:var(--ink);line-height:1}
.nav{position:fixed;inset:0 0 auto;z-index:9;display:flex;align-items:center;gap:30px;padding:16px clamp(20px,4vw,56px);transition:background-color .4s,box-shadow .4s}
.nav.solid{background:rgba(246,241,230,.96);box-shadow:0 1px 0 rgba(63,74,24,.12)}
.nav img{width:130px}.nav ul{display:flex;gap:28px;margin-left:auto;font-weight:500;color:var(--ink)}.nav a{text-decoration:none}
.btn--olive{background:var(--olive-d);color:#fff}.btn--olive:hover{background:var(--olive)}
.btn--line{box-shadow:inset 0 0 0 1.5px var(--olive-d);color:var(--olive-d)}.btn--line:hover{background:var(--olive-d);color:#fff}
.hero{position:relative;min-height:100svh;display:grid;align-items:center;padding:120px 0 60px;overflow:hidden}
.hero__grid{display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:40px}
.hero__ar{position:absolute;right:-2vw;bottom:-8vh;font:700 clamp(10rem,30vw,28rem)/1 "Noto Kufi Arabic";color:rgba(137,155,58,.09);pointer-events:none}
.kicker{display:inline-flex;align-items:center;gap:10px;font-weight:600;color:var(--olive-d)}
.kicker::before{content:"";width:28px;height:2px;background:var(--olive)}
.hero h1{font-size:clamp(3rem,6.4vw,6.4rem);margin:22px 0}
.hero p{font-size:1.15rem;max-width:30em}
.hero .acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:34px}
.plate{position:relative;justify-self:center;width:min(100%,600px);aspect-ratio:1}
.plate::before{content:"";position:absolute;inset:8%;border-radius:50%;background:radial-gradient(circle,var(--paper-2) 0 60%,transparent 61%);transform:scale(.4);opacity:0;animation:halo 1.4s cubic-bezier(.16,1,.3,1) .3s forwards}
@keyframes halo{to{transform:scale(1.15);opacity:1}}
.plate img{position:relative;width:100%;filter:drop-shadow(0 40px 40px rgba(60,50,20,.25));transform:rotate(var(--spin,0deg));animation:spin-in 1.8s cubic-bezier(.16,1,.3,1) .2s both}
@keyframes spin-in{from{transform:translateX(30%) rotate(-140deg) scale(.6);opacity:0}}
.price-tag{position:absolute;right:6%;bottom:12%;display:grid;place-content:center;gap:4px;width:150px;height:150px;border-radius:50%;background:var(--olive-d);color:#fff;font:500 .8rem/1.2 Poppins;text-align:center;animation:pop 1s cubic-bezier(.34,1.56,.64,1) 1.4s both}
.price-tag b{display:block;font:400 1.9rem/1 Marcellus}
@keyframes pop{from{transform:scale(0) rotate(-30deg)}}
.strip{background:var(--olive-d);color:#f6f1e6;padding:22px 0;font:400 clamp(1.4rem,2.6vw,2.2rem)/1 Marcellus}
.strip span[lang=ar]{font-size:.85em;color:#cfdc8a}
.strip i{font-style:normal;color:var(--olive)}
.menu{padding:120px 0}
.menu h2,.about h2{font-size:clamp(2.4rem,5vw,4.4rem);margin-bottom:18px}
.menu .lead{max-width:34em;margin-bottom:40px}
.tablist button{padding:12px 24px;border-radius:99px;background:var(--paper-2);color:var(--ink);font-weight:500}
.tablist button[aria-selected=true]{background:var(--olive-d);color:#fff}
.card{position:relative;display:grid;justify-items:center;text-align:center;gap:6px;padding:28px 20px 24px;border-radius:28px;background:#fff;text-decoration:none;transition:transform .5s cubic-bezier(.16,1,.3,1),box-shadow .5s}
.card:hover{transform:translateY(-8px);box-shadow:0 30px 50px -30px rgba(60,50,20,.4)}
.card__plate{width:82%;aspect-ratio:1;display:grid;place-items:center}
.card__plate img{max-height:100%;object-fit:contain;transition:transform .8s cubic-bezier(.16,1,.3,1)}
.card:hover .card__plate img{transform:rotate(18deg) scale(1.06)}
.card__name{font:400 1.45rem/1.2 Marcellus;color:var(--ink);margin-top:10px}
.card__price{font-weight:600;color:var(--olive-d)}
.card__go{position:absolute;top:18px;right:18px;padding:6px 14px;border-radius:99px;background:var(--olive);color:#fff;font-size:.8rem;font-weight:600;opacity:0;transform:translateY(-6px);transition:.4s}
.card:hover .card__go{opacity:1;transform:none}
.about{padding:0 0 120px}.about__grid{display:grid;grid-template-columns:1fr 1fr;gap:60px;align-items:center}
.about__img{border-radius:28px;overflow:hidden;transform:translateY(var(--drift,0))}.about__img img{width:100%;aspect-ratio:4/3;object-fit:cover}
.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:30px}.facts div{padding:20px;border-radius:20px;background:var(--paper-2)}.facts b{display:block;font:400 1.3rem Marcellus;color:var(--ink)}
footer{background:var(--ink);color:#cfcab9;padding:70px 0}footer .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:30px}footer b{color:#fff;font:400 2rem Marcellus}
@media (max-width:900px){.hero__grid,.about__grid{grid-template-columns:1fr}.nav ul{display:none}.facts{grid-template-columns:1fr}}
"""
    menu = tabs(card)
    strip_items = "".join(f'<span>{e(it["name"])}</span><i>✺</i>' for it in MENU[:12])
    body = f"""<header class="nav" data-nav><img src="../assets/brand/logo-dark.png" alt="Zaitoon Restaurant"><ul><li><a href="#menu">Menu</a></li><li><a href="#about">About</a></li><li><a href="#visit">Visit</a></li></ul><a class="btn btn--olive" href="{ORDER}">Order online</a></header>
<main>
<section class="hero"><div class="hero__ar" aria-hidden="true">زيتون</div>
 <div class="wrap hero__grid">
  <div><p class="kicker" data-reveal>Pakistani, Indian &amp; Arabic</p>
   <h1 data-split>Biryani, mandi and charcoal BBQ in Madinah.</h1>
   <p data-reveal style="--i:2">Slow-cooked rice, grills off real charcoal and halal meat, served to families near the Holy Mosque.</p>
   <div class="acts" data-reveal style="--i:3"><a class="btn btn--olive" href="{ORDER}">Order online</a><a class="btn btn--line" href="#menu">See the menu</a></div></div>
  <div class="plate" data-spin="0.08"><img src="../{hero['img']}" alt="Chicken biryani"><span class="price-tag">Chicken biryani<b>{hero['price']} SAR</b></span></div>
 </div></section>
<div class="strip marquee"><div data-marquee>{strip_items}</div></div>
<section class="menu" id="menu"><div class="wrap"><h2 data-split>Our menu</h2><p class="lead" data-reveal>Tap a dish to order it online. Prices in Saudi riyals.</p>{menu}</div></section>
<section class="about" id="about"><div class="wrap about__grid"><div class="about__img" data-drift="-0.08" data-reveal><img src="../assets/photo/bbq-grill.jpg" alt="Skewers over charcoal" loading="lazy"></div>
 <div><h2 data-split>Real charcoal, honest cooking.</h2><p data-reveal>Marinated meat, crisp vegetables and the smoke of real charcoal. Every meat is halal-certified.</p>
 <div class="facts"><div data-reveal style="--i:0"><b>2 in Madinah</b>Makkah coming soon</div><div data-reveal style="--i:1"><b>Delivery</b>Holy Mosque area</div><div data-reveal style="--i:2"><b>Catering</b>Families and events</div></div></div></div></section>
</main>
<footer id="visit"><div class="wrap"><b>Zaitoon Restaurant</b><p>Sun to Thu 11 am to 10:30 pm<br>Fri and Sat 11 am to 11 pm</p><p>+966 54 316 3461<br>info@zaitoonksa.com</p></div></footer>"""
    return page("a", "Concept A, Olive Grove · Zaitoon", css, body)


# ------------------------------------------------------------ B: Charcoal & Olive (dark, the Sigdi style)
def concept_b():
    card = lambda it, j: f"""<a class="card" href="{it['order']}" style="--i:{j}"><span class="card__plate"><img src="../{it['img']}" alt="{e(it['name'])}" loading="lazy"></span><span class="card__row"><span class="card__name">{e(it['name'])}</span><span class="card__price">{it['price']} <small>SAR</small></span></span><span class="card__go">Order online →</span></a>"""
    css = """
:root{--coal:#0c0d09;--coal-2:#15170f;--coal-3:#20231a;--olive:#a4b84a;--olive-2:#c6d86a;--ember:#f08020;--cream:#f3efe2;--ink-2:#cfcab8;--muted:#9a977f;--line:rgba(198,216,106,.16)}
body{background:var(--coal);color:var(--ink-2);font:400 1rem/1.6 Poppins,sans-serif}
h1,h2{font-family:Marcellus,serif;font-weight:400;color:var(--cream);line-height:1}
.nav{position:fixed;inset:0 0 auto;z-index:9;display:flex;align-items:center;gap:30px;padding:16px clamp(20px,4vw,56px);transition:background-color .4s}
.nav.solid{background:rgba(12,13,9,.96);box-shadow:0 1px 0 var(--line)}
.nav .logo img{width:120px}
.nav ul{display:flex;gap:28px;margin-left:auto;color:var(--cream)}.nav a{text-decoration:none}
.btn--ember{background:var(--ember);color:#1a0d02}.btn--ember:hover{background:var(--olive-2)}
.btn--ghost{box-shadow:inset 0 0 0 1.5px rgba(243,239,226,.35);color:var(--cream)}.btn--ghost:hover{background:var(--cream);color:var(--coal)}
.hero{position:relative;min-height:100svh;display:grid;align-items:end;padding:150px 0 90px;overflow:hidden;isolation:isolate}
.hero__bg{position:absolute;inset:0;z-index:-3}.hero__bg img{width:100%;height:100%;object-fit:cover;animation:kb 10s cubic-bezier(.16,1,.3,1) forwards;transform:scale(1.2)}
@keyframes kb{to{transform:scale(1.02)}}
.hero::before{content:"";position:absolute;inset:0;z-index:-2;background:linear-gradient(90deg,rgba(12,13,9,.95),rgba(12,13,9,.6) 50%,rgba(12,13,9,.15)),linear-gradient(0deg,var(--coal),transparent 40%)}
.hero canvas{position:absolute;inset:0;z-index:-1;width:100%;height:100%}
.kicker{color:var(--olive-2);font-weight:500;letter-spacing:.04em}
.hero h1{font-size:clamp(3.2rem,8vw,8rem);max-width:10ch;margin:20px 0 26px}
.hero p{font-size:1.15rem;max-width:32em}.acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:34px}
.hero__ar{position:absolute;right:clamp(20px,4vw,56px);bottom:90px;font:700 clamp(3rem,7vw,6rem)/1 "Noto Kufi Arabic";color:var(--olive-2);opacity:.9}
.ribbon{border-block:1px solid var(--line);background:var(--coal-2);padding:24px 0;font:400 clamp(1.5rem,2.8vw,2.4rem)/1 Marcellus;color:var(--cream)}
.ribbon i{font-style:normal;color:var(--ember)}
.menu{padding:130px 0}.menu h2{font-size:clamp(2.6rem,6vw,5.4rem)}.menu .lead{margin:18px 0 44px;max-width:34em}
.tablist{border-bottom:1px solid var(--line);gap:0}
.tablist button{position:relative;padding:16px 22px;background:none;color:var(--muted);font-weight:500}
.tablist button::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:2px;background:var(--ember);transform:scaleX(0);transition:transform .5s cubic-bezier(.16,1,.3,1)}
.tablist button[aria-selected=true]{color:var(--cream)}.tablist button[aria-selected=true]::after{transform:scaleX(1)}
.card{position:relative;display:grid;gap:14px;padding:26px;border-radius:24px;background:radial-gradient(80% 70% at 50% 35%,var(--coal-3),var(--coal-2));border:1px solid var(--line);text-decoration:none;overflow:hidden;transition:border-color .4s,transform .6s cubic-bezier(.16,1,.3,1)}
.card:hover{border-color:var(--ember);transform:translateY(-6px)}
.card__plate{aspect-ratio:1;display:grid;place-items:center}.card__plate img{max-height:92%;object-fit:contain;filter:drop-shadow(0 30px 30px rgba(0,0,0,.6));transition:transform .9s cubic-bezier(.16,1,.3,1)}
.card:hover .card__plate img{transform:translateY(-10px) rotate(-10deg) scale(1.06)}
.card__row{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.card__name{font:400 1.45rem/1.15 Marcellus;color:var(--cream)}.card__price{font:400 1.6rem/1 Marcellus;color:var(--olive-2);white-space:nowrap}.card__price small{font:500 .7rem Poppins;color:var(--muted)}
.card__go{color:var(--ember);font-weight:600;font-size:.9rem;transform:translateY(10px);opacity:0;transition:.4s}.card:hover .card__go{opacity:1;transform:none}
.grill{position:relative;padding:150px 0;overflow:hidden;text-align:center}
.grill h2{font-size:clamp(2.6rem,6vw,5.6rem);max-width:14ch;margin:0 auto 26px}
.grill__plates{display:flex;justify-content:center;gap:4vw;margin-top:60px}.grill__plates img{width:min(26vw,320px);transform:translateY(var(--drift,0));filter:drop-shadow(0 30px 30px rgba(0,0,0,.6))}
footer{border-top:1px solid var(--line);background:var(--coal-2);padding:90px 0 40px}footer .call{font:400 clamp(2.4rem,7vw,6rem)/1 Marcellus;color:var(--cream);text-decoration:none}
footer .row{display:flex;flex-wrap:wrap;gap:40px;justify-content:space-between;margin-top:50px}
.word{margin-top:60px;font:400 clamp(5rem,22vw,20rem)/.8 Marcellus;text-align:center;color:transparent;-webkit-text-stroke:1px rgba(198,216,106,.3)}
@media (max-width:900px){.nav ul{display:none}.hero__ar{display:none}}
"""
    menu = tabs(card)
    rib = "".join(f'<span>{e(it["name"])}</span><i>✦</i>' for it in MENU[::2])
    body = f"""<header class="nav" data-nav><a class="logo" href="#"><img src="../assets/brand/logo-light.png" alt="Zaitoon Restaurant"></a><ul><li><a href="#menu">Menu</a></li><li><a href="#grill">BBQ</a></li><li><a href="#visit">Visit</a></li></ul><a class="btn btn--ember" href="{ORDER}">Order online</a></header>
<main>
<section class="hero"><div class="hero__bg" aria-hidden="true"><img src="../assets/photo/bbq-grill.jpg" alt=""></div><canvas data-sparks aria-hidden="true"></canvas>
 <div class="wrap"><p class="kicker" data-reveal>Madinah, and Makkah soon</p><h1 data-split>Smoke, sizzle, and slow-cooked rice.</h1>
 <p data-reveal style="--i:2">Pakistani, Indian and Arabic BBQ off real charcoal, biryani and mandi cooked slow, all meat halal-certified.</p>
 <div class="acts" data-reveal style="--i:3"><a class="btn btn--ember" href="{ORDER}">Order online</a><a class="btn btn--ghost" href="#menu">See the menu</a></div></div>
 <p class="hero__ar" lang="ar" data-reveal style="--i:4">زيتون</p></section>
<div class="ribbon marquee"><div data-marquee>{rib}</div></div>
<section class="menu" id="menu"><div class="wrap"><h2 data-split>The menu</h2><p class="lead" data-reveal>Choose a section, then tap a dish to order it online. Prices in Saudi riyals.</p>{menu}</div></section>
<section class="grill" id="grill"><div class="wrap"><h2 data-split>Real charcoal. Marinated meat. Shared with family.</h2><p data-reveal>Our BBQ is simple and honest, from seekh kabab to malai boti.</p>
 <div class="grill__plates"><img data-drift="0.12" src="../{dish('Laham Seekh Kabab')['img']}" alt="Laham seekh kabab" loading="lazy"><img data-drift="-0.1" src="../{dish('Malai Boti Chicken')['img']}" alt="Malai boti chicken" loading="lazy"><img data-drift="0.16" src="../{dish('BBQ Prawn')['img']}" alt="BBQ prawn" loading="lazy"></div></div></section>
</main>
<footer id="visit"><div class="wrap"><p class="kicker">Sun to Thu 11 am to 10:30 pm, Fri and Sat 11 am to 11 pm</p><a class="call" href="tel:{TEL}">+966 54 316 3461</a>
<div class="row"><p>Taiba Commercial Center, Madinah</p><p>As Safiyyah Museum &amp; Park, Madinah</p><p>Jabal Omar, Makkah (coming soon)</p></div><p class="word" aria-hidden="true">Zaitoon</p></div></footer>"""
    return page("b", "Concept B, Charcoal & Olive · Zaitoon", css, body)


# ------------------------------------------------------------ C: Street Grill (bold olive)
def concept_c():
    burger = dish("Zinger Burger")
    card = lambda it, j: f"""<a class="card" href="{it['order']}" style="--i:{j}"><span class="card__badge">{it['price']}<small>SAR</small></span><span class="card__plate"><img src="../{it['img']}" alt="{e(it['name'])}" loading="lazy"></span><span class="card__name">{e(it['name'])}</span></a>"""
    css = """
:root{--olive:#899b3a;--olive-d:#2e3810;--lime:#d9ec6a;--cream:#fbf6e8;--black:#11120c}
body{background:var(--cream);color:var(--black);font:400 1rem/1.55 Poppins,sans-serif}
h1,h2{font-family:Oswald,sans-serif;font-weight:700;text-transform:uppercase;line-height:.9;letter-spacing:-.01em}
.nav{position:fixed;inset:14px 14px auto;z-index:9;display:flex;align-items:center;gap:24px;padding:10px 12px 10px 20px;border-radius:99px;background:var(--cream);box-shadow:0 10px 30px -12px rgba(0,0,0,.35)}
.nav img{width:104px}.nav ul{display:flex;gap:24px;margin-left:auto;font-weight:600;text-transform:uppercase;font-size:.85rem;letter-spacing:.06em}.nav a{text-decoration:none}
.btn--black{background:var(--black);color:var(--lime)}.btn--black:hover{background:var(--olive-d)}
.btn--lime{background:var(--lime);color:var(--black)}.btn--lime:hover{background:#fff}
.hero{position:relative;min-height:100svh;background:var(--olive);color:var(--cream);display:grid;align-items:center;padding:120px 0 40px;overflow:hidden}
.hero__grid{display:grid;grid-template-columns:1.1fr .9fr;align-items:center;gap:20px}
.hero h1{font-size:clamp(3.6rem,10vw,10rem);color:var(--cream)}
.hero h1 .cycle{color:var(--lime)}
.hero p{font-size:1.15rem;max-width:28em;margin:24px 0 32px;color:#eef2d6}
.acts{display:flex;gap:12px;flex-wrap:wrap}
.burger{position:relative;justify-self:center;width:min(100%,560px)}
.burger img{width:100%;filter:drop-shadow(0 50px 40px rgba(20,25,5,.45));transform:scale(calc(1 + var(--grow,0)*.1)) rotate(calc(var(--grow,0)*-8deg));animation:drop 1.2s cubic-bezier(.34,1.56,.64,1) .3s both}
@keyframes drop{from{transform:translateY(-120%) rotate(25deg)}}
.sticker{position:absolute;left:-4%;top:8%;width:150px;height:150px;display:grid;place-items:center;text-align:center;border-radius:50%;background:var(--lime);color:var(--black);font:700 1rem/1 Oswald;text-transform:uppercase;animation:sticker 10s linear infinite}
.sticker b{display:block;font-size:2.6rem}
@keyframes sticker{to{transform:rotate(360deg)}}
.hero__ar{position:absolute;left:50%;bottom:-6vw;transform:translateX(-50%);font:700 clamp(9rem,26vw,24rem)/1 "Noto Kufi Arabic";color:rgba(46,56,16,.25);pointer-events:none;white-space:nowrap}
.band{background:var(--black);color:var(--lime);padding:20px 0;transform:rotate(-2deg);margin:-20px -10px 0;position:relative;z-index:2}
.band span{font:700 clamp(1.8rem,4vw,3.4rem)/1 Oswald;text-transform:uppercase}.band i{font-style:normal;color:var(--cream)}
.menu{padding:140px 0 120px}.menu h2{font-size:clamp(3rem,8vw,7rem)}.menu .lead{margin:16px 0 40px;font-size:1.1rem}
.tablist button{padding:14px 26px;border-radius:99px;background:transparent;box-shadow:inset 0 0 0 2px var(--black);font:600 1rem Oswald;text-transform:uppercase;letter-spacing:.06em;transition:.3s}
.tablist button[aria-selected=true],.tablist button:hover{background:var(--black);color:var(--lime)}
.card{position:relative;display:grid;justify-items:center;gap:8px;padding:30px 18px 26px;border-radius:30px;background:#fff;border:2px solid var(--black);box-shadow:6px 6px 0 var(--black);text-decoration:none;transition:transform .3s,box-shadow .3s}
.card:hover{transform:translate(-4px,-4px);box-shadow:10px 10px 0 var(--olive)}
.card__plate{width:80%;aspect-ratio:1;display:grid;place-items:center}.card__plate img{max-height:100%;object-fit:contain;transition:transform .6s cubic-bezier(.34,1.56,.64,1)}
.card:hover .card__plate img{transform:scale(1.1) rotate(-6deg)}
.card__name{font:600 1.35rem/1.1 Oswald;text-transform:uppercase;text-align:center}
.card__badge{position:absolute;top:-14px;right:-10px;display:grid;place-items:center;width:74px;height:74px;border-radius:50%;background:var(--lime);border:2px solid var(--black);font:700 1.6rem/1 Oswald;transform:rotate(12deg);transition:transform .5s cubic-bezier(.34,1.56,.64,1)}
.card__badge small{font-size:.6rem}.card:hover .card__badge{transform:rotate(-10deg) scale(1.1)}
.split{display:grid;grid-template-columns:1fr 1fr;background:var(--black);color:var(--cream)}
.split img{width:100%;height:100%;object-fit:cover;min-height:520px}
.split div{padding:clamp(40px,7vw,100px);display:grid;align-content:center;gap:24px}.split h2{font-size:clamp(2.6rem,5vw,4.6rem);color:var(--lime)}
footer{background:var(--olive);color:var(--cream);padding:80px 0 30px}footer .big{font:700 clamp(3rem,12vw,11rem)/.85 Oswald;text-transform:uppercase;color:var(--lime)}
footer .row{display:flex;flex-wrap:wrap;gap:40px;justify-content:space-between;margin-top:40px;font-weight:500}
@media (max-width:900px){.hero__grid,.split{grid-template-columns:1fr}.nav ul{display:none}.sticker{width:110px;height:110px}.sticker b{font-size:1.8rem}}
"""
    menu = tabs(card)
    band = "".join(f'<span>{w}</span><i>●</i>' for w in ["Biryani", "Mandi", "Kabsa", "Seekh kabab", "Karahi", "Nihari", "Zinger", "Malai boti"])
    body = f"""<header class="nav" data-nav><img src="../assets/brand/logo-dark.png" alt="Zaitoon Restaurant"><ul><li><a href="#menu">Menu</a></li><li><a href="#grill">BBQ</a></li><li><a href="#visit">Visit</a></li></ul><a class="btn btn--black" href="{ORDER}">Order now</a></header>
<main>
<section class="hero"><div class="hero__ar" aria-hidden="true">زيتون</div>
 <div class="wrap hero__grid"><div><h1><span data-split>Hungry for</span><br><span class="cycle" data-cycle="biryani|mandi|BBQ|burgers|karahi">biryani</span></h1>
 <p data-reveal>Pakistani, Indian and Arabic food in Madinah. Order online, delivered around the Holy Mosque area.</p>
 <div class="acts" data-reveal style="--i:2"><a class="btn btn--lime" href="{ORDER}">Order now</a><a class="btn btn--black" href="#menu">The menu</a></div></div>
 <div class="burger" data-grow><img src="../{burger['img']}" alt="Zinger burger"><span class="sticker">Zinger<b>{burger['price']}</b>SAR</span></div></div></section>
<div class="band marquee"><div data-marquee>{band}</div></div>
<section class="menu" id="menu"><div class="wrap"><h2 data-split>Pick your plate</h2><p class="lead" data-reveal>Tap any dish to order it. Prices in Saudi riyals.</p>{menu}</div></section>
<section class="split" id="grill"><img src="../assets/photo/bbq-grill.jpg" alt="Skewers over charcoal" loading="lazy"><div><h2 data-split>Smoke. Sizzle. Satisfaction.</h2><p data-reveal>Marinated meat, crisp vegetables and real charcoal smoke. Halal-certified, made for sharing.</p><a class="btn btn--lime" href="{ORDER}" data-reveal style="justify-self:start">Order BBQ</a></div></section>
</main>
<footer id="visit"><div class="wrap"><p class="big">Zaitoon</p><div class="row"><p>Sun to Thu 11 am to 10:30 pm<br>Fri and Sat 11 am to 11 pm</p><p>Taiba Commercial Center<br>As Safiyyah Museum &amp; Park</p><p>+966 54 316 3461<br>info@zaitoonksa.com</p></div></div></footer>"""
    return page("c", "Concept C, Street Grill · Zaitoon", css, body)


if __name__ == "__main__":
    for name, fn in (("a.html", concept_a), ("b.html", concept_b), ("c.html", concept_c)):
        open(os.path.join(HERE, name), "w", encoding="utf-8").write(fn())
    print("wrote a.html, b.html, c.html")
