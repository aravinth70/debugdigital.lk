# Debug Digital Centre – website project

87 products in 19 categories, each with its own page. Plain HTML/CSS/JS, no server needed.

## Open locally
Double-click `index.html`. (Everything works from the file system.)

## First things to edit
1. `assets/js/config.js` – WhatsApp number (digits, international format), phone, email, address, hours, `formEndpoint`.
2. `build.py` → `SITE` – your real domain (used in sitemap, canonical and Open Graph tags).
3. `contact.html` – set `mapLink` in assets/js/config.js (the contact page shows a Google Maps button).

## Edit products
Source of truth: `assets/data/products.json` (spreadsheet copy: `assets/data/products.csv`).
After changing the JSON (by hand or via `admin/index.html` → Export), run:
`python build.py` – regenerates all category pages, product pages, sitemap, CSV and `assets/js/products.js`.
Need Python 3. Fields not supplied show "Contact Us for Details": nothing is invented. Add `description` and `price` per product when you have them.
Spreadsheet route: edit the CSV, then convert to JSON (or paste changes into the JSON).

## Replace images
Every product has a labelled placeholder at `assets/images/products/<slug>.png`. Put your photo (e.g. `.jpg`) in the same folder, set that product's `"image"` in `products.json` to its path, then run `python build.py`. Category images: `assets/images/machinery/`.
Only use photos of the actual model.

## Add a product / category
Add an entry to `products.json` (copy an existing one, give a unique `slug`, use an existing `category` slug), then rebuild. New categories go in `categories.json`.
Hide a product with `"published": false`; feature it with `"featured": true`.

## Enquiry form
The form only reports success when a real endpoint accepts it. Set `formEndpoint` (e.g. a Formspree URL or your own PHP/Node script). Until then it tells the visitor it was not sent and offers an email link.

## Admin dashboard – read this
`admin/index.html` is a local editing tool with **no authentication**. A static page cannot provide secure multi-user admin. Do not upload `/admin` to a public server (or protect it with your host's password protection). For real logins, image uploads and a database, build a PHP/MySQL (or similar) backend on top of `products.json`.

## Upload to hosting
Upload the whole folder (except `admin/` if public) to your host's web root (cPanel File Manager/FTP). Then check `sitemap.xml` uses your domain and submit it to Google Search Console.

## Design options
Open `designs.html` to preview three homepage styles (CMYK Print Studio, Dark Industrial, Clean Corporate). The shipped site uses the Lime theme (default). Run `python build.py` to rebuild with it. Switch the whole site with `python build.py --theme dark` (or `clean`, `cmyk`). Themes are plain CSS in `assets/css/themes/`. Before launch, delete `designs.html` and the `home-*.html` previews.

## Where to edit what (HTML, CSS and JS are kept separate)
| I want to change... | Edit this file |
|---|---|
| Colours and fonts (site-wide) | `assets/css/themes/lime.css` (top `:root` block) and `assets/css/variables.css` |
| Layout, cards, buttons, header, footer styling | `assets/css/style.css` (labelled sections) |
| Phone / email / WhatsApp / address / map link | `assets/js/config.js` |
| Mobile and tablet layout | `assets/css/responsive.css` |
| Animations | `assets/css/animations.css` |
| Page text (About, Services, Contact...) | the `.html` file itself - pages are indented and each section has a `<!-- SECTION: ... -->` comment |
| Header, menu, footer on ALL pages at once | `build.py` (`NAV`, `GROUPS`, `page()`), then run `python build.py` |
| Product names, models, descriptions, prices | `assets/data/products.json`, then run `python build.py` |

There is no CSS or JavaScript inside the HTML files (only the page content), and every CSS/JS file is formatted one setting per line with section titles.
Tip: if you edit a single `.html` file by hand, running `python build.py` later will regenerate (overwrite) it, so put lasting changes in `build.py` or the data files.

## Logo and background images
- **Logo:** edit `templates/logo.html` (one small HTML snippet), then run `python build.py` to update every page. To use your own logo file, save it in `assets/images/logo/` and change the `src` in that snippet.
- **Background images:** `assets/css/backgrounds.css` controls the hero, inner-page banners, tinted sections and footer. Replace the files in `assets/images/banners/` (same names) or change the file names in that CSS. The supplied backgrounds are abstract artwork, not photos of machines.

## Logo, section images and map (latest)
- Logo file: `assets/images/logo/logoo.png`, placed by `templates/logo.html` (run `python build.py` after editing).
- Section illustrations: `assets/images/sections/` (about, support, enquiry). Replace with your own photos using the same file names.

## Images are PNG now
All site images are PNG (placeholders, logo, backgrounds, section pictures). The original vector files are kept in `source-svg/` for reference and are not used by the website. If a product's image file is missing, `python build.py` copies a generic "Photo coming soon" PNG (`assets/images/placeholder.png`) in its place.
The homepage wallpaper is `assets/images/banners/workshop-wallpaper.jpg`; its strength is set in `assets/css/backgrounds.css`.
The "Request a Quote" button is a floating button under the WhatsApp icon (style: `.qfab` in `assets/css/style.css`).

## Social icons
Facebook, YouTube and Mail icons float under the WhatsApp button. Set `facebook` and `youtube` links in `assets/js/config.js` (the Mail icon uses `email`). Until a link is set, clicking that icon shows a reminder instead of opening a page.

## Enquiry form suggestions
Country and Interested product suggest matches as you type. Countries: `assets/js/countries.js`. Products: taken automatically from `assets/data/products.json` (rebuild with `python build.py` after changing products). Visitors can still type anything not in the list.

## Header search, suggestions, footer and animations (latest)
- **Search icon** (behind "Let's Talk"): click it or press `/`. Suggests categories, products and pages as you type; arrow keys + Enter work. Code: `assets/js/typeahead.js`, styles: `assets/css/extras.css`.
- **Enquiry form**: Country and Interested product now use the same suggestion dropdown (`assets/js/suggest.js`). Typing anything not in the list is still allowed.
- **Footer**: one identical footer on every page (Tel, Fax, Email, Address, "View on map"). Values come from `assets/js/config.js`; the HTML holds the same values as a fallback. Edit the footer once in `build.py` (`site_footer()`), then run `python build.py`.
- **Animations**: `assets/css/extras.css` (section 5) and `assets/js/motion.js` (scroll reveal, header progress line). They switch off automatically for visitors who prefer reduced motion.
- "Consumables" now uses exactly the same font and colour as every other menu item and heading (the special pink style was removed from `style.css`).

## About page: video box and sections
- Words: `templates/about-content.html` (paste into `about.html` between `<main>` tags, or run `python build.py`).
- Video: set `aboutVideo` in `assets/js/config.js` to a YouTube link or a file such as `assets/videos/about.mp4` (put the file in `assets/videos/`). Until set, the play button shows "Video coming soon".
- Poster image behind the play button: `assets/images/banners/workshop-wallpaper.jpg` (change it in the `<img class="vposter">` line of `about.html`).
- Styles: section 7 "ABOUT PAGE" in `assets/css/extras.css`. Player code: `assets/js/video.js`.
