#!/usr/bin/env python3
"""
N.B.S. Jari Merchants — shared layout helpers (header, footer, head, sections).

Used by tools/build.py. Edit constants (phone, address, domain) here.
"""
import json, os, glob, html
from urllib.parse import quote
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMG = os.path.join(ROOT, "assets", "images")

# ----------------------------------------------------------------- constants
SITE = "N.B.S. Jari Merchants"
DOMAIN = "https://www.YOUR-DOMAIN.com"      # replace before publishing
PHONE1, PHONE1_RAW = "+91 93454 49445", "+919345449445"
PHONE2, PHONE2_RAW = "+91 90031 96337", "+919003196337"
WA_NUM = "919345449445"
WA_MSG = "Hello N.B.S. Jari Merchants, I would like to enquire about selling my old silk sarees."
WA_URL = f"https://wa.me/{WA_NUM}?text={quote(WA_MSG)}"
ADDRESS_LINES = ["Door No. 297/196, Gandhi Road,", "Opp. Theradi,", "Kancheepuram – 631501,", "Tamil Nadu, India."]
ADDRESS_ONE = "Door No. 297/196, Gandhi Road, Opp. Theradi, Kancheepuram – 631501, Tamil Nadu, India"
MAPS_SEARCH = "https://www.google.com/maps/search/?api=1&query=" + quote(
    "N.B.S. Jari Merchants, Door No. 297/196, Gandhi Road, Opp. Theradi, Kancheepuram 631501")
TAMIL_LINE = "பழைய பட்டு சேலை சரிகை மதிப்புக்கு நல்ல விலைக்கு வாங்கப்படும்."
TAMIL_ADDR = "கதவு எண். 297/196, காந்தி ரோடு, தேரடி எதிரில், காஞ்சிபுரம் - 631 501."

# ------------------------------------------------------------------- images
def prepare_images():
    """Create a half-width '-sm' copy of every image for srcset (idempotent)."""
    for p in glob.glob(os.path.join(IMG, "*.jpg")):
        base = os.path.basename(p)
        if base.endswith("-sm.jpg") or base == "og-image.jpg":
            continue
        sm = p[:-4] + "-sm.jpg"
        if not os.path.exists(sm):
            im = Image.open(p)
            im.resize((im.width // 2, im.height // 2), Image.LANCZOS).save(sm, quality=78, optimize=True, progressive=True)
    # banner crops from the hero placeholders
    for i in range(1, 5):
        out = os.path.join(IMG, f"PLACEHOLDER-banner-{i}.jpg")
        if not os.path.exists(out):
            im = Image.open(os.path.join(IMG, f"PLACEHOLDER-hero-{i}.jpg"))
            top = int(im.height * (0.15 + 0.1 * i))
            im.crop((0, top, im.width, top + 640)).save(out, quality=78, optimize=True, progressive=True)

_size_cache = {}
def img(name, alt, cls="", eager=False, sizes="(max-width:768px) 100vw, 50vw"):
    f = os.path.join(IMG, name + ".jpg")
    if f not in _size_cache:
        _size_cache[f] = Image.open(f).size
    w, h = _size_cache[f]
    sm = os.path.exists(os.path.join(IMG, name + "-sm.jpg"))
    srcset = f' srcset="assets/images/{name}-sm.jpg {w//2}w, assets/images/{name}.jpg {w}w" sizes="{sizes}"' if sm else ""
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="assets/images/{name}.jpg"{srcset} alt="{html.escape(alt)}" width="{w}" height="{h}" {load}{c}>'

# -------------------------------------------------------------------- icons
SPRITE = """<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">
<symbol id="i-phone" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></symbol>
<symbol id="i-pin" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></g></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" d="M20 6L9 17l-5-5"/></symbol>
<symbol id="i-chev" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" d="M3 12h18M3 6h18M3 18h18"/></symbol>
<symbol id="i-close" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" d="M18 6L6 18M6 6l12 12"/></symbol>
<symbol id="i-left" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" d="M15 18l-6-6 6-6"/></symbol>
<symbol id="i-right" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" d="M9 18l6-6-6-6"/></symbol>
<symbol id="i-up" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" d="M18 15l-6-6-6 6"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" d="M5 12h14M12 5l7 7-7 7"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-scale" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v18M8 21h8M5 7h14M5 7l-3 7a3 3 0 0 0 6 0L5 7zM19 7l-3 7a3 3 0 0 0 6 0l-3-7z"/></g></symbol>
<symbol id="i-gem" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12l4 6-10 13L2 9z"/><path d="M2 9h20M11 3L8 9l4 13 4-13-3-6"/></g></symbol>
<symbol id="i-star" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/></symbol>
<symbol id="i-heart" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></symbol>
<symbol id="i-chat" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></symbol>
<symbol id="i-eye" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8S1 12 1 12z"/><circle cx="12" cy="12" r="3"/></g></symbol>
<symbol id="i-shield" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></g></symbol>
<symbol id="i-user" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></g></symbol>
</svg>"""

def icon(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'

# ------------------------------------------------------------------ content
CATS = [  # slug, title, short description, image, link
    ("old-silk", "Old Silk Sarees", "Pre-owned silk sarees of all kinds, valued with respect for their silk and zari.", "PLACEHOLDER-pattu-01", "old-silk-sarees.html"),
    ("kanchi", "Kanchipuram Pattu Sarees", "Traditional Kanchipuram silk with rich zari borders and woven pallus.", "PLACEHOLDER-kanchipuram-01", "kanchipuram-silk.html"),
    ("mysore", "Mysore Silk Sarees", "Soft, elegant Mysore silk sarees, including those with zari borders.", "PLACEHOLDER-mysore-01", "mysore-silk.html"),
    ("banaras", "Banaras Silk Sarees", "Banaras silk with classic brocade and zari patterns.", "PLACEHOLDER-banaras-01", "banaras-silk.html"),
    ("antique", "Antique Silk Sarees", "Heirloom and antique silk sarees carrying decades of craftsmanship.", "PLACEHOLDER-antique-1", "old-silk-sarees.html"),
    ("silver", "Silver Zari", "Zari from old sarees and borders, assessed with care.", "PLACEHOLDER-zari-01", "zari-products.html#silver-zari"),
    ("dhoti", "Silk Dhotis", "Traditional silk dhotis, including those with zari borders.", "PLACEHOLDER-dhoti-1", "zari-products.html#silk-dhoti"),
    ("blouse", "Zari Blouses", "Zari and brocade blouse pieces from traditional sarees.", "PLACEHOLDER-blouse-1", "zari-products.html#zari-blouses"),
    ("wedding", "Traditional Wedding Sarees", "Wedding and occasion silk sarees kept for years, ready for a new value.", "PLACEHOLDER-wedding-1", "old-silk-sarees.html"),
    ("pattu", "Old Pattu Sarees", "Old pattu sarees in any colour or design, valued on their merit.", "PLACEHOLDER-pattu-02", "old-pattu-sarees.html"),
]

GALLERY = [  # image, category label, caption
    ("PLACEHOLDER-kanchipuram-01", "Kanchipuram", "Kanchipuram silk saree with gold zari border"),
    ("PLACEHOLDER-mysore-01", "Mysore", "Mysore silk saree"),
    ("PLACEHOLDER-banaras-01", "Banaras", "Banaras silk saree with zari work"),
    ("PLACEHOLDER-pattu-01", "Old Pattu", "Old pattu saree"),
    ("PLACEHOLDER-zari-01", "Zari", "Traditional zari border detail"),
    ("PLACEHOLDER-kanchipuram-02", "Kanchipuram", "Kanchipuram pattu pallu"),
    ("PLACEHOLDER-banaras-02", "Banaras", "Banaras brocade pattern"),
    ("PLACEHOLDER-pattu-02", "Old Pattu", "Old pattu saree border"),
    ("PLACEHOLDER-zari-02", "Zari", "Zari motif detail"),
    ("PLACEHOLDER-mysore-02", "Mysore", "Mysore silk saree border"),
    ("PLACEHOLDER-kanchipuram-03", "Kanchipuram", "Kanchipuram silk saree body"),
    ("PLACEHOLDER-pattu-03", "Old Pattu", "Old pattu saree pallu"),
    ("PLACEHOLDER-zari-03", "Zari", "Zari work close-up"),
    ("PLACEHOLDER-banaras-03", "Banaras", "Banaras silk saree border"),
    ("PLACEHOLDER-mysore-03", "Mysore", "Mysore silk saree pallu"),
    ("PLACEHOLDER-kanchipuram-04", "Kanchipuram", "Kanchipuram silk detail"),
    ("PLACEHOLDER-pattu-04", "Old Pattu", "Old pattu saree design"),
    ("PLACEHOLDER-zari-04", "Zari", "Zari thread pattern"),
]
GAL_CATS = ["Kanchipuram", "Mysore", "Banaras", "Old Pattu", "Zari"]

FAQ_CORE = [
    ("Do you buy old silk sarees?", "Yes. N.B.S. Jari Merchants specialises in buying old silk sarees and jari. Call or WhatsApp us with a few details about your saree and we will guide you on the next step."),
    ("Do you buy old Kanchipuram pattu sarees?", "Yes, old Kanchipuram pattu sarees are among the sarees we buy. Please share the details of your saree and we will discuss it with you."),
    ("Do you buy old or used sarees?", "We buy old silk sarees. Whether a particular saree can be purchased depends on its type, condition and zari, so please contact us with the details and we will let you know."),
    ("Do you buy Mysore and Banaras silk sarees?", "Yes. Along with Kanchipuram pattu sarees, we buy old Mysore silk and Banaras silk sarees. Contact us with the details of your saree to discuss it."),
    ("Do you purchase silver zari?", "Yes, silver zari is one of the things we buy. Its value is discussed after the zari has been evaluated, so please contact us for more information."),
    ("How can I enquire about selling my sarees?", "You can call us on +91 93454 49445 or +91 90031 96337, send a WhatsApp message, fill in the enquiry form on our Contact page, or visit us at our Kancheepuram address."),
    ("Where is N.B.S. Jari Merchants located?", "We are at " + ADDRESS_ONE + "."),
]
FAQ_EXTRA = {
    "Enquiry & Evaluation": [
        ("What details should I share when I enquire?", "It helps to mention the type of saree (for example Kanchipuram, Mysore or Banaras), its approximate condition, and whether it has zari borders or a zari pallu. Clear photos make the discussion easier."),
        ("Can you tell me the price over the phone?", "A fair value depends on the saree itself, so we do not quote prices without knowing the details. Please contact us and we will discuss your saree and how an evaluation works."),
        ("Is there any obligation after I enquire?", "No. An enquiry is simply a conversation about your saree. You can decide what to do after you hear back from us."),
    ],
}

STEPS = [
    ("Contact Us", "Call or WhatsApp us, or fill in the enquiry form."),
    ("Share Your Saree Details", "Tell us the type, condition and zari details, with photos if you can."),
    ("Get an Evaluation", "We assess your saree on its quality, silk and zari."),
    ("Discuss the Offer", "We talk through the offer with you openly."),
]

NAV = [
    ("Home", "index.html"),
    ("About Us", "about.html"),
    ("What We Buy", "what-we-buy.html"),
    ("Gallery", "gallery.html"),
    ("FAQ", "faq.html"),
    ("Contact Us", "contact.html"),
]
SUB = [
    ("All Categories", "what-we-buy.html"),
    ("Old Silk Sarees", "old-silk-sarees.html"),
    ("Kanchipuram Silk Sarees", "kanchipuram-silk.html"),
    ("Mysore Silk Sarees", "mysore-silk.html"),
    ("Banaras Silk Sarees", "banaras-silk.html"),
    ("Old Pattu Sarees", "old-pattu-sarees.html"),
    ("Silver Zari", "zari-products.html#silver-zari"),
    ("Silk Dhoti", "zari-products.html#silk-dhoti"),
    ("Zari Blouses", "zari-products.html#zari-blouses"),
]
SUB_PAGES = {"old-silk-sarees.html", "kanchipuram-silk.html", "mysore-silk.html", "banaras-silk.html",
             "old-pattu-sarees.html", "zari-products.html"}

LOGO = "assets/logo/nbs-logo-600.png"
LOGO_W, LOGO_H = Image.open(os.path.join(ROOT, "assets/logo/nbs-logo-600.png")).size

def logo(cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<img src="{LOGO}" srcset="assets/logo/nbs-logo-600.png 600w, assets/logo/nbs-logo-1200.png 1200w" '
            f'sizes="180px" alt="N.B.S. Jari Merchants logo" width="{LOGO_W}" height="{LOGO_H}"{c}>')

# ------------------------------------------------------------ shared layout
def header(active):
    items = []
    for label, href in NAV:
        cur = ' aria-current="page"' if (href == active or (href == "what-we-buy.html" and active in SUB_PAGES)) else ""
        if href == "what-we-buy.html":
            subs = "".join(f'<li><a href="{h}">{l}</a></li>' for l, h in SUB)
            items.append(
                f'<li class="has-sub"><a href="{href}"{cur}>{label}</a>'
                f'<button type="button" aria-expanded="false" aria-label="Show What We Buy submenu">{icon("chev","icon chev")}</button>'
                f'<ul class="submenu">{subs}</ul></li>')
        else:
            items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<div class="topbar"><div class="container">
  <span class="tb-tag">Old Silk Sarees Jari Value | Good Price Buyer</span>
  <div class="tb-phones"><a href="tel:{PHONE1_RAW}">{icon("phone")} {PHONE1}</a><a href="tel:{PHONE2_RAW}">{icon("phone")} {PHONE2}</a></div>
</div></div>
<header class="site-header"><div class="container header-inner">
  <a class="brand" href="index.html" aria-label="N.B.S. Jari Merchants — home">{logo()}</a>
  <nav class="main-nav" id="main-nav" aria-label="Main navigation">
    <div class="nav-head mobile-only" style="display:none">{logo()}<button type="button" class="nav-close" aria-label="Close menu">{icon("close")}</button></div>
    <ul class="nav-list">{"".join(items)}</ul>
    <a class="btn btn-primary btn-sm header-cta nav-cta-desktop" href="contact.html#enquiry">Enquire Now</a>
    <a class="btn btn-gold nav-cta-mobile mobile-only" href="contact.html#enquiry">Enquire Now</a>
    <p class="nav-contact mobile-only">Call us<a href="tel:{PHONE1_RAW}">{PHONE1}</a><a href="tel:{PHONE2_RAW}">{PHONE2}</a></p>
  </nav>
  <button type="button" class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="main-nav">{icon("menu")}</button>
</div><div class="nav-overlay"></div></header>'''

def footer():
    cats = "".join(f'<li><a href="{h}">{l}</a></li>' for l, h in SUB[1:])
    quick = "".join(f'<li><a href="{h}">{l}</a></li>' for l, h in
                    [("Home", "index.html"), ("About Us", "about.html"), ("What We Buy", "what-we-buy.html"),
                     ("Gallery", "gallery.html"), ("FAQ", "faq.html"), ("Blog", "blog.html"), ("Contact Us", "contact.html")])
    return f'''<footer class="site-footer"><div class="container footer-top">
  <div><a class="footer-logo" href="index.html" aria-label="N.B.S. Jari Merchants — home">{logo()}</a>
    <p>Buyers of old silk sarees and jari from Kancheepuram, treating every traditional saree with respect and a fair, transparent evaluation.</p>
    <p lang="ta">{TAMIL_LINE}</p></div>
  <div><h3>Quick Links</h3><ul class="f-links">{quick}</ul></div>
  <div><h3>What We Buy</h3><ul class="f-links">{cats}</ul></div>
  <div><h3>Contact Details</h3><ul class="f-contact">
    <li>{icon("pin")}<span><strong>N.B.S. Jari Merchants</strong><br>Proprietor: N.B. Stalin<br>{"<br>".join(ADDRESS_LINES)}</span></li>
    <li>{icon("phone")}<span><a href="tel:{PHONE1_RAW}">{PHONE1}</a><br><a href="tel:{PHONE2_RAW}">{PHONE2}</a></span></li>
    <li>{icon("wa")}<span><a href="{WA_URL}" target="_blank" rel="noopener">Chat on WhatsApp</a></span></li>
  </ul></div>
</div>
<div class="footer-bottom"><div class="container">
  <span>&copy; <span id="year">2026</span> N.B.S. Jari Merchants. All rights reserved.</span>
  <nav aria-label="Legal"><a href="privacy-policy.html">Privacy Policy</a><a href="terms-and-conditions.html">Terms &amp; Conditions</a></nav>
</div></div></footer>
<div class="float-stack">
  <button type="button" class="fab fab-top" aria-label="Back to top">{icon("up")}</button>
  <a class="fab fab-call" href="tel:{PHONE1_RAW}" aria-label="Call N.B.S. Jari Merchants">{icon("phone")}</a>
  <a class="fab fab-wa" href="{WA_URL}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{icon("wa")}</a>
</div>
<nav class="sticky-bar" aria-label="Quick contact">
  <a href="tel:{PHONE1_RAW}">{icon("phone")}CALL</a>
  <a href="{WA_URL}" target="_blank" rel="noopener">{icon("wa")}WHATSAPP</a>
  <a href="contact.html#enquiry">{icon("chat")}ENQUIRE</a>
</nav>'''

def local_business_ld():
    return {
        "@context": "https://schema.org", "@type": "LocalBusiness",
        "name": SITE, "description": "Buyers of old silk sarees and jari in Kancheepuram, Tamil Nadu.",
        "url": DOMAIN + "/", "image": DOMAIN + "/assets/logo/nbs-logo-1200.png",
        "telephone": [PHONE1_RAW, PHONE2_RAW], "founder": {"@type": "Person", "name": "N.B. Stalin"},
        "address": {"@type": "PostalAddress", "streetAddress": "Door No. 297/196, Gandhi Road, Opp. Theradi",
                    "addressLocality": "Kancheepuram", "addressRegion": "Tamil Nadu", "postalCode": "631501", "addressCountry": "IN"},
    }

def crumbs_ld(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f"{DOMAIN}/{h}"} for i, (n, h) in enumerate(trail)]}

def page(fname, title, desc, body, active=None, trail=None, ld=None, scripts=(), noindex=False, og_image="og-image.jpg"):
    """Wrap body content with head, header, footer and scripts and write it out."""
    ld = list(ld or [])
    if trail:
        ld.append(crumbs_ld(trail))
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    robots = '<meta name="robots" content="noindex,follow">\n' if noindex else ""
    full_title = f"{title} | {SITE}"
    scripts_html = "".join(f'<script src="js/{s}" defer></script>\n' for s in ["main.js", *scripts])
    out = f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
{robots}<link rel="canonical" href="{DOMAIN}/{fname}">
<meta name="theme-color" content="#680619">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{DOMAIN}/{fname}">
<meta property="og:image" content="{DOMAIN}/assets/images/{og_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="64x64" href="assets/icons/favicon-64.png">
<link rel="apple-touch-icon" href="assets/icons/favicon-256.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Noto+Sans+Tamil:wght@400;600&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
<link rel="stylesheet" href="css/animations.css">
<link rel="stylesheet" href="css/responsive.css">
{ld_html}</head>
<body>
{SPRITE}
{header(active or fname)}
<main id="main">
{body}
</main>
{footer()}
{scripts_html}</body>
</html>
'''
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(out)

# ----------------------------------------------------------- section helpers
def section_head(eyebrow, title, lead="", h="h2"):
    l = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<div class="section-head reveal"><span class="eyebrow">{eyebrow}</span><{h}>{title}</{h}><div class="ornament"><i></i></div>{l}</div>'

def banner(title, sub, trail, n=1):
    crumb = "".join(
        f'<li><a href="{h}">{t}</a></li>' if i < len(trail) - 1 else f'<li aria-current="page">{t}</li>'
        for i, (t, h) in enumerate(trail))
    return f'''<section class="page-banner">{img(f"PLACEHOLDER-banner-{n}", "", eager=True, sizes="100vw")}
<div class="container"><ol class="breadcrumb" aria-label="Breadcrumb">{crumb}</ol>
<h1>{title}</h1><p>{sub}</p></div></section><div class="zari-strip thin" aria-hidden="true"></div>'''

def cat_cards(items):
    out = []
    for i, (slug, t, d, im, link) in enumerate(items):
        out.append(f'''<article class="card reveal" style="--d:{(i % 3) * .1}s"><a class="card-img" href="{link}" tabindex="-1" aria-hidden="true">{img(im, t + " — N.B.S. Jari Merchants buys these", sizes="(max-width:768px) 100vw, (max-width:1024px) 50vw, 33vw")}</a>
<div class="card-body"><h3>{t}</h3><p>{d}</p><a class="link-arrow" href="{link}">Explore More {icon("arrow")}</a></div></article>''')
    return '<div class="grid grid-3">' + "".join(out) + "</div>"

def steps_html():
    return '<ol class="steps">' + "".join(
        f'<li class="step reveal" style="--d:{i*.12}s"><span class="n" aria-hidden="true">0{i+1}</span><div><h3><span class="sr-only">Step {i+1}: </span>{t}</h3><p>{d}</p></div></li>'
        for i, (t, d) in enumerate(STEPS)) + "</ol>"

def cta_band(title="HAVE OLD SILK SAREES? DISCOVER THEIR VALUE.",
             text="Connect with N.B.S. Jari Merchants for more information about selling your old silk sarees."):
    return f'''<section class="cta-band"><div class="glow"></div><div class="container reveal">
<span class="eyebrow" style="color:var(--gold-light)">N.B.S. Jari Merchants</span>
<h2>{title}</h2><p>{text}</p>
<div class="btns"><a class="btn btn-gold" href="tel:{PHONE1_RAW}">{icon("phone")} Call Now</a>
<a class="btn btn-outline-light" href="{WA_URL}" target="_blank" rel="noopener">{icon("wa")} WhatsApp Us</a></div></div></section>'''

def faq_items(items, start_open=False):
    out = []
    for i, (q, a) in enumerate(items):
        out.append(f'''<div class="faq-item"><h3 style="margin:0"><button type="button" class="faq-q" aria-expanded="false">{q}<span class="plus">{icon("plus")}</span></button></h3>
<div class="faq-a" aria-hidden="true"><div><p>{a}</p></div></div></div>''')
    return "".join(out)

def gallery_html(items, cats=GAL_CATS, gid="gal", filters=True):
    bar = ""
    if filters:
        btns = '<button type="button" class="active" data-filter="all" aria-pressed="true">All</button>' + "".join(
            f'<button type="button" data-filter="{c}" aria-pressed="false">{c}</button>' for c in cats)
        bar = f'<div class="filters" data-target="#{gid}" role="group" aria-label="Filter gallery">{btns}</div>'
    tiles = "".join(
        f'<button type="button" class="g-item" data-cat="{c}" data-caption="{html.escape(cap)}" aria-label="View larger: {html.escape(cap)}">'
        f'{img(im, cap, sizes="(max-width:768px) 50vw, 25vw")}<span class="cap">{c}</span></button>'
        for im, c, cap in items)
    return f'{bar}<div class="masonry" id="{gid}" data-gallery>{tiles}</div>'

def contact_blocks():
    info = f'''<div class="info-card reveal-left">
<span class="eyebrow" style="color:var(--gold-light)">Get in touch</span>
<h2>N.B.S. JARI MERCHANTS</h2>
<div class="row"><span class="ico">{icon("user")}</span><div><h4>Proprietor</h4><p>N.B. Stalin</p></div></div>
<div class="row"><span class="ico">{icon("pin")}</span><div><h4>Address</h4><p>{"<br>".join(ADDRESS_LINES)}</p><p lang="ta" style="margin-top:8px;font-size:.88rem;opacity:.9">{TAMIL_ADDR}</p></div></div>
<div class="row"><span class="ico">{icon("phone")}</span><div><h4>Phone</h4><p><a href="tel:{PHONE1_RAW}">{PHONE1}</a><br><a href="tel:{PHONE2_RAW}">{PHONE2}</a></p></div></div>
<div class="btns"><a class="btn btn-gold" href="tel:{PHONE1_RAW}">{icon("phone")} Click to Call</a>
<a class="btn btn-wa" href="{WA_URL}" target="_blank" rel="noopener">{icon("wa")} WhatsApp Enquiry</a></div></div>'''
    opts = "".join(f'<option>{o}</option>' for o in [
        "Old Silk Saree", "Kanchipuram Silk Saree", "Mysore Silk Saree", "Banaras Silk Saree", "Old Pattu Saree",
        "Antique Silk Saree", "Wedding Saree", "Silver Zari", "Silk Dhoti", "Zari Blouse", "Other"])
    form = f'''<div class="form-card reveal-right" id="enquiry"><h2 style="font-size:2rem">Send an Enquiry</h2>
<p class="lead" style="font-size:.95rem">Fill in the details below. Your enquiry opens in WhatsApp as a ready-to-send message to N.B.S. Jari Merchants.</p>
<form id="enquiry-form" novalidate>
<div class="field"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required aria-describedby="e-name"><span class="err" id="e-name" role="alert"></span></div>
<div class="field"><label for="f-phone">Phone Number</label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="e.g. 93454 49445" required aria-describedby="e-phone"><span class="err" id="e-phone" role="alert"></span></div>
<div class="field"><label for="f-type">Saree Type</label><select id="f-type" name="type" required aria-describedby="e-type"><option value="">Select saree / product type</option>{opts}</select><span class="err" id="e-type" role="alert"></span></div>
<div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" required aria-describedby="e-msg" placeholder="Tell us about your saree — condition, zari, colour, etc."></textarea><span class="err" id="e-msg" role="alert"></span></div>
<button class="btn btn-primary" type="submit">{icon("wa")} Send via WhatsApp</button>
<p class="form-status" role="status" aria-live="polite"></p>
<p class="form-note">This website does not store your details. Your enquiry is only sent when you press Send in WhatsApp. Prefer to talk? Call <a href="tel:{PHONE1_RAW}">{PHONE1}</a>.</p>
</form></div>'''
    return info, form

def map_box():
    return f'''<div class="map-box reveal"><div><span class="pin">{icon("pin")}</span>
<h3>Find Us in Kancheepuram</h3><p>{ADDRESS_ONE}</p>
<!-- MAP_EMBED: once the exact Google Maps pin is verified, replace this box with the official Google Maps embed <iframe>. -->
<p class="form-note">An embedded map will be added once the exact location pin has been verified.</p>
<a class="btn btn-outline" href="{MAPS_SEARCH}" target="_blank" rel="noopener">{icon("pin")} Search on Google Maps</a></div></div>'''
