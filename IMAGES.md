# Images — what to add and where

The build environment had no internet access to download the live site's media,
so every image is a styled placeholder slot. Here's exactly what to source and
where each file goes. Pull originals from the live site (right-click → Save) or
provide new high-quality versions.

## Priority 1 — Beth's portrait
- **Where:** Home (About strip) and About page.
- **Add:** `assets/images/beth.jpg` (portrait orientation, ~800×1000px or larger).
- **Wire it in:** in `index.html` and `about.html`, replace the
  `<div class="media-slot" ...>Beth…</div>` block with:
  ```html
  <img src="assets/images/beth.jpg" alt="Beth Herndobler"
       style="aspect-ratio:4/5;width:100%;object-fit:cover;
              border-radius:200px 200px 2px 2px;border:1px solid var(--line)">
  ```
  (If you edit `data/site.json` workflow instead, tell me and I'll move the
  portrait into the data so it's one change.)

## Priority 2 — Logo (optional)
- The nav/footer currently use a gold "orb" mark + her name, which works well.
- If Beth has a real logo, drop `assets/images/logo.svg` (or .png) and swap the
  `<span class="nav__mark">` for an `<img>`.

## Priority 3 — Product / Activation art (optional)
- Each Activation currently shows a luminous gold orb on a twilight field —
  intentional and consistent, so this is genuinely optional.
- To use real cover art instead, add `assets/images/products/<slug>.jpg` and
  replace the `<div class="product__art">…</div>` (product pages) and
  `<div class="pcard__art">…</div>` (shop/home cards) with an `<img>`.
  Slugs match the product file names, e.g. `phoenix-rising-activation.jpg`.

## Audio files (the actual products)
- The MP3s are the paid products themselves — they belong in your commerce
  provider (Gumroad/Payhip/Stripe/Snipcart), NOT in this folder, so they stay
  behind payment. See README, section 1.

## A note on social/OG image
- For nice link previews, add `assets/images/og.jpg` (1200×630px) and add to each
  page head: `<meta property="og:image" content="assets/images/og.jpg">`.
