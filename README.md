# Beth Herndobler — Full Website Rebuild

A complete, fast, static rebuild of bethherndobler.com: Home, About, Sessions,
the full Activations shop, every product page, the Blog with all posts, and Contact.
**25 pages**, no database, no WordPress. It runs on any host or by opening
`index.html` locally.

## Structure
```
beth-full/
├── index.html, about.html, sessions.html, shop.html, blog.html, contact.html
├── product-*.html        ← 13 Activation product pages
├── post-*.html           ← 6 blog posts
├── assets/
│   ├── css/styles.css
│   ├── js/main.js
│   └── images/favicon.svg
├── data/site.json        ← ALL content lives here (edit this)
├── build.py              ← regenerates every page from data/site.json
├── IMAGES.md             ← which real images to drop in, and where
└── README.md
```

## How to edit content (the easy way)
You don't hand-edit 25 files. Edit **`data/site.json`** — product titles,
prices, descriptions, blog posts, the booking email — then run:
```
python3 build.py
```
That rebuilds all 25 pages. (Need Python? It's free at python.org.) You can also
just edit the generated `.html` files directly if you prefer.

## ⚠️ Before going live — finish these

### 1. The shop needs a way to take payment
The original ran WooCommerce. This static version shows every product perfectly
but can't process payments by itself. Pick one (all handle paid audio downloads):
- **Gumroad / Payhip / Podia** — easiest. Upload each MP3, get a product link.
- **Stripe Payment Links** — clean, low fee, link per product.
- **Snipcart** — adds a real cart to a static site.

Then in `data/site.json` set `"buy_base_url"` (or give each product its own link
— I can wire per-product links for you), and run `build.py`. Until then, every
"Buy" button routes to the Contact page so no sale is ever lost.

### 2. Real images (see IMAGES.md)
The sandbox that built this had no internet access to pull the live site's photos.
Every image is a styled, labeled slot right now. `IMAGES.md` lists exactly which
file goes where. The most important one is **Beth's portrait** (About + Home) —
I left a placeholder rather than use a stranger's face.

### 3. Confirm the booking email
Set to `bherndobler@gmail.com` (found on the live site). The store historically
also used `info@bethherndobler.com`. Change in `data/site.json` if needed.

## What carried over from the real site
- All 13 Activations with real titles, prices ($22–$144), and lengths.
- 6 blog posts (Spring Equinox, New Year, Light-Filled Holidays, Gems of Wisdom,
  the 11~11 Gateway, a Thanksgiving reflection).
- The Monthly Energy Healing Circle, the "is this you?" questions, Marvie T.'s
  testimonial, the free-activation newsletter.
- Descriptions are rewritten in Beth's voice (tightened, not copy-pasted).
  A couple of prices I couldn't confirm from the live pages default to $44 —
  worth a quick check against her records.

## Deploy (free)
- **Netlify:** drag the `beth-full` folder onto app.netlify.com/drop.
- **Vercel / Cloudflare Pages / GitHub Pages** also work with zero config.
Then point `bethherndobler.com` at the new host — which also gets her off the
hosting that's been causing the load failures.

## Notes
- Fonts load from Google Fonts; visitors get them automatically.
- Responsive, keyboard-accessible, respects "reduce motion".
- The newsletter and contact forms are front-end only until wired to a provider
  (Formspree, Mailchimp, Kit) — instructions for that are the same as the shop.
