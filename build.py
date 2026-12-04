#!/usr/bin/env python3
"""Generate the KIDS Future Fund site.

    python3 build.py

Every .html file here is written by this script, so edit the copy below and
rebuild; never hand-edit the HTML. styles.css IS hand-edited.

THE THREE SWITCHES. Everything that changes at launch is one of these.
"""
import datetime
import html
import re
import sys
from pathlib import Path

# 1. Stripe Payment Link from KIDS Future Fund's OWN Stripe account.
#    Empty = giving is closed: no donate button, no solicitation wording.
#    Do not fill this in until the Mississippi charity registration is done.
DONATE_URL = ""

# 2. The Mississippi disclosure shown beside the donate button. Confirm the
#    exact wording with the Secretary of State Charities Division at
#    registration. It is only printed once DONATE_URL is set.
MS_DISCLOSURE = (
    "The official registration and financial information of KIDS Future Fund "
    "may be obtained from the Mississippi Secretary of State's office by "
    "calling 1-888-236-6167. Registration by the Secretary of State does not "
    "imply endorsement."
)

# 3. False while the site is only on the github.io address: pages carry
#    noindex and no CNAME is written. Flip to True at the DNS cutover.
LIVE_ON_DOMAIN = False

# Optional. A PO Box only, never a street address. Empty = not shown.
MAILING_ADDRESS = ""

DOMAIN = "kidsfuturefund.org"
PAGES_URL = "https://carrster43.github.io/kidsfuturefund-site"
SITE_URL = f"https://{DOMAIN}" if LIVE_ON_DOMAIN else PAGES_URL
BASE_PATH = "/" if LIVE_ON_DOMAIN else "/kidsfuturefund-site/"

NAME = "KIDS Future Fund"
EIN = "41-4397897"
EMAIL = "info@kidsfuturefund.org"
TAX_LINE = (f"{NAME} is a 501(c)(3) nonprofit, EIN {EIN}. Donations are "
            "tax-deductible to the extent allowed by law.")
YEAR = datetime.date.today().year
UPDATED = "December 4, 2026"
GIVING_OPEN = bool(DONATE_URL)

HERE = Path(__file__).parent
MAILTO = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'


# --------------------------------------------------------------- the shell

def shell(*, path, title, desc, body, current="", index=True):
    """Wrap a page body in the shared head, header and footer.

    `path` is the page's folder ("" for the root, "about/" and so on). All
    links are relative to it so the site works at a domain root and in the
    github.io subfolder alike.
    """
    rel = "../" * path.count("/")
    home = rel or "./"
    url = f"{SITE_URL}/{path}"
    robots = "" if (index and LIVE_ON_DOMAIN) else '<meta name="robots" content="noindex">\n'
    canonical = f'<link rel="canonical" href="{url}">\n' if (index and LIVE_ON_DOMAIN) else ""

    def nav(href, label, key, cls=""):
        cur = ' aria-current="page"' if key == current else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a href="{href}"{c}{cur}>{label}</a>'

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{robots}{canonical}<meta name="theme-color" content="#091f2c">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/assets/share-card.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="{rel}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{rel}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{rel}styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="{home}">
      <img src="{rel}assets/emblem-192.png" alt="" width="46" height="46">
      <span><b>KIDS</b> Future Fund</span>
    </a>
    <nav class="nav" aria-label="Main">
      {nav(home, "Home", "home")}
      {nav(rel + "about/", "About", "about")}
      {nav(rel + "donate/", "Donate", "donate", "nav-give")}
    </nav>
  </div>
</header>
<div class="goldbar"></div>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-top">
      <div>
        <p class="foot-brand"><b>KIDS</b> Future Fund</p>
        <div>Knowledge. Investment. Discipline. Success.</div>
      </div>
      <nav class="foot-nav" aria-label="Footer">
        <a href="{home}">Home</a>
        <a href="{rel}about/">About</a>
        <a href="{rel}donate/">Donate</a>
        <a href="{rel}privacy/">Privacy</a>
        <a href="mailto:{EMAIL}">Contact</a>
      </nav>
    </div>
    <div class="foot-legal">
      <p>&copy; {YEAR} {NAME}. A 501(c)(3) nonprofit, EIN {EIN}.</p>
      <p>General financial education only. Nothing on this site is investment, tax or legal advice.</p>
    </div>
  </div>
</footer>
</body>
</html>
"""


# ------------------------------------------------------------------- pages

def home():
    if GIVING_OPEN:
        cta = '<a class="btn btn-gold btn-big" href="donate/">Donate</a>'
        band_cta = '<a class="btn btn-gold btn-big" href="donate/">Donate now</a>'
    else:
        cta = '<a class="btn btn-gold btn-big" href="donate/">Giving opens soon</a>'
        band_cta = '<a class="btn btn-gold btn-big" href="donate/">See how to give</a>'
    body = f"""<section class="hero">
  <div class="wrap hero-in">
    <img class="hero-art" src="assets/emblem-512.png" width="300" height="300"
         alt="KIDS Future Fund emblem: three children climbing a rising arrow beside stacks of coins">
    <div>
      <p class="eyebrow">Knowledge &middot; Investment &middot; Discipline &middot; Success</p>
      <h1>Investing in children today. <em>Growing their future tomorrow.</em></h1>
      <p class="lead">{NAME} is a 501(c)(3) nonprofit built to seed real investment accounts for
      children and teach the habits that make money grow. Children of Gold Star families and
      catastrophically disabled veterans come first.</p>
      <div class="cta-row">
        {cta}
        <a class="btn btn-ghost btn-big" href="about/">About the fund</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">The idea</p>
      <h2>Most kids learn to spend. Few learn how money grows.</h2>
      <p>Time is the one advantage a child has over every adult investor. An account opened in
      childhood has decades to compound, and a child who watches it grow learns what no lecture
      can teach. Our mission is to put both in a child's hands: the account and the understanding.</p>
    </div>
    <div class="grid three">
      <div class="card">
        <h3>An account in the child's name</h3>
        <p>Gifts fund custodial investment accounts (UTMA/UGMA). The family opens and controls
        the account. The money belongs to the child.</p>
      </div>
      <div class="card">
        <h3>Lessons that last</h3>
        <p>Plain, age-appropriate teaching on saving, compound growth and patience, for children
        and for the adults raising them.</p>
      </div>
      <div class="card">
        <h3>Veteran families first</h3>
        <p>Children of Gold Star families and catastrophically disabled veterans have priority
        for enrollment and funding.</p>
      </div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">What K.I.D.S. stands for</p>
      <h2>Four things a child carries for life</h2>
    </div>
    <div class="grid four">
      <div class="card pillar"><div class="letter" aria-hidden="true">K</div><h3>Knowledge</h3>
        <p>How saving, investing and compound growth work, taught early so it sticks.</p></div>
      <div class="card pillar"><div class="letter" aria-hidden="true">I</div><h3>Investment</h3>
        <p>A real account with real money in it, in the child's own name.</p></div>
      <div class="card pillar"><div class="letter" aria-hidden="true">D</div><h3>Discipline</h3>
        <p>The habit of letting money grow instead of spending it.</p></div>
      <div class="card pillar"><div class="letter" aria-hidden="true">S</div><h3>Success</h3>
        <p>A young adult who owns assets and understands them.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">How the program works</p>
      <h2>Simple, transparent and family controlled</h2>
    </div>
    <ol class="steps">
      <li><h3>The family opens the account</h3>
        <p>A parent or guardian opens a custodial investment account (UTMA/UGMA) in the child's
        name and keeps control of it.</p></li>
      <li><h3>We verify</h3>
        <p>{NAME} confirms the child, the account and who owns it, so every gift reaches the
        right family.</p></li>
      <li><h3>Donor gifts go in</h3>
        <p>Contributions from donors are placed into the verified account, in the child's name.</p></li>
      <li><h3>The child learns as it grows</h3>
        <p>Families receive financial literacy lessons and guides, so the child grows up knowing
        what they own and why it matters.</p></li>
    </ol>
    <p style="margin-top:22px">To ask about enrolling a child, email {MAILTO}.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <h2>Your gift becomes a child's first investment</h2>
    <p>It helps open an investment account in a child's name and teaches the family how to
    grow it.</p>
    <div class="cta-row">{band_cta}</div>
  </div>
</section>"""
    return shell(
        path="", current="home", body=body,
        title=f"{NAME} | Investment accounts and financial literacy for children",
        desc=(f"{NAME} is a 501(c)(3) nonprofit that funds custodial investment accounts for "
              "children and teaches financial literacy, with priority for Gold Star families "
              "and catastrophically disabled veterans."))


def donate():
    if GIVING_OPEN:
        give = f"""<div class="notice give-box">
      <h2>Make your gift</h2>
      <p>You choose the amount. Give once or every month.</p>
      <a class="btn btn-gold btn-big" href="{html.escape(DONATE_URL)}" rel="noopener">Donate securely</a>
      <p class="fine">Payments are processed by Stripe. {NAME} never sees or stores your card number.</p>
    </div>"""
        receipts = f"""<h2>Tax receipts</h2>
    <p>{TAX_LINE}</p>
    <p>Stripe emails your receipt as soon as your gift goes through. No goods or services are
    provided in exchange for contributions.</p>
    <p class="fine">{MS_DISCLOSURE}</p>"""
    else:
        subject = "Tell%20me%20when%20giving%20opens"
        give = f"""<div class="notice">
      <h2>Online giving opens soon</h2>
      <p>We are completing our payment setup and state registration so that every gift is
      handled the right way from the first dollar. The donate button will appear on this page
      the day giving opens.</p>
      <p>Want to hear when it does? Send us a note and we will let you know.</p>
      <p><a class="btn btn-line" href="mailto:{EMAIL}?subject={subject}">Email me when giving opens</a></p>
    </div>"""
        receipts = f"""<h2>Who we are</h2>
    <p>{NAME} is a 501(c)(3) nonprofit, EIN {EIN}, incorporated in Mississippi.
    <a href="../about/">More about the fund</a>.</p>"""

    body = f"""<section class="hero page-hero">
  <div class="wrap hero-in">
    <p class="eyebrow">Donate</p>
    <h1>Give a child a head start</h1>
    <p class="lead">Every gift helps fund an investment account in a child's name and the
    lessons that go with it.</p>
  </div>
</section>

<section class="section">
  <div class="wrap narrow prose">
    {give}
    <h2>Where your gift goes</h2>
    <ul>
      <li><strong>Custodial investment accounts</strong> (UTMA/UGMA) opened in children's names.</li>
      <li><strong>Priority for veteran families:</strong> children of Gold Star families and
      catastrophically disabled veterans.</li>
      <li><strong>Financial literacy education</strong> for children, youth and their families.</li>
    </ul>
    <p>Gifts to {NAME} are used only for this mission.</p>
    {receipts}
    <p>Questions about giving? Email {MAILTO}.</p>
  </div>
</section>"""
    return shell(
        path="donate/", current="donate", body=body,
        title=f"Donate | {NAME}",
        desc=(f"Give to {NAME}, a 501(c)(3) nonprofit funding investment accounts and "
              "financial literacy for children."))


def about():
    address = (f"<div><dt>Mailing address</dt><dd>{html.escape(MAILING_ADDRESS)}</dd></div>"
               if MAILING_ADDRESS else "")
    disclosure = f'<p class="fine">{MS_DISCLOSURE}</p>' if GIVING_OPEN else ""
    body = f"""<section class="hero page-hero">
  <div class="wrap hero-in">
    <p class="eyebrow">About</p>
    <h1>About {NAME}</h1>
    <p class="lead">A Mississippi nonprofit with one job: give children an early start as investors.</p>
  </div>
</section>

<section class="section">
  <div class="wrap narrow prose">
    <h2>Our mission</h2>
    <p>{NAME} establishes and funds custodial investment accounts (UTMA/UGMA) for children and
    provides financial literacy education to children, youth and their families.</p>
    <p>K.I.D.S. stands for <strong>Knowledge, Investment, Discipline and Success</strong>, the
    four things we want every child in the program to carry into adult life.</p>

    <h2>Why veteran families come first</h2>
    <p>Some families have already given more than most of us will ever be asked to give.
    Children of Gold Star families and catastrophically disabled veterans have priority for
    enrollment and funding. The program is open to all families, and these families are at the
    front of the line.</p>

    <h2>The organization</h2>
    <dl class="facts">
      <div><dt>Legal name</dt><dd>{NAME}</dd></div>
      <div><dt>Tax status</dt><dd>501(c)(3) nonprofit. Donations are tax-deductible to the extent allowed by law.</dd></div>
      <div><dt>EIN</dt><dd>{EIN}</dd></div>
      <div><dt>Incorporated</dt><dd>Mississippi, February 20, 2026</dd></div>
      <div><dt>Based in</dt><dd>Diamondhead, Mississippi</dd></div>
      <div><dt>Leadership</dt><dd>Jeffrey L. Carrier, Founder and President</dd></div>
      <div><dt>Contact</dt><dd>{MAILTO}</dd></div>
      {address}
    </dl>
    <p>{NAME} is governed by a board of directors. Under its articles of incorporation, no part
    of its net earnings may benefit any director, officer or other private person.</p>
    {disclosure}

    <h2>A note on advice</h2>
    <p>{NAME} teaches general financial literacy. Nothing on this site is investment, tax or
    legal advice, and all investments can lose value.</p>

    <p style="margin-top:28px"><a class="btn btn-line" href="../donate/">How to give</a></p>
  </div>
</section>"""
    return shell(
        path="about/", current="about", body=body,
        title=f"About | {NAME}",
        desc=(f"{NAME} is a Mississippi 501(c)(3) nonprofit, EIN {EIN}, that funds custodial "
              "investment accounts and financial literacy for children."))


def thank_you():
    body = f"""<section class="hero page-hero">
  <div class="wrap hero-in">
    <p class="eyebrow">Thank you</p>
    <h1>Thank you for your gift</h1>
    <p class="lead">It is on its way to work for a child's future.</p>
  </div>
</section>

<section class="section">
  <div class="wrap narrow prose">
    <h2>Your receipt</h2>
    <p>Stripe has emailed your receipt. Keep it for your tax records. {TAX_LINE} No goods or
    services were provided in exchange for your gift.</p>
    <p>Questions about your gift? Email {MAILTO}.</p>
    <p style="margin-top:28px"><a class="btn btn-line" href="../">Back to the home page</a></p>
  </div>
</section>"""
    return shell(path="thank-you/", body=body, index=False,
                 title=f"Thank you | {NAME}",
                 desc=f"Thank you for giving to {NAME}.")


def privacy():
    if GIVING_OPEN:
        giving = f"""<p>Gifts are processed by Stripe on Stripe's own secure page, and Stripe collects your
    payment details there. {NAME} receives your name, email address, gift amount and date so
    that we can send a receipt and keep the records the law requires. We never see or store
    your card number.</p>"""
    else:
        giving = f"""<p>This site does not take payments yet. When online giving opens, gifts will be processed
    by Stripe on Stripe's own secure page. {NAME} will receive a donor's name, email address,
    gift amount and date in order to send a receipt and keep the records the law requires,
    and will never see or store a card number.</p>"""
    body = f"""<section class="hero page-hero">
  <div class="wrap hero-in">
    <p class="eyebrow">Privacy</p>
    <h1>Privacy</h1>
    <p class="lead">Short, because this site asks very little of you.</p>
  </div>
</section>

<section class="section">
  <div class="wrap narrow prose">
    <h2>What this site collects</h2>
    <p>Nothing. This site has no forms, no accounts, no cookies, no analytics and no advertising
    trackers. It loads no fonts, scripts or images from other companies.</p>

    <h2>Hosting</h2>
    <p>The site is hosted on GitHub Pages. Like any web host, GitHub may log technical details
    such as your IP address in order to run and protect its service. See the
    <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub
    privacy statement</a>.</p>

    <h2>Donations</h2>
    {giving}

    <h2>Email</h2>
    <p>If you email us, we use your address to reply to you. We do not sell, rent or trade
    donor or contact information.</p>

    <h2>Children</h2>
    <p>This site is written for adults. We do not knowingly collect information from children.</p>

    <h2>Contact</h2>
    <p>Questions about privacy? Email {MAILTO}.</p>
    <p class="fine">Last updated {UPDATED}.</p>
  </div>
</section>"""
    return shell(path="privacy/", body=body, title=f"Privacy | {NAME}",
                 desc=f"The {NAME} website collects no personal information.")


def not_found():
    """Served by GitHub Pages at any missing URL, so its links are absolute."""
    b = BASE_PATH
    page = shell(path="", body=f"""<section class="hero page-hero">
  <div class="wrap hero-in">
    <p class="eyebrow">Page not found</p>
    <h1>That page is not here</h1>
    <p class="lead">The site is small now, so what you need is one click away.</p>
    <div class="cta-row">
      <a class="btn btn-gold" href="{b}">Home</a>
      <a class="btn btn-ghost" href="{b}about/">About</a>
      <a class="btn btn-ghost" href="{b}donate/">Donate</a>
    </div>
  </div>
</section>""", index=False, title=f"Page not found | {NAME}",
                 desc="That page is not here.")
    # Re-root every relative link: a 404 can be served from any depth.
    page = re.sub(r'(href|src)="(assets/|styles\.css|about/|donate/|privacy/)', rf'\1="{b}\2', page)
    return page.replace('href="./"', f'href="{b}"')


# ------------------------------------------------------------------- write

PAGES = {
    "index.html": home,
    "donate/index.html": donate,
    "about/index.html": about,
    "thank-you/index.html": thank_you,
    "privacy/index.html": privacy,
    "404.html": not_found,
}
INDEXED = ["", "about/", "donate/", "privacy/"]


def check(name, text):
    """The house rules, enforced: no em or en dashes, no dead local links."""
    for bad in ("—", "–"):
        if bad in text:
            sys.exit(f"{name}: contains a dash character (U+{ord(bad):04X})")
    if name == "404.html":
        return
    folder = (HERE / name).parent
    for href in re.findall(r'(?:href|src)="([^"#]+)"', text):
        if re.match(r"(https?:|mailto:)", href):
            continue
        target = (folder / href).resolve()
        if target.is_dir():
            target = target / "index.html"
        if not target.exists():
            sys.exit(f"{name}: dead link {href}")


def main():
    built = {name: fn() for name, fn in PAGES.items()}
    for name, text in built.items():
        out = HERE / name
        out.parent.mkdir(exist_ok=True)
        out.write_text(text, encoding="utf-8")
    for name, text in built.items():  # after writing, so links can resolve
        check(name, text)

    (HERE / ".nojekyll").write_text("")
    robots = "User-agent: *\nAllow: /\n"
    cname, sitemap = HERE / "CNAME", HERE / "sitemap.xml"
    if LIVE_ON_DOMAIN:
        robots += f"\nSitemap: {SITE_URL}/sitemap.xml\n"
        cname.write_text(DOMAIN + "\n")
        today = datetime.date.today().isoformat()
        urls = "".join(f"  <url><loc>{SITE_URL}/{p}</loc><lastmod>{today}</lastmod></url>\n"
                       for p in INDEXED)
        sitemap.write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                           f"{urls}</urlset>\n")
    else:
        cname.unlink(missing_ok=True)
        sitemap.unlink(missing_ok=True)
    (HERE / "robots.txt").write_text(robots)

    print(f"built {len(PAGES)} pages for {SITE_URL}")
    print(f"  giving: {'OPEN' if GIVING_OPEN else 'closed (no donate button)'}")
    print(f"  domain: {'LIVE, indexable, CNAME written' if LIVE_ON_DOMAIN else 'github.io only, noindex'}")


if __name__ == "__main__":
    main()
