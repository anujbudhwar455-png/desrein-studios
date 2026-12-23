# -*- coding: utf-8 -*-
"""Static site generator for Desrein Studios. Usage: SITE_URL=https://example.com python3 build.py"""
import os, shutil, html, re, datetime, json as _json
from content import *

def _norm_base(p):
    p = (p or "/").strip() or "/"
    if not p.startswith("/"):
        p = "/" + p
    if not p.endswith("/"):
        p = p + "/"
    return p

SITE_URL = os.environ.get("SITE_URL", "https://desreinstudios.com").rstrip("/")
BASE_PATH = _norm_base(os.environ.get("BASE_PATH", "/"))
OUT = os.environ.get("OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site-release"))
OUT = os.path.normpath(OUT)
SRC = os.path.dirname(os.path.abspath(__file__))
e = html.escape
TODAY = datetime.date.today().isoformat()
INDEXNOW_KEY = "cb0123ea52a239e7309889529e638e27"

def ico(name):
    p = {
     "app": '<rect x="6" y="2.5" width="12" height="19" rx="3"/><path d="M10.5 18.5h3"/>',
     "game": '<path d="M7 8h10a4 4 0 0 1 3.9 4.9l-.7 3.2a2.4 2.4 0 0 1-4 1.2L14.6 16H9.4l-1.6 1.3a2.4 2.4 0 0 1-4-1.2l-.7-3.2A4 4 0 0 1 7 8z"/><path d="M8 11v3M6.5 12.5h3M16 11.5h.01M18 13h.01"/>',
     "book": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5v-15z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/>',
     "music": '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
     "flask": '<path d="M9 3h6M10 3v6L4.5 19a2 2 0 0 0 1.7 3h11.6a2 2 0 0 0 1.7-3L14 9V3"/><path d="M7.5 15h9"/>',
     "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3z"/><path d="M19 17l.7 1.8L21.5 19.5l-1.8.7L19 22l-.7-1.8-1.8-.7 1.8-.7z"/>',
     "play": '<path d="M7 4.5v15l13-7.5z" fill="currentColor"/>',
     "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    }[name]
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % p

NAV = [("Home", "", "index"), ("MILO", "milo/", "milo"), ("Apps & Games", "apps/", "apps"), ("Books", "books/", "books"), ("Music", "music/", "music"),
       ("Research", "research/", "research"), ("About", "about/", "about"), ("Anuj Budhwar", "anuj-budhwar/", "anuj-budhwar"), ("Contact", "contact/", "contact")]

def page(key, title, desc, body, depth=0, og_img="assets/img/og.jpg", extra_head="", jsonld="", exact_title=False, og_type="website"):
    P = "../" * depth
    path = "" if key == "index" else key + "/"
    canon = SITE_URL + "/" + path
    nav = "".join('<li><a href="%s%s"%s>%s</a></li>' % (P, href, ' aria-current="page"' if k == key else "", lbl) for lbl, href, k in NAV)
    full_title = title if (key == "index" or exact_title) else title + " · Desrein Studios"
    return f'''<!doctype html>
<html lang="en" class="no-js">
<head><script async src="https://www.googletagmanager.com/gtm.js?id=GTM-58T73CNF"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
{("<meta name=\"google-site-verification\" content=\"%s\">" % e(GSC_VERIFICATION)) if GSC_VERIFICATION else ""}
<meta name="theme-color" content="#05050b">
<meta name="author" content="Anuj Budhwar">
<link rel="canonical" href="{canon}">
<link rel="icon" href="{P}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="{P}assets/img/icon-192.png">
<link rel="icon" type="image/png" sizes="48x48" href="{P}assets/img/favicon-48.png">
<link rel="icon" type="image/png" sizes="32x32" href="{P}assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="{P}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{P}site.webmanifest">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Desrein Studios">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE_URL}/{og_img}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(full_title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE_URL}/{og_img}">
<link rel="preload" href="{P}assets/fonts/instrument-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{P}assets/fonts/instrument-serif.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{P}assets/css/style.css">
{extra_head}{jsonld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="nebula" aria-hidden="true"></div><canvas id="stars" aria-hidden="true"></canvas><div class="grain" aria-hidden="true"></div>
<header class="site"><div class="wrap nav">
  <a class="brand" href="{P}" aria-label="Desrein Studios, home"><img src="{P}assets/img/mark-256.png" width="38" height="38" alt=""><span>Desrein <b>Studios</b></span></a>
  <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="main-nav">{ico("menu")}</button>
  <nav class="main" id="main-nav" aria-label="Main"><ul>{nav}</ul></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site"><div class="wrap">
 <div class="foot">
  <div><a class="brand" href="{P}"><img src="{P}assets/img/mark-256.png" width="38" height="38" alt=""><span>Desrein <b>Studios</b></span></a>
   <p class="about-line">An independent studio based in Jaipur, India. Apps, games, stories and music, founded by Anuj Budhwar.</p></div>
  <div><h4>Explore</h4><ul>{"".join('<li><a href="%s%s">%s</a></li>' % (P, h, l) for l, h, k in NAV)}</ul></div>
  <div><h4>Legal &amp; privacy</h4><ul>{"".join('<li><a href="%s" rel="noopener">%s</a></li>' % (u, n) for n, u, d in LEGAL)}</ul></div>
  <div><h4>Elsewhere</h4><ul>
   <li><a href="{LINKS['linkedin']}" rel="noopener me">LinkedIn</a></li><li><a href="{LINKS['github']}" rel="noopener me">GitHub</a></li>
   <li><a href="{LINKS['instagram']}" rel="noopener me">Instagram</a></li><li><a href="{LINKS['spotify']}" rel="noopener me">Spotify</a></li>
   <li><a href="{LINKS['orcid']}" rel="noopener me">ORCID</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
 </div>
 <div class="legal"><span>© <span id="yr">2026</span> Anuj Budhwar. Desrein Studios is the individual developer brand of Anuj Budhwar, India. It is not a registered company.</span>
 <span>Medical tools are for study and decision support, not a substitute for clinical judgment.</span></div>
</div></footer>
<script src="{P}assets/js/main.js" defer></script>
</body></html>'''

def write(rel, content):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)

def rv(i=0): return "rv" + (" d%d" % i if i else "")

def badge(st): l, c = STATUS[st]; return '<span class="badge %s">%s</span>' % (c, l)

def trim(t, n=190):
    t = re.sub(r"\s+", " ", t).strip()
    if len(t) <= n: return t
    cut = t[:n]; m = max(cut.rfind(". "), cut.rfind("? "), cut.rfind("! "))
    return cut[:m + 1] if m > 90 else cut.rsplit(" ", 1)[0] + "…"

def vol_range(s):
    nums = [v["num"] for v in s["volumes"]]; lo, hi = min(nums), max(nums)
    return "%d books" % len(nums) if len(nums) > 1 and (hi - lo + 1 != len(nums) or lo != 1) else ("%d volumes" % len(nums) if len(nums) > 1 else "Standalone / Vol. 1")

def book_card(s, P, rail=False):
    v = s["volumes"][0]
    vc = ("%d volumes" % len(s["volumes"])) if len(s["volumes"]) > 1 else ("Vol. %d" % v["num"] if v["num"] != 1 else "Book 1")
    if s["id"] == "archmages-youngest-son":
        nums = [x["num"] for x in s["volumes"]]; vc = "Vol. %d–%d · %d books" % (min(nums), max(nums), len(nums))
    name = s["name"].replace("’", "'")
    return f'''<article class="book {rv()}"><div class="cover"><img src="{P}assets/img/books/{s["id"]}.webp" alt="Cover of {e(name)}, volume {v["num"]}" loading="lazy" width="360" height="540"></div>
<div class="info"><span class="vol">{vc}</span><h3>{e(name)}</h3>{"" if rail else "<p>%s</p>" % e(trim(s["blurb"]))}
<div class="go"><a class="btn sm" href="{v["url"]}" rel="noopener" aria-label="{e(name)} on Amazon (opens Amazon)">View on Amazon ↗</a></div></div></article>'''

# ============ HOME ============
SAMEAS = [LINKS["linkedin"], LINKS["spotify"], LINKS["instagram"], "https://www.amazon.com/stores/author/B0GR9YK4CC", LINKS["orcid"], LINKS["github"]]

def home():
    P = ""
    feats = [a for a in APPS if a["id"] in ("clincalc", "sagahearth", "shadowheist")]
    cards = ""
    for i, a in enumerate(feats):
        cards += f'''<article class="card {rv(i+1)}"><div class="app-top"><img src="assets/img/apps/{a["icon"]}" alt="" width="64" height="64" loading="lazy"><div><h3>{e(a["name"])}</h3><div class="sub">{e(a["sub"])}</div></div></div>
<p>{e(a["desc"])}</p><div style="margin-top:16px">{badge(a["status"])}</div></article>'''
    rail = "".join(book_card(s, P, True) for s in [next(x for x in SERIES if x["id"] == i) for i in FEATURED_BOOKS])
    tr = "".join(track_card(t, P) for t in TRACKS[:5])
    body = f'''
<section class="hero"><div class="wrap">
 <div class="hero-grid">
  <div>
   <span class="eyebrow">Independent studio · Jaipur, India</span>
   <h1><em>Desrein Studios</em>: apps, games, stories and music.</h1>
   <p class="lead">Desrein Studios is the independent brand of Anuj Budhwar. The studio designs clinical and utility apps, builds games, publishes dark fantasy, and releases original music.</p>
   <div class="btn-row"><a class="btn primary" href="apps/">Explore the work</a><a class="btn" href="about/">About the studio</a></div>
  </div>
  <div class="emblem" aria-hidden="true"><div class="glow"></div><div class="ring"></div><div class="ring r2"></div><img class="mark" src="assets/img/mark.png" alt="" width="256" height="256"></div>
 </div>
</div></section>

<section id="milo"><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">New · Desktop AI assistant</span><h2>Meet <em>MILO</em> — say “Hey Milo”, watch work get done.</h2></div><p>MILO lives on your Windows laptop and does tasks visibly in front of you — messages, music, posts, apps and pages — then shows proof. No fake “done”.</p></div>
 <div class="grid g3">
  <div class="card"><img src="milo/assets/milo-head.webp" alt="MILO robot assistant" loading="lazy" style="width:100%;border-radius:14px"><h3 style="margin-top:14px">Real voice, hands &amp; eyes</h3><p>“Hey Milo” wake word with patient 5-second listening, one pinned inbuilt voice, offline hearing, mouse/keyboard control, screen seeing and vision clicking on your command.</p></div>
  <div class="card"><img src="milo/assets/milo-mobile-app.webp" alt="MILO mobile app design preview — Home Chat, Live Remote, Task Queue" loading="lazy" style="width:100%;border-radius:14px"><h3 style="margin-top:14px">Mobile app v2.1.1 included</h3><p>Home Chat, Live Remote, Task Queue and Take Over Laptop in adaptive Sharp 1080p — pinch zoom, black-area touchpad, portrait/landscape. Same email on phone and laptop, no QR, no same Wi-Fi. App design preview; coming to Play Store.</p></div>
  <div class="card"><img src="milo/assets/milo-laptop.jpg" alt="MILO running on a Windows laptop — real screenshot" loading="lazy" style="width:100%;border-radius:14px"><h3 style="margin-top:14px">₹499 one-time · no monthly fee</h3><p>Launch offer 80% OFF — save ₹2,000 (regular ₹2,499). Personal access key for your email + one laptop, free mobile app, guided 2-minute setup. You bring your own AI key. Asks before spending, deleting or touching secret folders.</p></div>
 </div>
 <div class="btn-row" style="margin-top:22px"><a class="btn primary" href="milo/pay/">Get MILO — ₹499</a><a class="btn" href="milo/">See every feature in depth</a><a class="btn" href="downloads/MILO-2.1.1.zip" download>⬇ Android app v2.1.1</a><a class="btn" href="milo/#mobile">Mobile app</a><a class="btn" href="milo/#setup">Guided setup</a></div>
</div></section>

<section id="clone"><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">New · Android app</span><h2>Desrein <em>Clone</em> v1.1.0 — run multiple accounts.</h2></div><p>Separate copies of your apps, each in its own space, with a Private Vault, Calculator Disguise, per-clone privacy and home screen shortcuts.</p></div>
 <div class="grid g3">
  <div class="card"><img src="clone/assets/icon.svg" alt="Desrein Clone app icon" width="96" height="96" loading="lazy" style="border-radius:22px;border:1px solid var(--line)"><h3 style="margin-top:14px">Multiple accounts</h3><p>Clone messengers, social apps and games and sign in to a different account in each clone. Pin any clone to your home screen.</p></div>
  <div class="card"><h3>Private &amp; disguised</h3><p>Private Vault for photos and videos, App Lock with PIN or biometrics, Calculator Disguise, and per-clone Device ID and notification privacy.</p></div>
  <div class="card"><h3>Free to download · Pro from ₹49</h3><p>Direct edition with 2 free clones and Pro license keys (Monthly ₹49, Yearly ₹299, Lifetime ₹499), or the 100% free ad-supported edition. Android 64-bit.</p></div>
 </div>
 <div class="btn-row" style="margin-top:22px"><a class="btn primary" href="clone/#download">⬇ Download Desrein Clone</a><a class="btn" href="clone/#pricing">Pro plans</a><a class="btn" href="clone/privacy/">Privacy policy</a></div>
</div></section>

<section><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">What the studio makes</span><h2>Four disciplines, <em>one brand.</em></h2></div><p>Desrein Studios works across software, games, publishing and music, from Jaipur, India.</p></div>
 <div class="grid g4">
  <div class="card {rv(1)}"><div class="ico">{ico("app")}</div><h3>Apps &amp; tools</h3><p>Clinical calculators, study tools and on-device utilities for pharmacy students and everyday use.</p></div>
  <div class="card {rv(2)}"><div class="ico">{ico("game")}</div><h3>Games</h3><p>Stealth, shooters and platformers designed with varied mechanics and lasting difficulty.</p></div>
  <div class="card {rv(3)}"><div class="ico">{ico("book")}</div><h3>Stories</h3><p>Dark cultivation and progression fantasy, published in rapid-release series. {TOTAL_BOOKS} books on Kindle to date.</p></div>
  <div class="card {rv(3)}"><div class="ico">{ico("music")}</div><h3>Music</h3><p>Hindi-English fusion, R&amp;B and dark atmospheric pop, with emotional vocals and cinematic production.</p></div>
 </div>
</div></section>

<section><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">Featured</span><h2>Apps &amp; games in <em>closed testing.</em></h2></div><a class="btn" href="apps/">All products →</a></div>
 <div class="grid g3">{cards}</div>
 <p class="note {rv()}" style="margin-top:18px">These titles are in Google Play closed testing. Public store listings will be linked here when they go live.</p>
</div></section>

<section><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">Publishing</span><h2>Dark fantasy on <em>Kindle.</em></h2></div><a class="btn" href="books/">All series →</a></div>
 <div class="rail">{rail}</div>
</div></section>

<section><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">Music</span><h2>Original <em>singles.</em></h2></div><a class="btn" href="music/">All singles →</a></div>
 <div class="tracks five">{tr}</div>
</div></section>

<section><div class="wrap"><div class="cta {rv()}">
 <span class="eyebrow">The studio</span>
 <h2>Founded and run by <em><a href="anuj-budhwar/">Anuj Budhwar</a>.</em></h2>
 <p class="lead">A registered pharmacist and Pharm.D intern at NIMS Hospital, Jaipur, and the founder of Desrein Studios.</p>
 <div class="btn-row"><a class="btn primary" href="anuj-budhwar/">About Anuj Budhwar</a><a class="btn" href="about/">About the studio</a><a class="btn" href="contact/">Contact</a></div>
</div></div></section>'''
    ld = {"@context": "https://schema.org", "@graph": [
      {"@type": "Organization", "@id": SITE_URL + "/#organization", "name": "Desrein Studios", "alternateName": "Desrein",
       "url": SITE_URL + "/", "logo": {"@type": "ImageObject", "url": SITE_URL + "/assets/img/logo.png", "width": 512, "height": 512},
       "image": SITE_URL + "/assets/img/logo.png", "email": EMAIL,
       "address": {"@type": "PostalAddress", "addressLocality": "Jaipur", "addressRegion": "Rajasthan", "addressCountry": "IN"},
       "founder": {"@id": SITE_URL + "/anuj-budhwar/#person"},
       "sameAs": SAMEAS},
      {"@type": "Person", "@id": SITE_URL + "/anuj-budhwar/#person", "name": "Anuj Budhwar",
       "jobTitle": "Pharm.D, App Developer and Author",
       "worksFor": {"@id": SITE_URL + "/#organization"},
       "url": SITE_URL + "/anuj-budhwar/", "image": SITE_URL + "/assets/img/anuj-budhwar.jpg", "email": EMAIL,
       "address": {"@type": "PostalAddress", "addressLocality": "Jaipur", "addressRegion": "Rajasthan", "addressCountry": "IN"},
       "sameAs": SAMEAS},
      {"@type": "WebSite", "@id": SITE_URL + "/#website", "name": "Desrein Studios", "alternateName": "Desrein",
       "url": SITE_URL + "/", "publisher": {"@id": SITE_URL + "/#organization"}, "inLanguage": "en"},
    ]}
    ld = '<script type="application/ld+json">%s</script>' % _json.dumps(ld, ensure_ascii=False)
    write("index.html", page("index", "Desrein Studios — MILO Voice AI for Windows, Apps, Books & Music by Anuj Budhwar",
        "Desrein Studios by Anuj Budhwar: MILO, a voice AI assistant for Windows with phone laptop takeover, plus apps, games, books and music from Jaipur, India.", body, 0, og_img=PROFILE_OG, jsonld=ld))

def track_card(t, P):
    f = os.path.basename(t["coverFile"]).replace(".jpg", ".webp")
    return f'''<a class="track {rv()}" href="{t["url"]}" rel="noopener" aria-label="Play {e(t["title"])} on Spotify (opens Spotify)"><div class="art"><img src="{P}assets/img/music/{f}" alt="Cover art for {e(t["title"])}" loading="lazy" width="400" height="400"><span class="play">{ico("play")}</span></div><b>{e(t["title"].title() if t["title"].isupper() else t["title"])}</b><span>{t["year"]} · {t["duration"]}</span></a>'''

# ============ APPS ============
def app_card(a, compact=False):
    P = "../"
    shots = ""
    has_shots = a.get("shots") and not compact
    cls = "app " + ("has-shots" if has_shots else "compact")
    if has_shots:
        shots = '<div class="shots" tabindex="0" role="group" aria-label="%s screenshots">%s</div>' % (e(a["name"]), "".join(
            '<img src="%sassets/img/apps/%s" alt="%s screenshot %d" loading="lazy">' % (P, s, e(a["name"]), i + 1) for i, s in enumerate(a["shots"])))
    if a.get("icon"):
        top = '<img src="%sassets/img/apps/%s" alt="" width="64" height="64" loading="lazy">' % (P, a["icon"])
    else:
        top = '<div class="tile" style="background:linear-gradient(135deg,#3a2f8f,#1b6d86)" aria-hidden="true">%s</div>' % e(a["name"][0])
    facts = "".join("<li>%s</li>" % e(f) for f in a.get("facts", []))
    links = "".join('<a class="%s" href="%s" rel="noopener">%s</a>' % (c, u, l) for l, u, c in a.get("links", []))
    extra = "" if compact else (
        ("<ul class='facts'>%s</ul>" % facts if facts else "") +
        ("<p class='note'>%s</p>" % e(a["note"]) if a.get("note") else "") +
        ("<div class='btn-row'>%s</div>" % links if links else "")
    )
    return f'''<article class="{cls} {rv()}" id="{a["id"]}" data-cat="{a["status"]}">
<div class="app-body"><div class="app-top">{top}<div><h3>{e(a["name"])}</h3><div class="sub">{e(a["sub"])}</div></div></div>
<div style="margin-bottom:14px">{badge(a["status"])}</div><p>{e(a["desc"])}</p>
{extra}</div>{shots}</article>'''

def apps():
    test = [a for a in APPS if a["status"] == "test"]
    dev = [a for a in APPS if a["status"] == "dev"]
    proto = [a for a in APPS if a["status"] == "proto"]
    legal = "".join(f'<li><a href="{u}" rel="noopener"><span>{n}<br><small>{d}</small></span><span aria-hidden="true">↗</span></a></li>' for n, u, d in LEGAL)
    body = f'''
<div class="page-hero"><div class="wrap"><span class="eyebrow">Apps &amp; games</span><h1>Products, labelled by <em>status.</em></h1>
<p class="lead">Closed-testing and in-development work is listed in full. Earlier prototypes appear in a short lab strip. Public Play Store links will be added when titles go live.</p></div></div>
<section style="padding-top:40px"><div class="wrap">
<div class="filters" role="group" aria-label="Filter by status"><button aria-pressed="true" data-f="all">All</button><button aria-pressed="false" data-f="test">Closed testing</button><button aria-pressed="false" data-f="dev">In development</button><button aria-pressed="false" data-f="proto">In the lab</button></div>

<div data-group style="margin-bottom:70px">
 <div class="sec-head"><div><h2 style="font-size:clamp(30px,4vw,44px)">Closed testing</h2></div><p>On Google Play for selected testers. Tester access is available by request.</p></div>
 <div class="apps">{"".join(app_card(a) for a in test)}</div>
</div>

<div data-group style="margin-bottom:70px">
 <div class="sec-head"><div><h2 style="font-size:clamp(30px,4vw,44px)">In development</h2></div><p>Active builds that have not yet shipped.</p></div>
 <div class="apps">{"".join(app_card(a) for a in dev)}</div>
</div>

<div data-group class="lab-strip" style="margin-bottom:70px">
 <div class="sec-head"><div><span class="eyebrow">In the lab</span><h2 style="font-size:clamp(30px,4vw,44px)">Prototypes</h2></div><p>Early, playable or clickable work still being shaped.</p></div>
 <div class="grid g2 lab-grid">{"".join(app_card(a, compact=True) for a in proto)}</div>
</div>

<div id="clone" style="margin-bottom:70px">
 <div class="sec-head"><div><span class="eyebrow">Direct download</span><h2 style="font-size:clamp(30px,4vw,44px)">Desrein Clone</h2></div><p>Android app cloner for multiple accounts, v1.1.0. Available as a direct APK from this site.</p></div>
 <div class="grid g2">
  <div class="card"><div class="app-top" style="display:flex;gap:16px;align-items:center"><img src="../clone/assets/icon.svg" alt="" width="64" height="64" style="border-radius:16px"><div><h3>Desrein Clone v1.1.0</h3><div class="sub">Multiple accounts · Private Vault · Calculator Disguise · Home screen shortcuts</div></div></div>
  <p style="margin-top:14px">Run separate copies of your apps, each with its own space, name and logo. Free to download; Pro unlocks unlimited clones and per-clone privacy tools.</p>
  <div class="btn-row" style="justify-content:flex-start"><a class="btn primary" href="../clone/#download">Download APK</a><a class="btn" href="../clone/#pricing">Pro plans</a><a class="btn" href="../clone/privacy/">Privacy policy</a></div></div>
 </div>
</div>

<div id="legal" class="{rv()}"><div class="sec-head"><div><span class="eyebrow">Legal &amp; privacy</span><h2 style="font-size:clamp(30px,4vw,44px)">Policies for every app</h2></div><p>Privacy policies, terms and account-deletion pages for titles in testing.</p></div>
<ul class="linklist" style="max-width:760px">{legal}</ul></div>
</div></section>'''
    write("apps/index.html", page("apps", "Apps & Games", "Apps and games by Desrein Studios: ClinCalc, Sagahearth, Shadow Heist, PDF Merger, PicScale, Companion and more, each labelled with its real status.", body, 1))

# ============ BOOKS ============
def books():
    P = "../"
    ser = sorted(SERIES, key=lambda s: -len(s["volumes"]))
    cards = "".join(book_card(s, P) for s in ser)
    wide = ""
    for w in WIDE:
        wide += f'''<article class="card feature-book {rv()}"><img src="{P}assets/img/books/{w["img"]}" alt="Cover of {e(w["title"])}, {e(w["sub"])}" width="220" height="352" loading="lazy">
<div><span class="badge b-soon">Coming December 2026</span><h3 style="margin-top:12px">{e(w["title"])}</h3><div class="vol" style="font-family:var(--mono);font-size:12px;color:var(--cyan);letter-spacing:.1em;text-transform:uppercase;margin-bottom:12px">{e(w["sub"])}</div><blockquote>{e(w["quote"])}</blockquote></div></article>'''
    body = f'''
<div class="page-hero"><div class="wrap"><span class="eyebrow">Books</span><h1>Dark fantasy, published at <em>scale.</em></h1>
<p class="lead">Forgotten heirs, second chances, stolen skills, void emperors, bloodlines and blades. {TOTAL_BOOKS} books are listed on Kindle and Kindle Unlimited, largely as weak-to-strong serials. Titles also appear under the pen name Nyxar Black.</p>
<div class="btn-row"><a class="btn primary" href="#series">Browse the series</a><a class="btn" href="#wide">Coming wide</a></div></div></div>
<section id="wide" style="padding-bottom:20px"><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">Forthcoming</span><h2>The first series beyond <em>Kindle Unlimited.</em></h2></div><p>The Graveborn Emperor and The Last Heretic King are going wide in December 2026. Store links will be added when they go live.</p></div>
 <div class="grid g2">{wide}</div></div></section>
<section id="series"><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">The catalogue</span><h2>{len(SERIES)} series on <em>Amazon.</em></h2></div><p>Each link opens the first volume listed on Amazon. Book counts are listed volumes from the studio catalogue, not sales figures.</p></div>
 <div class="series">{cards}</div>
 <p class="note" style="margin-top:28px">Also published under Nyxar Black: Ascension: The Last Marked (Ascension Saga, Book 1, March 2026) and Perfect Stranger (March 2026).</p>
</div></section>'''
    write("books/index.html", page("books", "Books", "Dark cultivation and progression fantasy from Desrein Studios and Anuj Budhwar: The Eternal Bloodline, The Revenant Knight, Archmage's Youngest Son and more. 117 books on Kindle.", body, 1))

# ============ MUSIC ============
def music():
    P = "../"
    tr = "".join(track_card(t, P) for t in TRACKS)
    body = f'''
<div class="page-hero"><div class="wrap"><span class="eyebrow">Music</span><h1>Hindi-English, dark and <em>cinematic.</em></h1>
<p class="lead">Modern Indian pop with R&amp;B influence, emotional male vocals, a bass-heavy low end and atmospheric synths. {len(TRACKS)} singles are available on Spotify.</p>
<div class="btn-row"><a class="btn primary" href="{LINKS["spotify"]}" rel="noopener">Open the Spotify artist page ↗</a></div></div></div>
<section style="padding-top:40px"><div class="wrap"><div class="tracks">{tr}</div></div></section>'''
    write("music/index.html", page("music", "Music", "Singles from Desrein Studios and Anuj Budhwar: Hindi-English fusion, R&B and dark atmospheric pop. Listen on Spotify.", body, 1))

# ============ RESEARCH ============
def research():
    certs = "".join(f'<li class="{rv()}"><time>{d}</time><div><h3>{e(n)}</h3><p>{e(o)}</p></div></li>' for n, o, d in CERTS)
    body = f'''
<div class="page-hero"><div class="wrap"><span class="eyebrow">Research</span><h1>Evidence <em>first.</em></h1>
<p class="lead">Research at Desrein Studios is led by the founder, Anuj Budhwar, a Pharm.D intern. This page lists only documented work: one manuscript in preparation, clinical tools built on published sources, and related training.</p></div></div>
<section style="padding-top:40px"><div class="wrap">
 <div class="grid g2">
  <article class="card {rv(1)}"><div class="ico">{ico("flask")}</div><span class="badge b-dev">Manuscript in preparation</span>
   <h3 style="margin-top:14px">Artificial Intelligence in Pharmacovigilance: a scoping review</h3>
   <p>Anuj Budhwar is the lead author. The manuscript is being prepared for <em>Therapeutic Advances in Drug Safety</em>. It has not been submitted or published, so no paper is linked yet. AI assistance will be disclosed wherever a journal or university requires it.</p></article>
  <article class="card {rv(2)}"><div class="ico">{ico("app")}</div><span class="badge b-test">Applied work</span>
   <h3 style="margin-top:14px">ClinCalc: calculators grounded in sources</h3>
   <p>Every calculator in ClinCalc shows its formula and the published source it comes from. Oncology dosing tools follow references such as HOPA 2018 dose banding and standard Calvert, BSA and TLS criteria.</p></article>
 </div>
 <div class="sec-head" style="margin-top:80px"><div><span class="eyebrow">Interests</span><h2 style="font-size:clamp(30px,4vw,44px)">Areas of study</h2></div></div>
 <ul class="chips {rv()}">{"".join("<li>%s</li>" % x for x in ["Pharmacovigilance and ADR monitoring","Pharmacoepidemiology","Drug utilization","Clinical pharmacy","Pharmacoeconomics","Sepsis","Chronic kidney disease","Diabetes","KAP studies","Cohort, case-control and cross-sectional designs","Meta-analysis"])}</ul>
 <div class="sec-head" style="margin-top:80px"><div><span class="eyebrow">Training</span><h2 style="font-size:clamp(30px,4vw,44px)">Certificates and workshops</h2></div></div>
 <ul class="timeline">{certs}</ul>
 <div class="btn-row" style="margin-top:20px"><a class="btn" href="{LINKS["orcid"]}" rel="noopener me">ORCID 0009-0000-3639-3326 ↗</a></div>
</div></section>'''
    write("research/index.html", page("research", "Research", "Research from Desrein Studios and Anuj Budhwar: an AI in pharmacovigilance scoping review in preparation, plus clinical tools built on published sources.", body, 1))

# ============ ABOUT ============
def about():
    P = "../"
    stl = "".join(f'<li class="{rv()}"><time>{d}</time><div><h3>{e(t)}</h3><p>{e(x)}</p></div></li>' for d, t, x in STUDIO_TIMELINE)
    ftl = "".join(f'<li class="{rv()}"><time>{d}</time><div><h3>{e(t)}</h3><p>{e(x)}</p></div></li>' for d, t, x in FOUNDER_TIMELINE)
    vals = ""
    for i, (t, d) in enumerate(VALUES):
        vals += f'<article class="card {rv(i+1)}"><h3>{e(t)}</h3><p>{e(d)}</p></article>'
    shipped = [
        ("ClinCalc", "apps/#clincalc", "Clinical calculators and an offline interaction checker. Closed testing."),
        ("Sagahearth", "apps/#sagahearth", "Android novel-writing studio. Closed testing."),
        ("Shadow Heist", "apps/#shadowheist", "Stealth heist game. Closed testing."),
        ("PDF Merger", "apps/#pdfmerger", "On-device merge and split. Closed testing."),
        ("PicScale", "apps/#picscale", "On-device photo and video compression. Closed testing."),
        ("Companion, PharmaQ, PharmaLearn", "apps/", "In development."),
        (f"{TOTAL_BOOKS} Kindle books", "books/", "Dark fantasy and progression series, including The Eternal Bloodline."),
        (f"{len(TRACKS)} Spotify singles", "music/", "Hindi-English and dark atmospheric pop."),
    ]
    ship = "".join(f'<li><a href="{P}{h}"><strong>{e(n)}</strong><span>{e(d)}</span></a></li>' for n, h, d in shipped)
    body = f'''
<div class="page-hero"><div class="wrap">
 <span class="eyebrow">About</span>
 <h1>About <em>Desrein Studios.</em></h1>
 <p class="lead">An independent studio based in Jaipur, India, founded and run by Anuj Budhwar. Desrein Studios is an individual developer brand, not a registered company.</p>
</div></div>

<section style="padding-top:40px"><div class="wrap"><div class="prose">
<p>Desrein Studios is the name under which Anuj Budhwar designs, builds and publishes software, games, books and music. The studio is based in Jaipur, where he is completing a Pharm.D (Post Baccalaureate) internship at NIMS Hospital. There is no separate office and no registered company behind the brand.</p>
<p>The work spans four areas. In software, the studio builds clinical study tools and on-device utilities, now in Google Play closed testing, alongside AI and pharmacy products still in development. In games, a stealth title is in closed testing, and earlier prototypes continue in the lab. In publishing, it has listed {TOTAL_BOOKS} books on Kindle and Kindle Unlimited, with two new series going wide in December 2026. In music, twelve singles are available on Spotify.</p>
</div>

<div class="sec-head" style="margin-top:80px"><div><span class="eyebrow">Mission</span><h2>What the studio is <em>for.</em></h2></div></div>
<div class="prose" style="margin:0">
<p>Desrein Studios exists to ship finished work: tools that pharmacy and medical students can actually use, games that stay demanding, stories written at serial pace, and music that carries a clear mood. Clinical products are built as decision support, with formulas and sources shown, never as a substitute for professional judgment or the full prescribing information.</p>
</div>

<div class="sec-head" style="margin-top:80px"><div><span class="eyebrow">Principles</span><h2>How the work is <em>done.</em></h2></div></div>
<div class="grid g2">{vals}</div>

<div class="sec-head" style="margin-top:80px"><div><span class="eyebrow">Shipped and in progress</span><h2>What the studio has <em>made.</em></h2></div></div>
<ul class="shipped {rv()}">{ship}</ul>

<div class="sec-head" style="margin-top:80px"><div><span class="eyebrow">Studio timeline</span><h2>Selected <em>milestones.</em></h2></div><p>Dates are those that can be documented.</p></div>
<ul class="timeline">{stl}</ul>
</div></section>

<section class="founder" id="founder"><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">Founder</span><h2>Anuj Budhwar, the pharmacist who <em>builds.</em></h2></div></div>
 <div class="founder-grid">
  <figure class="portrait {rv()}">
   <picture>
    <source type="image/webp" srcset="{P}assets/img/founder.webp">
    <img src="{P}assets/img/founder.jpg" alt="Anuj Budhwar, founder of Desrein Studios, in side profile" width="800" height="1000">
   </picture>
   <figcaption>Anuj Budhwar, founder. <a href="{P}anuj-budhwar/">Profile →</a></figcaption>
  </figure>
  <div class="prose founder-bio">
<p>Anuj Budhwar is a registered pharmacist, a Pharm.D (Post Baccalaureate) intern, and the founder of Desrein Studios. He is based in Jaipur, Rajasthan, and is originally from Rohtak, Haryana.</p>
<p>He completed his 10th and 12th examinations at Delhi Public School under the CBSE board, both in First Division, and earned a Bachelor of Pharmacy from Baba Mastnath University, Rohtak, from 2019 to 2023, also in First Division. He is registered with the Haryana State Pharmacy Council. Since June 2026 he has been a clinical pharmacy intern at NIMS Hospital, Jaipur, on a Pharm.D (Post Baccalaureate) programme at NIMS Institute of Pharmacy, NIMS University Rajasthan, with expected completion in May 2027. Coursework has been completed in First Division. By November 2026 he had finished two-month rotations in the Medical Intensive Care Unit, Oncology, and Obstetrics and Gynaecology. His hospital work has included medication therapy review, drug utilization evaluation, adverse drug reaction monitoring and evidence-based dosing verification.</p>
<p>In software, he directs product architecture, clinical and domain specification, AI-assisted development and review, automated testing, and Google Play Console releases. Titles now in closed testing include ClinCalc: Pharmacy &amp; Med Study, an Android clinical and oncology calculator with an offline FDA-label drug interaction checker; Sagahearth, an Android novel-writing studio; Shadow Heist, a Godot stealth game; PDF Merger; and PicScale. Companion, PharmaQ and PharmaLearn are in active development.</p>
<p>As an author he writes dark cultivation and progression fantasy for Kindle and Kindle Unlimited, including The Eternal Bloodline, the Void Sovereign Saga, Blade Emperor's Forgotten Heir, The Revenant Knight and related series — {TOTAL_BOOKS} listed volumes in all. He also publishes under the pen name Nyxar Black. In December 2026, The Graveborn Emperor and The Last Heretic King are going wide, the first of his series to be distributed beyond Kindle Unlimited.</p>
<p>As a music artist he releases Hindi-English fusion and dark atmospheric pop. Twelve singles are available on Spotify. His research interests include pharmacovigilance, pharmacoepidemiology, drug utilization, pharmacoeconomics, sepsis, chronic kidney disease, diabetes and KAP studies. He is lead author of a scoping review on artificial intelligence in pharmacovigilance, in preparation for <em>Therapeutic Advances in Drug Safety</em>. His ORCID iD is 0009-0000-3639-3326.</p>
  </div>
 </div>

 <div class="sec-head" style="margin-top:80px"><div><span class="eyebrow">Education &amp; licence</span><h2>Professional <em>background.</em></h2></div></div>
 <ul class="timeline">{ftl}</ul>
 <ul class="chips" style="margin-top:28px">
  <li>Registered Pharmacist, Haryana State Pharmacy Council</li>
  <li>Pharm.D (PB), NIMS — expected May 2027</li>
  <li>B.Pharm, Baba Mastnath University, 2019–2023</li>
  <li>10th and 12th, Delhi Public School (CBSE)</li>
 </ul>
</div></section>

<section><div class="wrap"><div class="cta {rv()}"><h2>Work with the <em>studio.</em></h2><p class="lead">Testing access, publishing enquiries, research correspondence or collaboration can be sent through the contact page.</p>
<div class="btn-row"><a class="btn primary" href="{P}contact/">Contact</a><a class="btn" href="{P}apps/">See the products</a></div></div></div></section>'''
    write("about/index.html", page("about", "About", "Desrein Studios is the independent brand of Anuj Budhwar, a registered pharmacist and Pharm.D intern in Jaipur: apps, games, dark fantasy books and music.", body, 1))


# ============ ANUJ BUDHWAR (profile) ============
AMAZON_AUTHOR = "https://www.amazon.com/stores/Anuj-Budhwar/author/B0GR9YK4CC"
HEADSHOT = "assets/img/anuj-budhwar.jpg"
HEADSHOT_WEBP = "assets/img/anuj-budhwar.webp"
PROFILE_OG = "assets/img/anuj-budhwar-og.jpg"

PROFILE_FAQ = [
 ("Who is Anuj Budhwar?",
  "Anuj Budhwar is a registered pharmacist and Pharm.D (Post Baccalaureate) intern based in Jaipur, India, and the founder of Desrein Studios. He builds Android apps and games, writes dark cultivation and progression fantasy novels for Kindle Unlimited, and releases Hindi-English music."),
 ("What does Anuj Budhwar do?",
  "Alongside clinical pharmacy training, Anuj runs Desrein Studios, where he builds apps such as ClinCalc and Sagahearth and the game Shadow Heist. He also writes and publishes novels and releases music on Spotify."),
 ("What has Anuj Budhwar written?",
  "Anuj has about 117 Kindle Unlimited books across 10 series of dark cultivation and progression fantasy, including The Eternal Bloodline, Void Sovereign\u2019s Forgotten Son, Blade Emperor\u2019s Forgotten Heir, The Cultivator Who Could Steal Skills, The Ascendant Blade and The Revenant Knight."),
 ("What music has Anuj Budhwar released?",
  "Anuj releases Hindi-English fusion, modern Indian pop and dark R&amp;B. His tracks include \u201cAgar Main Baat Karun\u201d, \u201cDon\u2019t Disappear\u201d, \u201cAfter Midnight\u201d, \u201cVelvet Venom\u201d and \u201cNakhre\u201d."),
 ("What apps has Anuj Budhwar built?",
  "His apps include ClinCalc, a set of clinical calculators for pharmacy and medical study, and Sagahearth, an Android novel-writing studio. He also made the game Shadow Heist. These are currently in Google Play closed testing."),
 ("How can Anuj Budhwar be contacted?",
  "Enquiries about collaboration, testing access, publishing or research can be sent through the contact page on this site or by email to Desreinstudios@gmail.com."),
]

def profile():
    import json as _json
    P = "../"
    url = SITE_URL + "/anuj-budhwar/"
    same = list(SAMEAS)
    series_ids = ["eternal-bloodline", "void-sovereign-saga", "blade-emperor-forgotten-heir", "revenant-knight"]
    ser = [next(x for x in SERIES if x["id"] == i) for i in series_ids]
    labels = {"void-sovereign-saga": "Void Sovereign\u2019s Forgotten Son"}
    rail = "".join(book_card(dict(x, name=labels.get(x["id"], x["name"])), P, True) for x in ser)
    want = ["AGAR MAIN BAAT KARUN", "DON'T DISAPPEAR", "After Midnight", "VELVET VENOM", "NAKHRE"]
    tr = "".join(track_card(next(t for t in TRACKS if t["title"] == w), P) for w in want)
    apps_list = [
        ("ClinCalc", "apps/#clincalc", "Clinical calculators and a pharmacy toolkit for pharmacy and medical study. Closed testing."),
        ("Sagahearth", "apps/#sagahearth", "An Android novel-writing studio for planning, drafting and exporting books. Closed testing."),
        ("Shadow Heist", "apps/#shadowheist", "A stealth heist game. Closed testing."),
    ]
    ship = "".join('<li><a href="%s%s"><strong>%s</strong><span>%s</span></a></li>' % (P, h, n, e(d)) for n, h, d in apps_list)
    faq_html = "".join('<details class="faq-item"%s><summary><h3>%s</h3></summary><p>%s</p></details>' % (" open" if i == 0 else "", q, a) for i, (q, a) in enumerate(PROFILE_FAQ))
    body = f'''
<div class="page-hero"><div class="wrap">
 <span class="eyebrow">Founder \u00b7 Developer \u00b7 Author \u00b7 Music artist</span>
 <h1>Anuj Budhwar</h1>
 <p class="lead">Anuj Budhwar is a registered pharmacist and Pharm.D (Post Baccalaureate) intern in Jaipur, India, and the founder of Desrein Studios. He builds Android apps and games, writes dark cultivation and progression fantasy for Kindle Unlimited, and releases Hindi-English music.</p>
</div></div>

<section class="founder" id="person" style="padding-top:40px"><div class="wrap">
 <div class="founder-grid">
  <figure class="portrait headshot {rv()}">
   <picture>
    <source type="image/webp" srcset="{P}{HEADSHOT_WEBP}">
    <img src="{P}{HEADSHOT}" alt="Anuj Budhwar" width="800" height="800">
   </picture>
   <figcaption>Anuj Budhwar</figcaption>
  </figure>
  <div class="prose founder-bio">
   <h2 id="about" style="margin-top:0">About <em>Anuj Budhwar</em></h2>
   <p>Anuj Budhwar is based in Jaipur, Rajasthan, and is originally from Rohtak, Haryana. He earned a Bachelor of Pharmacy from Baba Mastnath University, Rohtak (2019\u20132023) and is registered with the Haryana State Pharmacy Council. Since June 2026 he has been a clinical pharmacy intern at NIMS Hospital, Jaipur, on a Pharm.D (Post Baccalaureate) programme, with completion expected in May 2027.</p>
   <p>Alongside clinical training, he runs <a href="{P}">Desrein Studios</a>, his independent studio for apps, games, books and music. As a Pharm.D student and researcher, a developer, a novelist and a music artist, he builds most of his work himself, from clinical tools and Android apps to serial novels and songs.</p>
  </div>
 </div>
</div></section>

<section><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">Pharmacy &amp; research</span><h2 id="research">Clinical pharmacy and <em>research.</em></h2></div><a class="btn" href="{P}research/">Research \u2192</a></div>
 <div class="prose" style="margin:0">
  <p>During his hospital rotations in the Medical Intensive Care Unit, Oncology, and Obstetrics and Gynaecology, Anuj\u2019s work included medication therapy review, drug utilization evaluation, adverse drug reaction monitoring and dosing verification. His research interests include pharmacovigilance, pharmacoepidemiology, drug utilization, pharmacoeconomics, sepsis, chronic kidney disease and diabetes. He is the lead author of a scoping review on artificial intelligence in pharmacovigilance, currently in preparation.</p>
 </div>
 <div class="btn-row" style="margin-top:20px"><a class="btn" href="{LINKS["orcid"]}" rel="noopener me">ORCID 0009-0000-3639-3326 \u2197</a></div>

 <div class="sec-head" style="margin-top:80px"><div><span class="eyebrow">Apps &amp; games</span><h2 id="apps">Android apps and <em>games.</em></h2></div><a class="btn" href="{P}apps/">All products \u2192</a></div>
 <p class="prose" style="margin:0 0 24px">Anuj builds Android apps for pharmacy and medical students and for writers, along with games. <strong>ClinCalc</strong> brings clinical calculators together for pharmacy and medical study. <strong>Sagahearth</strong> is a novel-writing studio for Android that helps authors plan, draft and export their books. <strong>Shadow Heist</strong> is a stealth heist game. These titles are currently in Google Play closed testing.</p>
 <ul class="shipped {rv()}">{ship}</ul>
</div></section>

<section><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">Books</span><h2 id="books">Novelist on <em>Kindle Unlimited.</em></h2></div><a class="btn" href="{P}books/">All series \u2192</a></div>
 <p class="prose" style="margin:0 0 24px">Anuj writes rapid-release dark cultivation and progression fantasy for Kindle Unlimited: weak-to-strong serials about forgotten heirs, second chances, stolen skills, void emperors, bloodlines, blades and revenge. He has about {TOTAL_BOOKS} books across 10 series, including The Eternal Bloodline, Void Sovereign\u2019s Forgotten Son, Blade Emperor\u2019s Forgotten Heir, The Cultivator Who Could Steal Skills, The Ascendant Blade and The Revenant Knight. He also publishes under the pen name Nyxar Black.</p>
 <div class="rail">{rail}</div>
 <div class="btn-row" style="margin-top:24px"><a class="btn primary" href="{AMAZON_AUTHOR}" rel="noopener me">Amazon author page \u2197</a></div>
</div></section>

<section><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">Music</span><h2 id="music">Music <em>artist.</em></h2></div><a class="btn" href="{P}music/">All singles \u2192</a></div>
 <p class="prose" style="margin:0 0 24px">As a music artist, Anuj releases Hindi-English fusion, modern Indian pop and R&amp;B with a dark, atmospheric sound. His tracks include \u201cAgar Main Baat Karun\u201d, \u201cDon\u2019t Disappear\u201d, \u201cAfter Midnight\u201d, \u201cVelvet Venom\u201d and \u201cNakhre\u201d.</p>
 <div class="tracks five">{tr}</div>
 <div class="btn-row" style="margin-top:24px"><a class="btn primary" href="{LINKS["spotify"]}" rel="noopener me">Spotify artist page \u2197</a></div>
</div></section>

<section><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">FAQ</span><h2 id="faq">Frequently asked <em>questions.</em></h2></div></div>
 <div class="faq">{faq_html}</div>
</div></section>

<section><div class="wrap">
 <div class="sec-head"><div><span class="eyebrow">Elsewhere</span><h2>Find Anuj Budhwar <em>online.</em></h2></div></div>
 <ul class="linklist" style="max-width:760px">
  <li><a href="{LINKS["linkedin"]}" rel="noopener me"><span>LinkedIn</span><small>DrAnujBudhwar \u2197</small></a></li>
  <li><a href="{LINKS["instagram"]}" rel="noopener me"><span>Instagram</span><small>@dranujbudhwar \u2197</small></a></li>
  <li><a href="{LINKS["spotify"]}" rel="noopener me"><span>Spotify</span><small>music \u2197</small></a></li>
  <li><a href="{AMAZON_AUTHOR}" rel="noopener me"><span>Amazon</span><small>author page \u2197</small></a></li>
  <li><a href="{LINKS["github"]}" rel="noopener me"><span>GitHub</span><small>anujbudhwar455-png \u2197</small></a></li>
  <li><a href="{LINKS["orcid"]}" rel="noopener me"><span>ORCID</span><small>research \u2197</small></a></li>
 </ul>
</div></section>

<section><div class="wrap"><div class="cta {rv()}"><h2>Get in <em>touch.</em></h2><p class="lead">For collaborations, tester access, publishing or research correspondence, use the contact page.</p>
<div class="btn-row"><a class="btn primary" href="{P}contact/">Contact</a><a class="btn" href="{P}about/">About Desrein Studios</a></div></div></div></section>'''
    strip = lambda t: html.unescape(re.sub(r"<[^>]+>", "", t))
    ld = {
      "@context": "https://schema.org",
      "@graph": [
        {"@type": "ProfilePage", "@id": url + "#profilepage", "url": url, "name": "Anuj Budhwar \u2013 Pharm.D, App Developer, Author & Music Artist",
         "mainEntity": {"@id": url + "#person"},
         "primaryImageOfPage": {"@type": "ImageObject", "url": SITE_URL + "/" + HEADSHOT, "width": 800, "height": 800, "caption": "Anuj Budhwar"}},
        {"@type": "Person", "@id": url + "#person", "name": "Anuj Budhwar", "alternateName": "anujbudhwar",
         "jobTitle": "Pharm.D, App Developer and Author",
         "description": "Registered pharmacist, Pharm.D (Post Baccalaureate) intern and founder of Desrein Studios; Android app developer, author of dark cultivation and progression fantasy, and music artist.",
         "image": {"@type": "ImageObject", "url": SITE_URL + "/" + HEADSHOT, "contentUrl": SITE_URL + "/" + HEADSHOT, "width": 800, "height": 800, "caption": "Anuj Budhwar"},
         "url": url,
         "worksFor": {"@type": "Organization", "@id": SITE_URL + "/#organization", "name": "Desrein Studios", "url": SITE_URL + "/"},
         "address": {"@type": "PostalAddress", "addressLocality": "Jaipur", "addressRegion": "Rajasthan", "addressCountry": "IN"},
         "knowsAbout": ["Clinical pharmacy", "Pharmacovigilance", "Pharmacoepidemiology", "Drug utilization", "Android app development", "Dark fantasy writing", "Music"],
         "sameAs": same},
        {"@type": "FAQPage", "@id": url + "#faq", "url": url + "#faq", "about": {"@id": url + "#person"},
         "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in PROFILE_FAQ]},
      ]}
    ldtag = '<script type="application/ld+json">%s</script>' % _json.dumps(ld, ensure_ascii=False)
    extra = '<meta property="og:image:alt" content="Anuj Budhwar \u2013 Pharm.D, App Developer, Author &amp; Music Artist">\n<meta property="profile:first_name" content="Anuj">\n<meta property="profile:last_name" content="Budhwar">\n'
    write("anuj-budhwar/index.html", page("anuj-budhwar", "Anuj Budhwar \u2013 Pharm.D, App Developer, Author & Music Artist",
        "Anuj Budhwar, Pharm.D intern and founder of Desrein Studios: Android apps such as ClinCalc, dark fantasy books on Kindle Unlimited, and Hindi-English music on Spotify.",
        body, 1, og_img=PROFILE_OG, extra_head=extra, jsonld=ldtag, exact_title=True, og_type="profile"))


# ============ CONTACT ============
def contact():
    P = "../"
    opts = "".join("<option>%s</option>" % o for o in ["Tester access", "App support", "Collaboration", "Books & publishing", "Research", "Press", "Something else"])
    legal = "".join(f'<li><a href="{u}" rel="noopener"><span>{n}</span><small>legal ↗</small></a></li>' for n, u, d in LEGAL)
    body = f'''
<div class="page-hero"><div class="wrap"><span class="eyebrow">Contact</span><h1>Get in <em>touch.</em></h1>
<p class="lead">The studio can be reached by email. Enquiries are read and answered directly.</p></div></div>
<section style="padding-top:40px"><div class="wrap"><div class="contact-grid">
 <div class="card {rv()}"><h3>Send a message</h3><p class="note" style="margin-bottom:20px">This form opens your own email application with the message filled in. Nothing is stored on this site.</p>
 <form id="contact-form" data-to="{EMAIL}">
  <div class="row"><label for="f-name">Your name</label><input id="f-name" name="name" required autocomplete="name"></div>
  <div class="row"><label for="f-email">Your email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
  <div class="row"><label for="f-topic">Topic</label><select id="f-topic" name="topic">{opts}</select></div>
  <div class="row"><label for="f-msg">Message</label><textarea id="f-msg" name="message" required></textarea></div>
  <button class="btn primary" type="submit">Open in email</button>
 </form></div>
 <div>
  <div class="card {rv(1)}" style="margin-bottom:22px"><h3>Email</h3><p><a href="mailto:{EMAIL}" style="font-size:19px">{EMAIL}</a></p><p class="note">Support, tester access and general enquiries. Based in Jaipur, Rajasthan, India (IST, UTC+5:30).</p></div>
  <div class="card {rv(2)}" style="margin-bottom:22px"><h3>Elsewhere</h3><ul class="linklist" style="margin-top:14px">
   <li><a href="{LINKS["linkedin"]}" rel="noopener me"><span>LinkedIn</span><small>DrAnujBudhwar ↗</small></a></li>
   <li><a href="{LINKS["instagram"]}" rel="noopener me"><span>Instagram</span><small>@dranujbudhwar ↗</small></a></li>
   <li><a href="{LINKS["github"]}" rel="noopener me"><span>GitHub</span><small>anujbudhwar455-png ↗</small></a></li>
   <li><a href="{LINKS["spotify"]}" rel="noopener me"><span>Spotify</span><small>music ↗</small></a></li>
   <li><a href="{LINKS["orcid"]}" rel="noopener me"><span>ORCID</span><small>research ↗</small></a></li></ul></div>
  <div class="card {rv(3)}"><h3>Legal &amp; privacy pages</h3><ul class="linklist" style="margin-top:14px">{legal}</ul></div>
 </div></div></div></section>'''
    write("contact/index.html", page("contact", "Contact", "Contact Desrein Studios: app support, tester access, collaborations, books and research. Desreinstudios@gmail.com.", body, 1))

def notfound():
    # 404 is served for any missing path, so relative asset URLs would break on
    # nested URLs. Always prefix with BASE_PATH ("/" or "/desrein-studios/").
    B = BASE_PATH
    body = f'''<section class="hero"><div class="wrap" style="text-align:center"><span class="eyebrow">404</span><h1>Page not <em>found.</em></h1><p class="lead" style="margin:0 auto 30px">That address does not exist. Return to the studio home page.</p><a class="btn primary" href="{B}">Back home</a></div></section>'''
    h = page("index", "Page not found", "Page not found.", body, 0)
    h = h.replace('<meta name="description"', '<meta name="robots" content="noindex"><meta name="description"', 1)
    # Rewrite root-relative and page-relative asset/nav links onto BASE_PATH
    def reb(m):
        attr, url = m.group(1), m.group(2)
        if url.startswith(("http:", "https:", "mailto:", "#", "data:")):
            return m.group(0)
        url = url.lstrip("./")
        return '%s="%s%s"' % (attr, B, url)
    h = re.sub(r'(href|src)="([^"]+)"', reb, h)
    write("404.html", h)

def static_files():
    # assets
    shutil.copytree(os.path.join(SRC, "assets"), os.path.join(OUT, "assets"), dirs_exist_ok=True)
    shutil.copy(os.path.join(SRC, "assets/img/favicon.ico"), os.path.join(OUT, "favicon.ico")); [shutil.copytree(os.path.join(SRC, d), os.path.join(OUT, d), dirs_exist_ok=True) for d in ("milo", "privacy", "downloads", "clone") if os.path.isdir(os.path.join(SRC, d))]
    pages = ["", "milo/", "milo/pay/", "privacy/", "clone/", "clone/privacy/", "apps/", "books/", "music/", "research/", "about/", "anuj-budhwar/", "contact/"]
    def sm_entry(p):
        img = ""
        if p == "anuj-budhwar/":
            img = "<image:image><image:loc>%s/%s</image:loc><image:title>Anuj Budhwar</image:title><image:caption>Anuj Budhwar, Pharm.D, app developer, author and music artist</image:caption></image:image>" % (SITE_URL, HEADSHOT)
        elif p in ("", "milo/"):
            img = ("<image:image><image:loc>%s/milo/assets/milo-head.webp</image:loc><image:title>MILO voice AI assistant for Windows</image:title></image:image>" % SITE_URL) if p == "milo/" else ("<image:image><image:loc>%s/%s</image:loc><image:title>Anuj Budhwar \u2013 Desrein Studios</image:title></image:image>" % (SITE_URL, PROFILE_OG))
        return "<url><loc>%s/%s</loc><lastmod>%s</lastmod>%s</url>" % (SITE_URL, p, TODAY, img)
    urls = "".join(sm_entry(p) for p in pages)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">%s</urlset>\n' % urls)
    write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE_URL)
    write("site.webmanifest", '{"name":"Desrein Studios","short_name":"Desrein","start_url":".","display":"browser","background_color":"#05050b","theme_color":"#05050b","icons":[{"src":"assets/img/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"assets/img/icon-512.png","sizes":"512x512","type":"image/png"}]}\n')
    # IndexNow key (public by design; served at the site root)
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    write(".nojekyll", "")
    write("_headers", "/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")

if __name__ == "__main__":
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    static_files(); home(); apps(); books(); music(); research(); about(); profile(); contact(); notfound()
    print("built ->", OUT, "site url:", SITE_URL, "base:", BASE_PATH)
