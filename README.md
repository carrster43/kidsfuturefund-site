# kidsfuturefund.org

The website of KIDS Future Fund, a 501(c)(3) nonprofit (EIN 41-4397897).

A small static site: hand-built HTML and CSS, no framework, no scripts, no
trackers. Hosted on GitHub Pages.

## Editing

The HTML is generated. Edit the copy in `build.py`, then:

    python3 build.py

`styles.css` is edited by hand. Never hand-edit an `.html` file; the next
build overwrites it.

## The three switches (top of `build.py`)

| Switch | Now | What it does |
|---|---|---|
| `DONATE_URL` | empty | Paste the Stripe Payment Link here to open giving. Adds the donate button, the tax receipt wording and the Mississippi disclosure. |
| `LIVE_ON_DOMAIN` | `False` | Set `True` at the DNS cutover. Writes `CNAME` and `sitemap.xml`, removes `noindex`. |
| `MAILING_ADDRESS` | empty | A PO Box to show on the About page. Never a street address. |

## Images

    python3 make_assets.py "/path/to/emblem.png"

rebuilds everything in `assets/` from the square brand emblem.

## Google Search Console

`googlefabe98d4f9c52643.html` proves ownership of `https://kidsfuturefund.org/` to Google Search
Console. Do not delete it: the property loses verification if the file goes away. `build.py` does
not touch it.
