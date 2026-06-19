# Beth Herndobler — Website

A clean, fast, fully static rebuild of bethherndobler.com. No database, no CMS,
no build step — just HTML, CSS, and a little JavaScript. It will run from any web
host or even by double-clicking `index.html`.

## What's inside
```
beth-site/
├── index.html        ← the page
├── css/styles.css    ← all styling
├── js/main.js        ← nav, scroll reveals, form, footer year
├── images/favicon.svg
└── README.md         ← you are here
```

## ⚠️ Three things to update before going live

1. **Beth's email address.**
   The "Book a session" buttons use a placeholder: `hello@bethherndobler.com`.
   - In `index.html`, search for `hello@bethherndobler.com` and replace it with
     her real booking email. (The hero and Circle "Book" buttons scroll down to
     this same button, so there's only one address to change.)

2. **Beth's portrait.**
   The About section has a labeled placeholder instead of a real photo (I don't
   have Beth's actual image, and I wouldn't put a stranger's face there).
   - Drop her photo into `images/` (e.g. `images/beth.jpg`).
   - In `index.html`, replace the `<div class="portrait-placeholder">…</div>`
     block with:
     `<img class="portrait-img" src="images/beth.jpg" alt="Beth Herndobler" />`
   - Add this to `css/styles.css` so it fills the frame:
     ```css
     .portrait-img {
       aspect-ratio: 4 / 5;
       width: 100%;
       object-fit: cover;
       border-radius: 200px 200px 2px 2px;
       border: 1px solid var(--line);
     }
     ```

3. **The newsletter form.**
   Right now the "Send my activation" form only shows a thank-you message — it
   does **not** send anything yet. Connect it to whatever Beth uses for email:
   - **Formspree** (easiest): create a form, then in `index.html` change
     `<form class="activation__form" id="activationForm" novalidate>` to
     `<form class="activation__form" action="https://formspree.io/f/XXXX" method="POST">`
     and remove the form-handling block in `js/main.js`.
   - Or paste in the embed code from Mailchimp / ConvertKit / Kit in place of
     the `<form>`.

## Optional: blog posts
The "Recent Reflections" cards are short teasers. If Beth wants the full posts,
each card's `<span class="card__read">Read →</span>` can become a link
(`<a href="...">`) pointing to the full article.

## Deploying (pick one — all free)

- **Netlify:** drag the `beth-site` folder onto app.netlify.com/drop. Live in seconds.
- **Vercel:** `vercel` in the folder, or drag-and-drop in the dashboard.
- **Cloudflare Pages / GitHub Pages:** push the folder to a repo and point Pages at it.

Once it's live on one of those, you can point `bethherndobler.com` at it via DNS —
which also gets her off whatever hosting is currently causing the load problems.

## Notes
- Fonts (Fraunces + Mulish) load from Google Fonts. Internet-connected visitors
  get them automatically; if you ever want a 100% offline copy, download the
  font files and self-host them.
- Fully responsive, keyboard-accessible, and it respects "reduce motion" settings.
