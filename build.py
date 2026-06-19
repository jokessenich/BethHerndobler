#!/usr/bin/env python3
"""Static-site generator for bethherndobler.com rebuild.
Run:  python3 build.py   (outputs flat .html files into ./ )"""
import json, os, html, pathlib

ROOT = pathlib.Path(__file__).parent
data = json.loads((ROOT / "data" / "site.json").read_text())
S = data["site"]
PRODUCTS = data["products"]
POSTS = data["posts"]

def esc(s): return html.escape(s, quote=True)

NAV_ITEMS = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("sessions.html", "Sessions"),
    ("shop.html", "Activations"),
    ("blog.html", "Blog"),
    ("contact.html", "Contact"),
]

def nav(active):
    li = ""
    for href, label in NAV_ITEMS[1:]:
        cur = ' aria-current="page"' if href == active else ""
        li += f'<a href="{href}"{cur}>{label}</a>'
    return f"""<header class="nav" id="nav"><div class="nav__inner">
  <a class="nav__brand" href="index.html"><span class="nav__mark" aria-hidden="true"></span><span>{esc(S['name'])}</span></a>
  <nav class="nav__links" id="navLinks" aria-label="Primary">{li}<a class="nav__cta" href="contact.html">Book a session</a></nav>
  <button class="nav__toggle" id="navToggle" aria-label="Open menu" aria-expanded="false"><span></span><span></span></button>
</div></header>"""

def footer():
    cols = "".join(f'<a href="{h}">{esc(l)}</a>' for h, l in NAV_ITEMS)
    return f"""<footer class="footer"><div class="footer__inner">
  <div class="footer__brand"><span class="nav__mark" aria-hidden="true"></span><span>{esc(S['name'])}</span></div>
  <p class="footer__sign">Blessings, love &amp; light.</p>
  <nav class="footer__cols" aria-label="Footer">{cols}</nav>
  <p class="footer__legal">&copy; <span id="year"></span> {esc(S['name'])} &middot; {esc(S['tagline'])}</p>
</div></footer>"""

def page(title, desc, body, active="", extra_head=""):
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#14122a">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website">
<link rel="icon" href="assets/images/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..600;1,9..144,300..500&family=Mulish:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/styles.css">{extra_head}
</head><body>
<a class="skip-link" href="#main">Skip to content</a>
{nav(active)}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/main.js"></script>
</body></html>"""

def price(p): return f"${p['price']}"

def media_slot(label, note="Add image — see README"):
    return f'<div class="media-slot" role="img" aria-label="{esc(label)}"><span>{esc(label)}</span><small>{esc(note)}</small></div>'

# ---------- HOME ----------
def build_home():
    posts_cards = ""
    for p in POSTS[:3]:
        posts_cards += f"""<a class="bcard reveal" href="post-{p['slug']}.html">
        <p class="bcard__date">{esc(p['date'])}</p><h3 class="bcard__title">{esc(p['title'])}</h3>
        <p>{esc(p['excerpt'])}</p><span class="bcard__read">Read &rarr;</span></a>"""
    feat = ""
    for p in PRODUCTS[:3]:
        feat += product_card(p)
    body = f"""
<section class="hero">
  <div aria-hidden="true"><div class="orb orb--hero"></div><div class="stars"></div></div>
  <div class="hero__content reveal">
    <p class="eyebrow eyebrow--light">{esc(S['tagline'])}</p>
    <h1 class="hero__title">Live your life<br><em>on purpose.</em></h1>
    <p class="hero__lede">True abundance is success and flow in <em>every</em> area of life. I help you recognize and release the blocks, stuck points and old patterns between you and the life you came here to live.</p>
    <div class="hero__actions"><a class="btn btn--solid" href="contact.html">Book a session</a><a class="btn btn--ghost" href="shop.html">Explore the Activations</a></div>
  </div>
</section>

<section class="section sec-parch"><div class="wrap split">
  <div class="portrait-frame reveal">{media_slot('Beth')}<span class="portrait-arc" aria-hidden="true"></span></div>
  <div class="reveal" style="max-width:540px">
    <p class="eyebrow">Meet Beth</p>
    <h2 class="h2">A trial attorney for thirty years &mdash; until the message came to follow a new path.</h2>
    <p>Beth brings through messages from the divine, guiding people to live their true purpose in every area of life. Her work weaves divine guidance &mdash; your Higher Self, Guides, Angels and Ancestors &mdash; with a technique for clearing the blocks and patterns that keep you from living with ease and grace.</p>
    <a class="link-arrow" href="about.html">Learn more about Beth &rarr;</a>
  </div>
</div></section>

<section class="section sec-grad" style="text-align:center"><div class="narrow reveal">
  <p class="eyebrow">Align with the miracle that you are</p>
  <h2 class="h2 h2--center">Does any of this feel true right now?</h2>
  <ul class="checklist">
    <li>You sense there is more to life than what you&rsquo;re experiencing.</li>
    <li>You yearn for more meaningful work and more fulfilling relationships.</li>
    <li>You feel there is more for you to be, do, have and create.</li>
    <li>You&rsquo;re living a life that no longer serves who you&rsquo;ve become.</li>
    <li>You feel blocked from your dreams and deepest desires.</li>
  </ul>
  <p style="font-family:var(--serif);font-style:italic;font-size:1.35rem">Inspiration, guidance and answers are available. You don&rsquo;t have to find them alone.</p>
</div></section>

<section class="section sec-night" id="circle">
  <div aria-hidden="true"><div class="orb" style="position:absolute;width:min(70vw,520px);aspect-ratio:1;top:-12%;right:-8%;opacity:.8"></div></div>
  <div class="narrow reveal" style="position:relative;z-index:2">
    <p class="eyebrow eyebrow--light">The Monthly Energy Healing Circle</p>
    <h2 class="h2 h2--light">Feeling the shift?<br>You are not alone.</h2>
    <p>As the Earth moves into a new dimension, the light and frequency of the 5th Dimension is already arriving for those open to receive it. The Monthly Energy Healing Circle is a held space to move through that shift &mdash; breaking down to break through &mdash; with greater ease and grace.</p>
    <a class="btn btn--gold" href="contact.html">Save my place in the Circle</a>
  </div>
</section>

<section class="section sec-parch"><div class="wrap">
  <div class="reveal" style="text-align:center;margin-bottom:3rem"><p class="eyebrow">Audio Activations</p><h2 class="h2 h2--center">Channeled activations to shift your frequency</h2></div>
  <div class="shop-grid">{feat}</div>
  <div style="text-align:center;margin-top:3rem"><a class="btn btn--solid" href="shop.html">View all activations</a></div>
</div></section>

<section class="section sec-night"><figure class="quote-fig reveal"><div class="orb orb--tiny" aria-hidden="true"></div>
  <blockquote class="quote-text">Beth is extraordinarily gifted, and we are so blessed to have her among us. If you are on the edge of awakening, take this invitation: step into a quiet space, empty your mind of the world&rsquo;s noise, and listen. You will be amazed.</blockquote>
  <figcaption class="quote-cite">&mdash; Marvie T.</figcaption></figure></section>

<section class="section sec-parch"><div class="wrap">
  <div class="reveal" style="margin-bottom:2.5rem"><p class="eyebrow">Recent Reflections</p><h2 class="h2">Notes from the path</h2></div>
  <div class="blog-grid">{posts_cards}</div>
  <div style="margin-top:2.5rem"><a class="link-arrow" href="blog.html">Read the blog &rarr;</a></div>
</div></section>

<section class="section sec-grad" style="text-align:center"><div class="narrow reveal">
  <div class="orb orb--small" aria-hidden="true"></div>
  <p class="eyebrow">A gift for you</p><h2 class="h2 h2--center">Receive a free activation</h2>
  <p>Join Beth&rsquo;s newsletter and a free activation will be sent straight to your inbox.</p>
  <form class="inline-form" data-newsletter novalidate><input type="email" placeholder="you@example.com" required autocomplete="email" aria-label="Email address"><button class="btn btn--solid" type="submit">Send my activation</button></form>
  <p class="form-note" role="status"></p>
</div></section>
"""
    return page(f"{S['name']} — {S['tagline']}", "Clear what holds you back and live your life on purpose, with ease and grace.", body, "index.html")

def product_card(p):
    return f"""<a class="pcard reveal" href="product-{p['slug']}.html">
  <div class="pcard__art"><div class="orb" aria-hidden="true"></div><span class="pcard__len">{esc(p['length'])}</span></div>
  <div class="pcard__body"><h3 class="pcard__title">{esc(p['title'])}</h3><p class="pcard__blurb">{esc(p['blurb'])}</p>
  <div class="pcard__foot"><span class="price">{price(p)}</span><span class="pcard__cta">View &rarr;</span></div></div></a>"""

# ---------- ABOUT ----------
def build_about():
    body = f"""
<section class="pagehero"><div class="orb" aria-hidden="true"></div><div class="pagehero__inner reveal">
  <p class="eyebrow eyebrow--light">{esc(S['tagline'])}</p><h1 class="h1">Meet Beth</h1>
  <p>From three decades in the courtroom to a life of divine service &mdash; this is the path that called.</p>
</div></section>
<section class="section sec-parch"><div class="wrap split">
  <div class="portrait-frame reveal">{media_slot('Beth')}<span class="portrait-arc" aria-hidden="true"></span></div>
  <div class="reveal" style="max-width:560px">
    <p class="eyebrow">Her story</p>
    <h2 class="h2">A new kind of advocacy.</h2>
    <p>For thirty years Beth practiced as a trial attorney. Then came the message to follow a new path &mdash; toward a different kind of advocacy: helping people make the case for the life they truly want.</p>
    <p>Today she brings through messages from the divine, working in communication with your Higher Self, Spirit Guides, Angels and Ancestors. Her gift is helping you recognize and clear the blocks, stuck points and patterns that hold you back, so you can live with ease and grace.</p>
    <p>Her work is practical as much as it is mystical: a repeatable technique paired with deep intuitive channeling, so the shifts you feel can actually take root in your life.</p>
    <a class="link-arrow" href="sessions.html">How the work unfolds &rarr;</a>
  </div>
</div></section>
<section class="section sec-night"><div class="narrow reveal" style="position:relative;z-index:2">
  <p class="eyebrow eyebrow--light">In her words</p>
  <h2 class="h2 h2--light">&ldquo;If you are ready to live your life full out &mdash; let&rsquo;s begin.&rdquo;</h2>
  <a class="btn btn--gold" href="contact.html">Book a session</a>
</div></section>
"""
    return page(f"About — {S['name']}", "Beth Herndobler, Certified Intuitive Strategist & Divine Channel, on the path from trial attorney to divine service.", body, "about.html")

# ---------- SESSIONS ----------
def build_sessions():
    body = f"""
<section class="pagehero"><div class="orb" aria-hidden="true"></div><div class="pagehero__inner reveal">
  <p class="eyebrow eyebrow--light">The Work</p><h1 class="h1">Sessions &amp; the Healing Circle</h1>
  <p>A breakthrough system that pairs divine guidance with a clear, repeatable technique &mdash; so breaking down becomes breaking through.</p>
</div></section>
<section class="section sec-parch"><div class="wrap">
  <ol class="steps">
    <li class="step reveal"><span class="step__k">Connect</span><h3 class="h3">Open the channel</h3><p>We attune to your Higher Self, Guides, Angels and Ancestors to hear what wants to be known.</p></li>
    <li class="step reveal"><span class="step__k">Clear</span><h3 class="h3">Recognize &amp; release</h3><p>Together we identify the blocks, stuck points and patterns &mdash; and clear what is ready to go.</p></li>
    <li class="step reveal"><span class="step__k">Create</span><h3 class="h3">Live on purpose</h3><p>You step into work, relationships and a life that flow &mdash; aligned with the miracle that you are.</p></li>
  </ol>
</div></section>
<section class="section sec-grad"><div class="wrap split">
  <div class="reveal" style="max-width:540px">
    <p class="eyebrow">Monthly Energy Healing Circle</p>
    <h2 class="h2">A held space for the shift.</h2>
    <p>As the Earth moves into a new dimension, the light and frequency of the 5th Dimension is already arriving for those open to receive. The Monthly Energy Healing Circle (MEHC) is a recurring gathering to move through that shift together &mdash; breaking down to break through &mdash; with greater ease and grace.</p>
    <a class="btn btn--solid" href="contact.html">Join the Circle</a>
  </div>
  <div class="portrait-frame reveal" style="max-width:420px">{media_slot('Circle', 'Optional image — see README')}</div>
</div></section>
<section class="section sec-night"><div class="narrow reveal" style="position:relative;z-index:2">
  <div class="orb orb--tiny" aria-hidden="true"></div>
  <h2 class="h2 h2--light">Ready to begin?</h2>
  <p>Sessions are booked directly by email. Tell me where you are and what you&rsquo;re moving toward.</p>
  <a class="btn btn--gold" href="contact.html">Email Beth to book</a>
</div></section>
"""
    return page(f"Sessions — {S['name']}", "Private intuitive sessions and the Monthly Energy Healing Circle with Beth Herndobler.", body, "sessions.html")

# ---------- SHOP ----------
def build_shop():
    cards = "".join(product_card(p) for p in PRODUCTS)
    body = f"""
<section class="pagehero"><div class="orb" aria-hidden="true"></div><div class="pagehero__inner reveal">
  <p class="eyebrow eyebrow--light">Audio Activations</p><h1 class="h1">The Activations</h1>
  <p>Channeled, energetically infused audio activations &mdash; MP3 downloads you can return to again and again. Their effects deepen with repeated use.</p>
</div></section>
<section class="section sec-parch"><div class="wrap"><div class="shop-grid">{cards}</div></div></section>
"""
    return page(f"Activations — {S['name']}", "Channeled audio activations as MP3 downloads to clear, recalibrate and uplevel your frequency.", body, "shop.html")

# ---------- PRODUCT PAGES ----------
def build_product(p):
    buy = S["buy_base_url"]
    buy_btn = (f'<a class="btn btn--gold" href="{esc(buy)}">Buy &mdash; {price(p)}</a>'
               if buy.startswith("http") else
               f'<a class="btn btn--gold" href="contact.html">Buy &mdash; {price(p)}</a>')
    body = f"""
<section class="section sec-parch" style="padding-top:8.5rem"><div class="wrap">
  <p class="crumb"><a href="shop.html">Activations</a> &rsaquo; {esc(p['title'])}</p>
  <div class="product">
    <div class="product__art reveal"><div class="orb" aria-hidden="true"></div></div>
    <div class="reveal">
      <div class="product__meta"><span class="tag">Activation</span><span class="tag">{esc(p['length'])}</span></div>
      <h1 class="h1" style="font-size:clamp(2rem,4.5vw,3rem)">{esc(p['title'])}</h1>
      <p style="font-size:1.12rem">{esc(p['body'])}</p>
      <span class="price">{price(p)} <span style="font-size:.9rem;color:var(--ink-soft)">USD &middot; MP3 download</span></span>
      <div class="product__buy">{buy_btn}<a class="btn btn--solid btn--sm" href="shop.html">Back to all</a></div>
      <p class="product__note">No guarantees can be made of any individual&rsquo;s experience; results depend on your willingness to release what no longer serves and open to what more is available. Repeated use deepens the effect.</p>
    </div>
  </div>
</div></section>
"""
    return page(f"{p['title']} — {S['name']}", p['blurb'], body)

# ---------- BLOG ----------
def build_blog():
    cards = ""
    for p in POSTS:
        cards += f"""<a class="bcard reveal" href="post-{p['slug']}.html">
        <p class="bcard__date">{esc(p['date'])}</p><h3 class="bcard__title">{esc(p['title'])}</h3>
        <p>{esc(p['excerpt'])}</p><span class="bcard__read">Read &rarr;</span></a>"""
    body = f"""
<section class="pagehero"><div class="orb" aria-hidden="true"></div><div class="pagehero__inner reveal">
  <p class="eyebrow eyebrow--light">Reflections</p><h1 class="h1">The Blog</h1>
  <p>Divine reflections, energy updates and notes from the path &mdash; written to support you between sessions.</p>
</div></section>
<section class="section sec-parch"><div class="wrap"><div class="blog-grid">{cards}</div></div></section>
"""
    return page(f"Blog — {S['name']}", "Divine reflections and energy updates from Beth Herndobler.", body, "blog.html")

def build_post(p):
    body = f"""
<section class="section sec-parch" style="padding-top:8.5rem"><div class="article">
  <p class="crumb"><a href="blog.html">Blog</a> &rsaquo; {esc(p['title'])}</p>
  <p class="eyebrow">{esc(p['date'])}</p>
  <h1 class="h1" style="font-size:clamp(2rem,5vw,3.2rem)">{esc(p['title'])}</h1>
  <p class="lead">{esc(p['excerpt'])}</p>
  <p>{esc(p['body'])}</p>
  <p style="margin-top:2.5rem"><a class="link-arrow" href="blog.html">&larr; Back to all reflections</a></p>
</div></section>
"""
    return page(f"{p['title']} — {S['name']}", p['excerpt'], body)

# ---------- CONTACT ----------
def build_contact():
    email = S["booking_email"]
    body = f"""
<section class="pagehero"><div class="orb" aria-hidden="true"></div><div class="pagehero__inner reveal">
  <p class="eyebrow eyebrow--light">Let&rsquo;s connect</p><h1 class="h1">Book a session</h1>
  <p>Tell me a little about where you are and what you&rsquo;re moving toward &mdash; I&rsquo;ll take it from there.</p>
</div></section>
<section class="section sec-parch"><div class="narrow reveal">
  <form class="contact-form" action="mailto:{esc(email)}" method="post" enctype="text/plain">
    <div><label for="name">Your name</label><input id="name" name="name" type="text" required></div>
    <div><label for="cemail">Email</label><input id="cemail" name="email" type="email" required></div>
    <div><label for="msg">What&rsquo;s on your heart?</label><textarea id="msg" name="message" rows="6" required></textarea></div>
    <button class="btn btn--solid" type="submit" style="justify-self:start">Send message</button>
  </form>
  <p style="text-align:center;margin-top:2rem;color:var(--ink-soft)">Prefer email? Reach Beth directly at <a href="mailto:{esc(email)}" style="color:var(--gold-deep)">{esc(email)}</a></p>
</div></section>
<section class="section sec-grad" style="text-align:center"><div class="narrow reveal">
  <div class="orb orb--small" aria-hidden="true"></div>
  <p class="eyebrow">A gift for you</p><h2 class="h2 h2--center">Receive a free activation</h2>
  <p>Join the newsletter and a free activation will arrive in your inbox.</p>
  <form class="inline-form" data-newsletter novalidate><input type="email" placeholder="you@example.com" required aria-label="Email address"><button class="btn btn--solid" type="submit">Send it to me</button></form>
  <p class="form-note" role="status"></p>
</div></section>
"""
    return page(f"Contact — {S['name']}", "Book a session or join the Monthly Energy Healing Circle with Beth Herndobler.", body, "contact.html")

# ---------- WRITE ----------
def write(name, content):
    (ROOT / name).write_text(content, encoding="utf-8")
    print("wrote", name)

write("index.html", build_home())
write("about.html", build_about())
write("sessions.html", build_sessions())
write("shop.html", build_shop())
write("blog.html", build_blog())
write("contact.html", build_contact())
for p in PRODUCTS: write(f"product-{p['slug']}.html", build_product(p))
for p in POSTS: write(f"post-{p['slug']}.html", build_post(p))
print(f"\nDone: 6 core pages + {len(PRODUCTS)} products + {len(POSTS)} posts = {6+len(PRODUCTS)+len(POSTS)} pages")
