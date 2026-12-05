#!/usr/bin/env python3
"""
N.B.S. Jari Merchants — static site generator.

Every output page is plain, standalone HTML (works from file:// or any static host).
This script keeps the shared header/footer and repeated sections identical on all
pages. Edit content here (or constants in tools/layout.py), then run from the
project root:

    python3 tools/build.py

Requires Pillow (reads image sizes and creates small responsive copies).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import *
import layout

prepare_images()

def ctas(*pairs):
    return "".join(pairs)

HOME = ("Home", "index.html")

# =============================================================== HOME
def home():
    slides_data = [
        ("YOUR OLD SILK SAREES DESERVE THE RIGHT VALUE", "Turn your treasured old silk sarees into valuable returns with N.B.S. Jari Merchants.",
         "SELL YOUR OLD SAREE", "contact.html#enquiry", "PLACEHOLDER-hero-1", "Rich burgundy silk saree with gold zari border"),
        ("WE VALUE TRADITION. WE VALUE YOUR SILK.", "Expert evaluation and attractive prices for old silk sarees and precious zari.",
         "CONTACT US", "contact.html", "PLACEHOLDER-hero-2", "Traditional silk saree with intricate zari work"),
        ("THE RIGHT VALUE FOR YOUR PRECIOUS JARI", "Trusted buying services for traditional silk sarees and zari collections.",
         "GET A FREE ENQUIRY", "contact.html#enquiry", "PLACEHOLDER-hero-3", "Gold zari detail on traditional silk"),
        ("YOUR TRUSTED OLD SILK SAREE BUYER", "Bringing value to traditional silk craftsmanship.",
         "CALL NOW", f"tel:{PHONE1_RAW}", "PLACEHOLDER-hero-4", "Premium Kanchipuram silk with zari motifs"),
    ]
    sl = []
    for i, (t, d, c, href, im, alt) in enumerate(slides_data):
        h = f'<h1 class="hero-title">{t}</h1>' if i == 0 else f'<h2 class="hero-title">{t}</h2>'
        icon_c = icon("phone") if href.startswith("tel:") else ""
        sl.append(f'''<div class="hero-slide{" active" if i == 0 else ""}" role="group" aria-roledescription="slide" aria-label="Slide {i+1} of 4">
<div class="hero-bg">{img(im, alt, eager=(i == 0), sizes="100vw") if i == 0 else img(im, alt, sizes="100vw")}</div><div class="hero-pattern"></div>
<div class="container"><div class="hero-content">
<span class="eyebrow">N.B.S. Jari Merchants · Kancheepuram</span>
<div class="hero-sep" aria-hidden="true"><span></span><i></i></div>
{h}<p>{d}</p>
<div class="hero-cta"><a class="btn btn-gold" href="{href}">{icon_c}{c}</a><a class="btn btn-outline-light" href="what-we-buy.html">What We Buy</a></div>
</div></div></div>''')
    # hero imgs: the first is eager; others lazy but visible when active — remove lazy on hero for reliability
    hero = f'''<section class="hero" aria-roledescription="carousel" aria-label="Featured messages">
{"".join(sl)}
<button type="button" class="hero-arrow prev" aria-label="Previous slide">{icon("left")}</button>
<button type="button" class="hero-arrow next" aria-label="Next slide">{icon("right")}</button>
<div class="hero-dots" role="group" aria-label="Choose slide"></div></section>'''

    trust_items = [("scale", "Fair Saree Valuation"), ("gem", "Quality-Based Assessment"),
                   ("star", "Traditional Silk Expertise"), ("heart", "Customer-Focused Service")]
    trust = '<section class="trust" aria-label="Our promise"><div class="container"><div class="trust-grid reveal">' + "".join(
        f'<div class="trust-item"><span class="ico">{icon(i)}</span><h3>{t}</h3></div>' for i, t in trust_items) + "</div></div></section>"

    about = f'''<section class="section"><div class="container split">
<div class="frame reveal-left">{img("PLACEHOLDER-about-1", "Traditional silk saree with gold zari border")}<div class="badge">Old Silk Sarees<br>&amp; Jari Buyers</div></div>
<div class="reveal-right"><span class="eyebrow">About N.B.S. Jari Merchants</span>
<h2>A TRUSTED NAME IN SILK &amp; JARI VALUE</h2><div class="ornament left"><i></i></div>
<p style="margin-top:20px">N.B.S. Jari Merchants is a Kancheepuram business that specialises in purchasing old silk sarees and jari, run by proprietor N.B. Stalin from Gandhi Road.</p>
<p>Kancheepuram is home to a rich silk heritage, and we approach every saree with the respect it deserves. Our focus is simple and honest:</p>
<ul class="check-list">
<li>{icon("check")}<span>Respect for traditional silk and zari</span></li>
<li>{icon("check")}<span>Transparent valuation</span></li>
<li>{icon("check")}<span>Customer satisfaction</span></li>
<li>{icon("check")}<span>Professional business dealings</span></li></ul>
<a class="btn btn-primary" href="about.html" style="margin-top:12px">Know More</a></div></div></section>'''

    buy = f'''<section class="section section-ivory"><div class="container">
{section_head("What We Buy", "Old Silk Sarees &amp; Precious Zari", "From classic Kanchipuram pattu to silver zari — explore everything we purchase.")}
{cat_cards(CATS)}</div></section>'''

    why_items = [("user", "Customer-first approach", "Your needs and questions come first."),
                 ("eye", "Honest evaluation", "Clear, open discussion of your saree."),
                 ("gem", "Quality-focused assessment", "Silk and zari assessed on quality."),
                 ("star", "Traditional silk knowledge", "Rooted in Kancheepuram's silk heritage."),
                 ("chat", "Professional communication", "Polite, prompt and clear."),
                 ("phone", "Convenient enquiries", "Call, WhatsApp or send a form.")]
    why = f'''<section class="section why"><div class="container split reverse">
<div class="frame reveal-right">{img("PLACEHOLDER-about-2", "Antique silk saree with gold zari detail")}</div>
<div class="reveal-left"><span class="eyebrow">Why Choose Us</span><h2>WHY CHOOSE N.B.S. JARI MERCHANTS?</h2><div class="ornament left"><i></i></div>
<ul class="why-list">{"".join(f'<li><span class="ico">{icon(i)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, t, d in why_items)}</ul>
<a class="btn btn-gold" href="contact.html#enquiry" style="margin-top:34px">Enquire Now</a></div></div></section>'''

    gal = f'''<section class="section"><div class="container">
{section_head("Premium Silk Gallery", "A Glimpse of Silk &amp; Zari", "Browse by category and tap any image to view it larger.")}
{gallery_html(GALLERY[:12], gid="home-gal")}
<p style="text-align:center;margin-top:20px"><a class="btn btn-outline" href="gallery.html">View Full Gallery</a></p></div></section>'''

    how = f'''<section class="section section-ivory"><div class="container">
{section_head("How It Works", "Four Simple Steps")}
{steps_html()}</div></section>'''

    faq = f'''<section class="section"><div class="container faq-wrap">
{section_head("FAQ", "Frequently Asked Questions")}
{faq_items(FAQ_CORE)}
<p style="text-align:center;margin-top:24px"><a class="link-arrow" href="faq.html">More Questions {icon("arrow")}</a></p></div></section>'''

    info, form = contact_blocks()
    contact = f'''<section class="section section-ivory" id="contact"><div class="container">
{section_head("Contact", "Visit or Contact Us")}
<div class="contact-grid">{info}{form}</div>{map_box()}</div></section>'''

    body = hero + trust + about + buy + why + gal + how + cta_band() + faq + contact
    page("index.html", "Old Silk Saree Buyers in Kancheepuram",
         "N.B.S. Jari Merchants buys old silk sarees, old pattu sarees, Kanchipuram silk and silver zari in Kancheepuram. Call or WhatsApp to enquire.",
         body, active="index.html", ld=[local_business_ld()], scripts=["carousel.js", "gallery.js", "interactions.js"])

# =============================================================== ABOUT
def about():
    trail = [HOME, ("About Us", "about.html")]
    values = [("heart", "Respect for Tradition", "Every silk saree carries craftsmanship and memories. We treat each one with care."),
              ("eye", "Transparent Valuation", "We explain how we look at your saree and discuss the offer openly."),
              ("user", "Customer Satisfaction", "We aim for every conversation to leave you informed and comfortable."),
              ("shield", "Professional Dealings", "Polite, clear and businesslike communication from first call to final discussion.")]
    body = banner("About N.B.S. Jari Merchants", "Old silk sarees and jari buyers from the heart of Kancheepuram.", trail, 1) + f'''
<section class="section"><div class="container split">
<div class="frame reveal-left">{img("PLACEHOLDER-about-1", "Traditional silk saree with gold zari border")}</div>
<div class="reveal-right"><span class="eyebrow">Our Story</span><h2>A TRUSTED NAME IN SILK &amp; JARI VALUE</h2><div class="ornament left"><i></i></div>
<p style="margin-top:20px">N.B.S. Jari Merchants is a business based on Gandhi Road in Kancheepuram, run by proprietor N.B. Stalin. We specialise in purchasing old silk sarees and jari — the traditional zari that gives silk its glow.</p>
<p>Kancheepuram has long been associated with fine silk sarees, and many families keep treasured sarees for years. When it is time to part with them, we believe they deserve a respectful evaluation and a fair, open conversation about their value.</p>
<p lang="ta" style="color:var(--primary);font-weight:600">{TAMIL_LINE}</p>
<a class="btn btn-primary" href="contact.html">Contact Us</a></div></div></section>
<section class="section section-ivory"><div class="container">{section_head("Our Values", "What Guides Our Business")}
<div class="grid grid-4">{"".join(f'<div class="feature reveal" style="--d:{i*.1}s"><span class="ico">{icon(ic)}</span><h3>{t}</h3><p>{d}</p></div>' for i,(ic,t,d) in enumerate(values))}</div></div></section>
<section class="section"><div class="container split reverse">
<div class="frame reveal-right">{img("PLACEHOLDER-about-2", "Antique silk saree with gold zari detail")}</div>
<div class="reveal-left"><span class="eyebrow">Silk &amp; Zari Focus</span><h2>Traditional Silk and Zari, Properly Valued</h2><div class="ornament left"><i></i></div>
<p style="margin-top:20px">Our work centres on the materials that make traditional sarees special: pure silk bodies, woven borders and pallus, and zari work. We buy a wide range — Kanchipuram pattu, Mysore silk, Banaras silk, antique and wedding sarees, silver zari, silk dhotis and zari blouses.</p>
<ul class="check-list"><li>{icon("check")}<span>Old silk sarees &amp; old pattu sarees</span></li><li>{icon("check")}<span>Kanchipuram, Mysore &amp; Banaras silk</span></li><li>{icon("check")}<span>Silver zari, silk dhotis &amp; zari blouses</span></li></ul>
<a class="link-arrow" href="what-we-buy.html">See everything we buy {icon("arrow")}</a></div></div></section>
{cta_band()}'''
    page("about.html", "About Us — Old Silk Saree & Jari Buyers in Kancheepuram",
         "Learn about N.B.S. Jari Merchants, a Kancheepuram business buying old silk sarees and jari with respect for tradition and transparent valuation.",
         body, trail=trail, scripts=["interactions.js"])

# =============================================================== WHAT WE BUY
def what_we_buy():
    trail = [HOME, ("What We Buy", "what-we-buy.html")]
    body = banner("What We Buy", "Old silk sarees, traditional pattu, precious zari and more.", trail, 2) + f'''
<section class="section"><div class="container">
{section_head("Our Categories", "Everything We Purchase", "N.B.S. Jari Merchants buys a wide range of traditional silk and zari. Choose a category to learn more, or contact us if you are unsure where your saree fits.")}
{cat_cards(CATS)}
<div class="note reveal" style="max-width:820px;margin:48px auto 0">Not sure whether we buy your saree? Call <a href="tel:{PHONE1_RAW}">{PHONE1}</a> or <a href="{WA_URL}" target="_blank" rel="noopener">message us on WhatsApp</a> with a few details.</div>
</div></section>
<section class="section section-ivory"><div class="container">{section_head("How It Works", "Four Simple Steps")}{steps_html()}</div></section>
{cta_band()}'''
    page("what-we-buy.html", "What We Buy — Silk Sarees, Pattu & Silver Zari Buyers",
         "See what N.B.S. Jari Merchants buys in Kancheepuram: old silk sarees, Kanchipuram, Mysore and Banaras silk, old pattu sarees, silver zari, silk dhotis and zari blouses.",
         body, trail=trail, scripts=["interactions.js"])

# ------------------------------------------------------ category page maker
def category_page(fname, title, h1, sub, intro_title, intro_paras, details, imgs, banner_n, desc, faqs, keyword_note, active_img_alt):
    trail = [HOME, ("What We Buy", "what-we-buy.html"), (title, fname)]
    other = [c for c in CATS if c[4] != fname][:3]
    gal_items = [(im, "Gallery", alt) for im, alt in imgs]
    body = banner(h1, sub, trail, banner_n) + f'''
<section class="section"><div class="container split">
<div class="frame reveal-left">{img(imgs[0][0], imgs[0][1])}</div>
<div class="reveal-right"><span class="eyebrow">{title}</span><h2>{intro_title}</h2><div class="ornament left"><i></i></div>
<div style="margin-top:20px">{"".join(f"<p>{p}</p>" for p in intro_paras)}</div>
<div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn-primary" href="contact.html#enquiry">Enquire Now</a><a class="btn btn-outline" href="tel:{PHONE1_RAW}">{icon("phone")} Call {PHONE1}</a></div></div></div></section>
<section class="section section-ivory"><div class="container">{section_head("Service Details", "What We Look At")}
<div class="grid grid-3">{"".join(f'<div class="feature reveal" style="--d:{i*.1}s"><span class="num">0{i+1}</span><span class="ico">{icon(ic)}</span><h3>{t}</h3><p>{d}</p></div>' for i,(ic,t,d) in enumerate(details))}</div>
<p class="lead" style="text-align:center;max-width:760px;margin:36px auto 0">{keyword_note}</p></div></section>
<section class="section"><div class="container">{section_head("Gallery", "Silk &amp; Zari Details")}
<div class="masonry" data-gallery style="columns:3 240px">{"".join(f'<button type="button" class="g-item" data-caption="{html.escape(a)}" aria-label="View larger: {html.escape(a)}">{img(im, a, sizes="(max-width:768px) 50vw, 33vw")}<span class="cap">{title}</span></button>' for im,a in imgs[1:])}</div></div></section>
<section class="section section-ivory"><div class="container">{section_head("Process", "How to Sell")}{steps_html()}</div></section>
{cta_band()}
<section class="section"><div class="container faq-wrap">{section_head("FAQ", "Common Questions")}{faq_items(faqs)}
<p style="text-align:center;margin-top:24px"><a class="link-arrow" href="faq.html">View all FAQs {icon("arrow")}</a></p></div></section>
<section class="section section-ivory"><div class="container">{section_head("Also Explore", "Other Categories We Buy")}{cat_cards(other)}</div></section>'''
    page(fname, title, desc, body, trail=trail, scripts=["gallery.js", "interactions.js"])

STD_DETAILS = [("gem", "Quality of Silk", "The body, border and pallu are looked at carefully for overall quality."),
               ("star", "Zari Work", "Zari borders, motifs and pallus are an important part of the evaluation."),
               ("eye", "Condition &amp; Design", "Condition and the design of the saree are discussed openly with you.")]

def category_pages():
    category_page("old-silk-sarees.html", "Old Silk Sarees", "Old Silk Saree Buyers in Kancheepuram",
        "Your treasured old silk sarees deserve the right value.", "WE BUY OLD SILK SAREES",
        ["Do you have old silk sarees stored away? N.B.S. Jari Merchants buys old silk sarees of many kinds — pattu, antique, wedding and occasion sarees — and values them with respect for their silk and zari.",
         "Contact us with a few details and we will explain how the evaluation works. There is no pressure — an enquiry is simply a conversation."],
        STD_DETAILS,
        [("PLACEHOLDER-pattu-01", "Old silk saree with gold zari border"), ("PLACEHOLDER-antique-1", "Antique silk saree"),
         ("PLACEHOLDER-wedding-1", "Traditional wedding silk saree"), ("PLACEHOLDER-pattu-03", "Old pattu saree pallu")], 3,
        "Sell old silk sarees in Kancheepuram. N.B.S. Jari Merchants buys old silk, antique, wedding and pattu sarees with transparent valuation.",
        FAQ_CORE[:3] + FAQ_CORE[5:6],
        "Looking for old silk saree buyers in Kancheepuram? Reach N.B.S. Jari Merchants by call or WhatsApp.", "")
    category_page("kanchipuram-silk.html", "Kanchipuram Silk Sarees", "Kanchipuram Silk Saree Buyers",
        "Traditional Kanchipuram pattu and its rich zari details.", "OLD KANCHIPURAM PATTU SAREES",
        ["Kanchipuram silk sarees are admired for their rich silk and traditional zari borders and pallus. If you have an old Kanchipuram pattu saree, N.B.S. Jari Merchants would be glad to discuss it with you.",
         "Being based in Kancheepuram itself, we deal with Kanchipuram silk and zari every day."],
        [("star", "Traditional Zari Details", "Zari borders, motifs and pallus are reviewed as part of the evaluation."),
         ("gem", "Silk Quality", "The silk body and its overall condition are assessed with care."),
         ("heart", "Wedding &amp; Heirloom Sarees", "Sarees kept for weddings and special occasions are welcome too.")],
        [("PLACEHOLDER-kanchipuram-01", "Kanchipuram silk saree with gold zari border"), ("PLACEHOLDER-kanchipuram-02", "Kanchipuram pattu pallu"),
         ("PLACEHOLDER-kanchipuram-03", "Kanchipuram silk saree body"), ("PLACEHOLDER-kanchipuram-04", "Kanchipuram silk detail")], 4,
        "Old Kanchipuram silk saree buyers in Kancheepuram. N.B.S. Jari Merchants buys old Kanchipuram pattu sarees with zari borders.",
        [FAQ_CORE[1], FAQ_CORE[0], FAQ_CORE[5], FAQ_CORE[6]],
        "Searching for Kanchipuram silk saree buyers? Call or WhatsApp N.B.S. Jari Merchants to discuss your saree.", "")
    category_page("mysore-silk.html", "Mysore Silk Sarees", "Mysore Silk Saree Buyers",
        "Soft, elegant Mysore silk sarees valued with care.", "WE BUY MYSORE SILK SAREES",
        ["Mysore silk sarees are known for their soft feel and understated elegance. If you have an old Mysore silk saree, with or without a zari border, N.B.S. Jari Merchants can evaluate it for you.",
         "Share a few details by call or WhatsApp and we will guide you on the next step."],
        STD_DETAILS,
        [("PLACEHOLDER-mysore-01", "Mysore silk saree"), ("PLACEHOLDER-mysore-02", "Mysore silk saree border"), ("PLACEHOLDER-mysore-03", "Mysore silk saree pallu")], 1,
        "Sell old Mysore silk sarees in Kancheepuram. N.B.S. Jari Merchants evaluates and buys Mysore silk with zari borders.",
        [FAQ_CORE[3], FAQ_CORE[0], FAQ_CORE[5]],
        "Want to sell an old Mysore silk saree? N.B.S. Jari Merchants is happy to discuss it.", "")
    category_page("banaras-silk.html", "Banaras Silk Sarees", "Banaras Silk Saree Buyers",
        "Classic Banaras brocade and zari, valued with respect.", "WE BUY BANARAS SILK SAREES",
        ["Banaras silk sarees are recognised by their brocade patterns and zari work. N.B.S. Jari Merchants buys old Banaras silk sarees and discusses their value openly with you.",
         "Contact us with your saree's details to begin."],
        [("star", "Brocade &amp; Zari Patterns", "Woven patterns and zari are looked at closely."),
         ("gem", "Silk Quality", "Overall silk quality and finish are assessed."),
         ("eye", "Condition", "Wear, storage and condition are discussed honestly.")],
        [("PLACEHOLDER-banaras-01", "Banaras silk saree with zari work"), ("PLACEHOLDER-banaras-02", "Banaras brocade pattern"), ("PLACEHOLDER-banaras-03", "Banaras silk saree border")], 2,
        "Old Banaras silk saree buyers in Kancheepuram. N.B.S. Jari Merchants buys Banaras silk sarees with brocade and zari work.",
        [FAQ_CORE[3], FAQ_CORE[0], FAQ_CORE[5]],
        "Have an old Banaras silk saree? Call or message N.B.S. Jari Merchants to discuss it.", "")
    category_page("old-pattu-sarees.html", "Old Pattu Sarees", "Old Pattu Saree Buyers in Kancheepuram",
        "Old pattu sarees of every colour and design are welcome.", "WE BUY OLD PATTU SAREES",
        ["Pattu sarees are cherished for years, and the day often comes to pass them on. N.B.S. Jari Merchants buys old pattu sarees and discusses their value after looking at the details.",
         "Whether it is a plain pattu or one with heavy zari, contact us and we will tell you what to do next."],
        STD_DETAILS,
        [("PLACEHOLDER-pattu-02", "Old pattu saree border"), ("PLACEHOLDER-pattu-01", "Old pattu saree"),
         ("PLACEHOLDER-pattu-03", "Old pattu saree pallu"), ("PLACEHOLDER-pattu-04", "Old pattu saree design")], 3,
        "Old pattu saree buyers in Kancheepuram. Sell your old pattu sarees to N.B.S. Jari Merchants with a clear, transparent evaluation.",
        [FAQ_CORE[2], FAQ_CORE[1], FAQ_CORE[5]],
        "Looking for old pattu saree buyers in Kancheepuram? We would be glad to help.", "")

# =============================================================== ZARI PRODUCTS
def zari_products():
    trail = [HOME, ("What We Buy", "what-we-buy.html"), ("Silver Zari & Traditional Products", "zari-products.html")]
    def block(anchor, tag, title, text, im, alt, rev):
        return f'''<section class="section{"" if not rev else " section-ivory"}" id="{anchor}"><div class="container split{" reverse" if rev else ""}">
<div class="frame {"reveal-right" if rev else "reveal-left"}">{img(im, alt)}</div>
<div class="{"reveal-left" if rev else "reveal-right"}"><span class="eyebrow">{tag}</span><h2>{title}</h2><div class="ornament left"><i></i></div>
<div style="margin-top:20px">{text}</div><a class="btn btn-primary" href="contact.html#enquiry">Enquire About {tag}</a></div></div></section>'''
    body = banner("Silver Zari & Traditional Products", "Silver zari, silk dhotis, zari blouses and traditional textiles.", trail, 4) + \
        block("silver-zari", "Silver Zari", "SILVER ZARI BUYERS",
              "<p>N.B.S. Jari Merchants purchases silver zari. Its value is discussed after the zari has been evaluated, so please contact us with details of what you have.</p><p>Silver zari buyers in Kancheepuram who respect the material — that is our focus.</p>",
              "PLACEHOLDER-zari-01", "Silver and gold zari border detail", False) + \
        block("silk-dhoti", "Silk Dhotis", "TRADITIONAL SILK DHOTIS",
              "<p>Silk dhotis, including those with zari borders, are part of the traditional textiles we buy. Share a few details about your dhoti and we will guide you.</p>",
              "PLACEHOLDER-dhoti-1", "Traditional silk dhoti with zari border", True) + \
        block("zari-blouses", "Zari Blouses", "ZARI BLOUSES",
              "<p>Zari and brocade blouse pieces from traditional sarees are also of interest to us. Contact us with the details and photographs if you can.</p>",
              "PLACEHOLDER-blouse-1", "Zari brocade blouse piece", False) + f'''
<section class="section section-ivory" id="traditional"><div class="container">{section_head("Traditional Textile Products", "Other Traditional Textiles", "If you have other traditional silk or zari textiles, ask us — we are happy to tell you whether we can help.")}
<div class="grid grid-3">{"".join(f'<div class="feature reveal" style="--d:{i*.1}s"><span class="ico">{icon(ic)}</span><h3>{t}</h3><p>{d}</p></div>' for i,(ic,t,d) in enumerate([("gem","Zari Borders","Zari borders and pieces from old sarees."),("star","Antique Silk","Antique and heirloom silk textiles."),("heart","Wedding Textiles","Traditional wedding silks kept for years.")]))}</div></div></section>
{cta_band()}'''
    page("zari-products.html", "Silver Zari Buyers, Silk Dhoti & Zari Blouse Buyers",
         "Silver zari buyers in Kancheepuram. N.B.S. Jari Merchants also buys silk dhotis, zari blouses and traditional textile products.",
         body, trail=trail, scripts=["interactions.js"])

# =============================================================== GALLERY
def gallery():
    trail = [HOME, ("Gallery", "gallery.html")]
    body = banner("Silk Gallery", "A look at the silk and zari we love.", trail, 2) + f'''
<section class="section"><div class="container">
{section_head("Premium Silk Gallery", "Browse by Category", "Tap any image to view it larger. Use the arrow keys to move between images.")}
{gallery_html(GALLERY, gid="full-gal")}</div></section>{cta_band()}'''
    page("gallery.html", "Gallery — Silk Sarees & Zari", "Browse the N.B.S. Jari Merchants gallery of Kanchipuram, Mysore, Banaras and old pattu sarees and zari details.",
         body, trail=trail, scripts=["gallery.js", "interactions.js"])

# =============================================================== FAQ
def faq():
    trail = [HOME, ("FAQ", "faq.html")]
    groups = {"About Our Buying": FAQ_CORE, **FAQ_EXTRA}
    g_html = "".join(f'<div class="faq-group"><h2>{g}</h2>{faq_items(items)}</div>' for g, items in groups.items())
    ld = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for items in groups.values() for q, a in items]}]
    body = banner("Frequently Asked Questions", "Answers about selling old silk sarees and zari.", trail, 3) + f'''
<section class="section"><div class="container faq-wrap">
<label class="sr-only" for="faq-search">Search questions</label>
<input id="faq-search" class="faq-search" type="search" placeholder="Search questions, e.g. “Kanchipuram” or “zari”…" autocomplete="off">
{g_html}<p class="faq-empty">No matching question found. Please <a href="contact.html">contact us</a> and we will be glad to help.</p></div></section>{cta_band("STILL HAVE A QUESTION?", "Call or message N.B.S. Jari Merchants and we will be happy to help.")}'''
    page("faq.html", "FAQ — Selling Old Silk Sarees & Zari", "Answers to common questions about selling old silk sarees, Kanchipuram pattu and silver zari to N.B.S. Jari Merchants in Kancheepuram.",
         body, trail=trail, ld=ld, scripts=["interactions.js"])

# =============================================================== CONTACT
def contact():
    trail = [HOME, ("Contact Us", "contact.html")]
    info, form = contact_blocks()
    body = banner("Contact Us", "Call, WhatsApp or visit us in Kancheepuram.", trail, 4) + f'''
<section class="section"><div class="container"><div class="contact-grid">{info}{form}</div>{map_box()}</div></section>'''
    page("contact.html", "Contact Us — Old Silk Saree Buyers, Kancheepuram",
         "Contact N.B.S. Jari Merchants, Gandhi Road, Kancheepuram 631501. Call +91 93454 49445 or +91 90031 96337, or WhatsApp to enquire.",
         body, trail=trail, ld=[local_business_ld()], scripts=["interactions.js"])

# =============================================================== BLOG
POSTS = [
    ("how-to-prepare-old-silk-sarees", "How to Prepare Your Old Silk Sarees Before Making an Enquiry", "Saree Valuation",
     "A short checklist of details that make an enquiry about old silk sarees quicker and clearer.", "PLACEHOLDER-pattu-01",
     [("Why preparation helps", ["When you enquire about selling an old silk saree, a few clear details make the conversation easier for everyone. You do not need anything formal — just a little information."]),
      ("Details worth noting", ["The type of saree — for example Kanchipuram pattu, Mysore silk or Banaras silk.", "Whether it has a zari border, pallu or motifs.", "Its general condition and how it has been stored.", "A few clear photographs in daylight: the full saree, the border and the pallu."]),
      ("Then get in touch", ["Call or WhatsApp N.B.S. Jari Merchants with these details. We will tell you how the evaluation works and what to do next."])]),
    ("kanchipuram-silk-sarees-and-zari-borders", "Understanding Kanchipuram Silk Sarees and Their Zari Borders", "Kanchipuram Silk",
     "A simple introduction to Kanchipuram silk and why its zari borders matter.", "PLACEHOLDER-kanchipuram-01",
     [("A tradition from Kancheepuram", ["Kanchipuram silk sarees are among the best-known silk sarees of South India and are closely linked with the town of Kancheepuram, where our business is based."]),
      ("The role of the border", ["Borders and pallus are often where the zari work is most visible. They are an important part of how a Kanchipuram saree looks and feels."]),
      ("Why it matters when selling", ["Because zari is a significant part of a traditional saree, it is looked at carefully during evaluation, along with the silk and the saree's condition."])]),
    ("what-is-jari-zari", "What Is Jari (Zari)? A Simple Guide", "Traditional Zari",
     "Jari or zari is the shimmering metallic thread seen in traditional Indian silk. Here is a plain-language overview.", "PLACEHOLDER-zari-01",
     [("The basics", ["Jari, also written zari, is a metallic-looking thread woven into fabric to create borders, motifs and patterns. It is a signature feature of traditional silk sarees."]),
      ("Where you see it", ["Zari commonly appears on borders, pallus and decorative motifs of Kanchipuram, Banaras and other silk sarees."]),
      ("Why it comes up when selling", ["Because zari is such a visible part of a traditional saree, buyers pay attention to it. If you are unsure about the zari on your saree, simply ask us when you enquire."])]),
    ("factors-in-old-silk-saree-value", "Factors That Can Influence the Value of an Old Silk Saree", "Saree Valuation",
     "Value depends on the saree itself. Here are the kinds of things that are commonly discussed during an evaluation.", "PLACEHOLDER-antique-1",
     [("Every saree is different", ["There is no single answer to what an old silk saree is worth — it depends on the saree. That is why we do not quote prices without seeing the details."]),
      ("Things commonly discussed", ["The type of saree and its silk quality.", "The zari work on the border, pallu and body.", "The overall condition and how it has been kept.", "The design and style of the saree."]),
      ("Speak to us", ["If you would like to know how this applies to your saree, call or WhatsApp N.B.S. Jari Merchants and we will gladly explain."])]),
    ("silk-saree-care-tips", "Simple Tips to Care for Silk Sarees", "Silk Saree Care",
     "Everyday habits that help silk sarees stay in good condition for years.", "PLACEHOLDER-banaras-01",
     [("Store them gently", ["Keep silk sarees wrapped in soft cotton or muslin cloth rather than plastic, in a cool, dry place."]),
      ("Avoid direct contact", ["Avoid spraying perfume directly on silk and keep sarees away from damp and strong sunlight."]),
      ("Refold from time to time", ["Refolding along different lines every few months helps prevent creases from setting into the same place."]),
      ("When in doubt", ["For cleaning, a trusted dry cleaner who is used to silk sarees is usually the safer choice."])]),
]

def blog():
    trail = [HOME, ("Blog", "blog.html")]
    cards = "".join(f'''<article class="card reveal" style="--d:{(i%3)*.1}s"><a class="card-img" href="blog-{s}.html" tabindex="-1" aria-hidden="true">{img(im, t, sizes="(max-width:768px) 100vw, 33vw")}</a>
<div class="card-body"><span class="tag" style="align-self:flex-start">{tag}</span><h2 style="font-size:1.5rem;margin:.4em 0 .2em"><a href="blog-{s}.html">{t}</a></h2><p>{ex}</p>
<a class="link-arrow" href="blog-{s}.html">Read Article {icon("arrow")}</a></div></article>''' for i, (s, t, tag, ex, im, _) in enumerate(POSTS))
    body = banner("Blog", "Guides on old silk sarees, Kanchipuram silk, zari and saree care.", trail, 1) + f'''
<section class="section"><div class="container">{section_head("Journal", "Silk &amp; Zari Guides")}<div class="grid grid-3">{cards}</div></div></section>{cta_band()}'''
    page("blog.html", "Blog — Old Silk Saree, Kanchipuram Silk & Zari Guides", "Read simple guides on old silk sarees, Kanchipuram silk, traditional zari, saree valuation and silk saree care from N.B.S. Jari Merchants.",
         body, trail=trail, scripts=["interactions.js"])

def post_page(fname, title, tag, desc, im, sections, noindex=False, template=False):
    trail = [HOME, ("Blog", "blog.html"), (title if not template else "Article Title", fname)]
    secs = "".join(f"<h2>{h}</h2>" + ("<ul>" + "".join(f"<li>{x}</li>" for x in ps) + "</ul>" if len(ps) > 1 and h in ("Details worth noting", "Things commonly discussed") else "".join(f"<p>{x}</p>" for x in ps)) for h, ps in sections)
    others = [p for p in POSTS if f"blog-{p[0]}.html" != fname][:3]
    more = "".join(f'<li><a href="blog-{s}.html">{t}</a></li>' for s, t, *_ in others)
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
           "author": {"@type": "Organization", "name": SITE}, "publisher": {"@type": "Organization", "name": SITE},
           "image": f"{DOMAIN}/assets/images/{im}.jpg", "mainEntityOfPage": f"{DOMAIN}/{fname}"}]
    body = banner(title, desc, trail, 2) + f'''
<article class="section"><div class="container"><div class="prose">
<p class="post-meta"><span class="tag">{tag}</span></p>
<div class="frame" style="margin:10px 0 50px;max-width:100%"><div style="position:relative;z-index:1">{img(im, title, eager=False, sizes="(max-width:900px) 100vw, 820px")}</div></div>
{secs}
<div class="note">This article is general information from N.B.S. Jari Merchants. Every saree is different — please contact us for guidance on your own saree.</div>
<p><a class="btn btn-primary" href="contact.html#enquiry">Enquire Now</a></p>
<h3>More guides</h3><ul>{more}</ul></div></div></article>{cta_band()}'''
    page(fname, title, desc, body, active="blog.html", trail=trail, ld=ld, scripts=["interactions.js"], noindex=noindex)

def posts():
    for s, t, tag, ex, im, secs in POSTS:
        post_page(f"blog-{s}.html", t, tag, ex, im, secs)
    # Reusable template (not indexed, not linked from the site)
    post_page("blog-post.html", "Article Title Goes Here", "Category",
              "A one-sentence summary of the article for search engines and the banner.", "PLACEHOLDER-pattu-01",
              [("First heading", ["Replace this paragraph with your article text. Keep it factual and avoid unverified claims."]),
               ("Second heading", ["Add as many headings and paragraphs as needed. Duplicate this file as blog-your-topic.html and add it to the POSTS list in tools/build.py."])],
              noindex=True, template=True)

# =============================================================== LEGAL
def legal():
    for fname, title, paras in [
        ("privacy-policy.html", "Privacy Policy", [
            ("Overview", "This website is a static information site for N.B.S. Jari Merchants. It does not run user accounts and does not store enquiry details on a server."),
            ("Enquiry form", "When you use the enquiry form, your message is prepared for WhatsApp on your own device. It is only sent to us when you press Send in WhatsApp. Calls and WhatsApp messages are handled by those services under their own policies."),
            ("Third-party services", "Pages load fonts from Google Fonts, which may receive your IP address when loading. Links to WhatsApp and Google Maps open those external services."),
            ("Contact", f"Questions about this policy? Call {PHONE1} or {PHONE2}.")]),
        ("terms-and-conditions.html", "Terms & Conditions", [
            ("Information only", "The content of this website is general information about the business of N.B.S. Jari Merchants. It is not an offer or a guarantee of any price or service."),
            ("Valuation", "Any valuation or offer is discussed directly with the business after a saree or zari has been evaluated. Nothing on this website promises a specific price or payment time."),
            ("Images", "Images on this website are for illustration. Actual sarees and zari may differ."),
            ("Contact", f"For any question, call {PHONE1} or {PHONE2}.")])]:
        trail = [HOME, (title, fname)]
        body = banner(title, "N.B.S. Jari Merchants", trail, 1) + '<section class="section"><div class="container"><div class="prose">' + "".join(f"<h2>{h}</h2><p>{p}</p>" for h, p in paras) + "</div></div></section>"
        page(fname, title, f"{title} for the N.B.S. Jari Merchants website.", body, trail=trail, scripts=[])

# =============================================================== SEO FILES
def seo_files():
    urls = ["index.html", "about.html", "what-we-buy.html", "old-silk-sarees.html", "kanchipuram-silk.html", "mysore-silk.html",
            "banaras-silk.html", "old-pattu-sarees.html", "zari-products.html", "gallery.html", "faq.html", "contact.html", "blog.html",
            *[f"blog-{p[0]}.html" for p in POSTS], "privacy-policy.html", "terms-and-conditions.html"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{DOMAIN}/{u if u != 'index.html' else ''}</loc></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")

if __name__ == "__main__":
    for fn in (home, about, what_we_buy, category_pages, zari_products, gallery, faq, contact, blog, posts, legal, seo_files):
        fn()
    print("Built OK")
