#!/usr/bin/env python3
"""Builds the Millennium Chambers static site into docs/ for GitHub Pages.

Content lives in content/<slug>.md (first line '# Title'); page metadata in pages.json.
Run: python3 build.py
"""
import json, os, re, html, datetime, shutil
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")
DOMAIN = "https://www.millenniumchambers.in"
TODAY = datetime.date.today().isoformat()
# BASE is "" on the live domain; set BASE=/millenniumchambers to preview at <user>.github.io/millenniumchambers/
BASE = os.environ.get("BASE", "").rstrip("/")
# IndexNow key (public by design): served at /<key>.txt so Bing, Yandex and others accept URL pings.
INDEXNOW_KEY = "7c3f9a1e5b2d4086a9e1c4b7d2f05e38"
LASTMOD_FILE = os.path.join(OUT, "lastmod.json")
try:
    LASTMOD = json.load(open(LASTMOD_FILE))
except Exception:
    LASTMOD = {}
LASTMOD_NEW = {}
PAGES = {}


def page_date(slug, meta=None, src=""):
    """Real last-modified date of a page: changes only when its content or metadata changes."""
    import hashlib
    p = os.path.join(ROOT, "content", (slug or "index") + ".md")
    if os.path.exists(p):
        src = open(p).read()
    h = hashlib.sha1(src.encode()).hexdigest()[:12]
    old = LASTMOD.get(slug or "/")
    date = old["date"] if old and old.get("hash") == h else TODAY
    if slug.startswith("law-in-the-news/") and meta and meta.get("date"):
        date = meta.get("updated") or meta["date"]  # a news page is dated by its own day, also after it moves to the archive
    LASTMOD_NEW[slug or "/"] = {"hash": h, "date": date}
    return date

def news_archive():
    """Slugs listed under "### Earlier topics" on the Law in the News hub."""
    p = os.path.join(ROOT, "content", "law-in-the-news.md")
    if not os.path.exists(p):
        return set()
    return set(re.findall(r"\]\(/(law-in-the-news/[a-z0-9-]+)\)", open(p).read().partition("### Earlier topics")[2]))

def img_size(src):
    """(width, height) of an image under docs/, read from the JPEG or WebP header; None if unknown."""
    try:
        d = open(os.path.join(OUT, src.lstrip("/")), "rb").read()
    except OSError:
        return None
    if d[:4] == b"RIFF" and d[12:16] == b"VP8 ":
        return int.from_bytes(d[26:28], "little") & 0x3FFF, int.from_bytes(d[28:30], "little") & 0x3FFF
    if d[:4] == b"RIFF" and d[12:16] == b"VP8X":
        return int.from_bytes(d[24:27], "little") + 1, int.from_bytes(d[27:30], "little") + 1
    if d[:4] == b"RIFF" and d[12:16] == b"VP8L":
        n = int.from_bytes(d[21:25], "little")
        return (n & 0x3FFF) + 1, (n >> 14 & 0x3FFF) + 1
    i = 2
    while d[:2] == b"\xff\xd8" and i + 9 < len(d):
        if d[i + 1] in (0xC0, 0xC1, 0xC2):
            return int.from_bytes(d[i + 7:i + 9], "big"), int.from_bytes(d[i + 5:i + 7], "big")
        i += 2 + int.from_bytes(d[i + 2:i + 4], "big")
    return None

def rebase(h):
    if not BASE:
        return h
    return re.sub(r'(href|src|content)="/(?!/)', lambda m: f'{m.group(1)}="{BASE}/', h).replace("url(/assets", f"url({BASE}/assets")

FIRM = {
    "name": "Millennium Chambers",
    "street": "325H, Sector 38, Cabin Number 4",
    "city": "Gurugram",
    "region": "Haryana",
    "pin": "122001",
    "email": "info@millenniumchambers.in",
    "partner": "partner@millenniumchambers.in",
    "internships": "internships@millenniumchambers.in",
    "invoice": "invoice@millenniumchambers.in",
    "phone": "+91 9217648824",
    "wa": "https://wa.me/919217648824",
    "linkedin_firm": "https://www.linkedin.com/company/millennium-chambers-gurugram",
    "linkedin_varun": "https://www.linkedin.com/in/varun-bhutani-2862b3158",
    "youtube": "https://www.youtube.com/@VarunBhutaniLaw",
    "superlawyer": "https://superlawyer.in/when-courtroom-strategy-meets-startup-innovation-the-journey-of-a-legal-leader-varun-bhutani",
}

NAV = [
    ("/", "Home"),
    ("/startup-msme-help-desk", "Help Desk"),
    ("/varun-bhutani-advocate-gurugram", "Advocate Varun Bhutani"),
    ("/startup-corporate-law-practice-areas-gurugram", "Practice Areas"),
    ("/india-legal-counsel-foreign-companies", "Foreign Clients"),
    ("/labour-codes-startups-india-guide", "Labour Codes"),
    ("/startup-insights", "Insights"),
    ("/varun-bhutani-articles-media", "Articles"),
    ("/startup-legal-guides-india", "Guides"),
]
# "Law in the News" joins the menu only once its hub page is listed in pages.json.
try:
    if "law-in-the-news" in json.load(open(os.path.join(ROOT, "pages.json"))):
        NAV.insert(7, ("/law-in-the-news", "Law in the News"))
except Exception:
    pass
# "Law by Industry" joins the menu only once its hub page is listed in pages.json.
try:
    if "law-by-industry" in json.load(open(os.path.join(ROOT, "pages.json"))):
        NAV.insert(7, ("/law-by-industry", "Law by Industry"))
except Exception:
    pass

REVIEWS_URL = "https://g.page/r/CW2Gd4iYXakHEBM"
# Reviews posted publicly on the firm's Google Business Profile, reproduced as written.
REVIEWS = [
    ("Shashank Pandey", "Varun has been extremely supportive and approachable throughout our association. He goes beyond the agreed scope of work, offering valuable advice and guidance wherever needed. It has been a pleasure working with him, and we look forward to continuing our association."),
    ("Sakshi Tibrewal", "Mr. Varun Bhutani is a dedicated legal professional with a sharp legal acumen and a pragmatic approach. His commitment to integrity, professionalism and excellence is truly commendable. Wishing Millenium Chambers continued success and growth. Highly recommended for anyone seeking sound legal guidance."),
    ("Amit Sharma", "Excellent Experience! Varun Ji is very professional, knowledgeable, polite, and supportive. He listens carefully, understands the concerns, and provides clear and helpful guidance. His new chamber is very well set up. Wishing him great success and all the best for this new beginning. Highly recommended!"),
    ("Divya Pandey", "Had a great experience with this law chamber. The team is highly professional, knowledgeable, and approachable. They provide clear legal guidance and handle matters with utmost dedication and sincerity. Highly recommended for anyone seeking reliable and trustworthy legal assistance!"),
    ("Shivam Rajput", "Has a great experience working with Mr. Bhutani sir. Much recommended lawyer for commercial disputes."),
    ("Priya Sharma", "Excellent service! Very professional, knowledgeable and supportive team. Highly recommended for reliable and trustworthy legal services."),
]

GUIDES = [
    ("dark-pattern-self-audit-certificate-rule-4-15", "Dark pattern self-audit", "13 checks, certificate wording and a Word template for online sellers."),
    ("textile-law-changes-2026-tsrs-returns", "Textile law changes 2026", "New returns for textile makers, discount rules, labels and designs."),
    ("credit-guarantee-scheme-startups-cgss-2026", "Startup loan guarantee scheme", "The December 2026 revision: cover up to Rs 20 crore, fees from 0.37% and who qualifies."),
    ("dpdp-act-compliance-startups-india", "DPDP Act compliance for startups", "Phased deadlines to May 2027, consent, user rights and penalties."),
    ("dpdp-website-checklist-founders", "DPDP website checklist", "Twelve checks on your own privacy policy, forms and consent boxes."),
    ("does-dpdp-act-apply-small-business-d2c", "Does the DPDP Act apply to a small business?", "No turnover or headcount limit. What a small brand must and need not do."),
    ("whatsapp-marketing-consent-dpdp-act", "WhatsApp marketing consent", "What the consent must say, sample wording and what to do with old lists."),
    ("dpdp-vendor-contract-data-processor-agreement", "DPDP vendor contracts", "Ten clauses for the vendors that handle your customers' data."),
    ("dpdp-act-employee-data-hr", "DPDP Act and employee data", "When HR needs consent, what to delete and who answers for payroll vendors."),
    ("data-breach-72-hours-dpdp-act", "Data breach: the first 72 hours", "Who to tell, what the report contains and a plan for a small team."),
    ("founders-agreement-startups-india", "Founders' agreements", "Equity, vesting, IP, exits and disputes between co-founders."),
    ("term-sheet-startups-india", "Term sheets", "Valuation, liquidation preference, anti-dilution and control rights."),
    ("esop-startups-india-legal-guide", "ESOPs for startups", "Rule 12, vesting, DPIIT relaxations and tax at a glance."),
    ("labour-codes-startups-india-guide", "The Labour Codes", "What changed on 21 November 2025 and what startups must do."),
    ("trademark-registration-startups-india", "Trademark registration", "Search, class, TM-A filing, examination, opposition and renewal."),
    ("msme-delayed-payment-recovery-msmed-act", "MSME payment recovery", "The 45-day rule, interest and the MSE Facilitation Council."),
    ("non-compete-clause-india-section-27-startups", "Non-compete clauses", "Section 27: what startups can enforce during and after employment."),
    ("reply-to-legal-notice-gurugram", "Replying to a legal notice", "Timelines, what a reply contains and the admission risk."),
    ("licences-gurugram-startup-first-90-days", "Licences in the first 90 days", "The order of registrations for a new Gurugram startup."),
    ("mca-filings-after-company-incorporation-india", "MCA filings after incorporation", "INC-20A, AOC-4, MGT-7A and what a small company can file itself."),
    ("fssai-registration-licence-2026-turnover-limits", "FSSAI: the 2026 limits", "Registration up to Rs 1.5 crore turnover from 1 April 2026."),
    ("send-legal-notice-recovery-of-money-india", "Sending a legal notice for money", "When a notice is compulsory, what it contains and how to send it."),
    ("salary-not-paid-full-and-final-settlement-india", "Unpaid salary and full and final", "The two-working-day rule and how to claim unpaid wages."),
    ("consumer-complaint-ecommerce-insurance-company", "Complaints against online sellers and insurers", "Grievance officer, helpline, ombudsman and consumer commission."),
    ("cyber-fraud-complaint-1930-bank-refund", "Cyber fraud and bank refunds", "The 1930 helpline and the RBI rules that apply from 1 January 2027."),
]

# Guides grouped by topic, so no page has to print all of them in one long list.
GUIDE_CATS = [
    ("Funding and founders", ["credit-guarantee-scheme-startups-cgss-2026", "founders-agreement-startups-india",
                              "term-sheet-startups-india", "esop-startups-india-legal-guide"]),
    ("Data protection (DPDP Act)", ["dpdp-act-compliance-startups-india", "dpdp-website-checklist-founders",
                                    "does-dpdp-act-apply-small-business-d2c", "whatsapp-marketing-consent-dpdp-act",
                                    "dpdp-vendor-contract-data-processor-agreement", "dpdp-act-employee-data-hr",
                                    "data-breach-72-hours-dpdp-act"]),
    ("Selling online", ["dark-pattern-self-audit-certificate-rule-4-15"]),
    ("Registrations and licences", ["licences-gurugram-startup-first-90-days", "mca-filings-after-company-incorporation-india",
                                    "trademark-registration-startups-india", "fssai-registration-licence-2026-turnover-limits",
                                    "textile-law-changes-2026-tsrs-returns"]),
    ("Employment", ["labour-codes-startups-india-guide", "non-compete-clause-india-section-27-startups",
                    "salary-not-paid-full-and-final-settlement-india"]),
    ("Recovery and legal notices", ["msme-delayed-payment-recovery-msmed-act", "send-legal-notice-recovery-of-money-india",
                                    "reply-to-legal-notice-gurugram"]),
    ("Consumer and cyber complaints", ["consumer-complaint-ecommerce-insurance-company", "cyber-fraud-complaint-1930-bank-refund"]),
]
_G = {s_: (s_, t_, d_) for s_, t_, d_ in GUIDES}
_seen = [x for _, l in GUIDE_CATS for x in l]
assert sorted(_seen) == sorted(_G), "every guide must sit in exactly one category: " + str(set(_G) ^ set(_seen))


GUIDES_HUB = "startup-legal-guides-india"
GUIDE_CAT_BLURB = {
    "Selling online": "The e-commerce rules that apply from 1 January 2027 to websites, apps and marketplaces.",
    "Funding and founders": "Raising money and splitting ownership: the startup loan guarantee scheme, founders' agreements, term sheets and ESOPs.",
    "Data protection (DPDP Act)": "The Digital Personal Data Protection Act, 2023 for a small team: deadlines, website checks, consent, vendors, employee data and breaches.",
    "Registrations and licences": "What a new company must register for and file: first licences, MCA filings, trademarks and FSSAI.",
    "Employment": "Hiring and exits under Indian law: the Labour Codes, non-compete clauses and unpaid salary or full and final dues.",
    "Recovery and legal notices": "Getting paid and answering claims: MSME delayed payments, sending a legal notice for money and replying to one.",
    "Consumer and cyber complaints": "Complaints against online sellers and insurers, and what to do after a cyber fraud.",
}


def cat_id(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def guide_hub_sections():
    """Hub page body: one section per category, each a heading that opens to its guides."""
    out = []
    for name, slugs in GUIDE_CATS:
        cards = "".join(f'<li><a href="/{s_}"><strong>{esc(t_)}</strong><span>{esc(d_)}</span></a></li>'
                        for s_, t_, d_ in (_G[x] for x in slugs))
        out.append(f'<details class="fold gcat" id="{cat_id(name)}"><summary><h2>{esc(name)}</h2> <span class="n">{len(slugs)}</span></summary>'
                   f'<div class="fold-body"><p>{esc(GUIDE_CAT_BLURB[name])}</p><ul class="cards">{cards}</ul></div></details>')
    # a link to /guides#category opens that category
    out.append("<script>(function(){function o(){var e=location.hash&&document.getElementById(location.hash.slice(1));"
               "if(e&&e.tagName==='DETAILS'){e.open=true;e.scrollIntoView();}}o();addEventListener('hashchange',o);})();</script>")
    return "".join(out)


def guide_cat(slug):
    """Name of the category a guide belongs to, or None."""
    for name, slugs in GUIDE_CATS:
        if slug in slugs:
            return name
    return None


def guide_folds(cls, cards=False, skip=None, open_cat=None):
    """The guides as one collapsed heading per category."""
    out = []
    for name, slugs in GUIDE_CATS:
        rows = [_G[x] for x in slugs if x != skip]
        if not rows:
            continue
        if cards:
            inner = '<ul class="cards">' + "".join(
                f'<li><a href="/{s_}"><strong>{esc(t_)}</strong><span>{esc(d_)}</span></a></li>' for s_, t_, d_ in rows) + '</ul>'
        else:
            inner = '<ul>' + "".join(f'<li><a href="/{s_}">{esc(t_)}</a></li>' for s_, t_, _ in rows) + '</ul>'
        out.append(f'<details class="{cls}"{" open" if name == open_cat else ""}><summary>{esc(name)} '
                   f'<span class="n">{len(rows)}</span></summary>{inner}</details>')
    return "".join(out)


# Footer "About" links, grouped the same way.
ABOUT_CATS = [
    ("The practice", [
        '<a href="/varun-bhutani-advocate-gurugram">Advocate Varun Bhutani</a>',
        '<a href="/startup-corporate-law-practice-areas-gurugram">Practice areas</a>',
        '<a href="/legal-retainer-outside-counsel-startups">Legal retainer for startups</a>',
        '<a href="/startup-insights">Startup Insights</a>',
        '<a href="/varun-bhutani-articles-media">Articles and interviews</a>',
        'In Bar &amp; Bench: <a href="{BNB_COLUMN}" rel="noopener">{BNB_TITLE}</a>',
    ]),
    ("Lawyer in Gurgaon, by matter", [
        '<a href="/startup-lawyer-gurgaon-gurugram">Startup lawyer in Gurgaon</a>',
        '<a href="/corporate-lawyer-gurgaon">Corporate lawyer in Gurgaon</a>',
        '<a href="/contract-drafting-lawyer-gurgaon">Contract drafting &amp; review</a>',
        '<a href="/dpdp-lawyer-gurugram">DPDP lawyer in Gurugram</a>',
        '<a href="/nbfc-fintech-lawyer-gurgaon">NBFC &amp; fintech lawyer in Gurgaon</a>',
        '<a href="/employment-labour-lawyer-gurgaon">Employment &amp; labour lawyer</a>',
    ]),
    ("Recovery and disputes", [
        '<a href="/debt-recovery-lawyer-gurgaon">Debt recovery lawyer in Gurgaon</a>',
        '<a href="/msme-delayed-payment-lawyer-gurgaon">MSME delayed payment lawyer</a>',
        '<a href="/cheque-bounce-lawyer-gurgaon">Cheque bounce lawyer in Gurgaon</a>',
        '<a href="/hrera-advocate-gurugram">HRERA advocate in Gurugram</a>',
        '<a href="/consumer-court-gurgaon-complaint">Consumer court, Gurgaon</a>',
    ]),
    ("Registrations", [
        '<a href="/company-registration-gurgaon">Company registration in Gurgaon</a>',
        '<a href="/trademark-registration-gurgaon">Trademark registration in Gurgaon</a>',
        '<a href="/business-registrations-licences-india">Registrations &amp; licences</a>',
    ]),
]

BCI_SHORT = ("As per Bar Council of India rules, this website is for information only and is not a "
             "solicitation or advertisement.")

# Upcoming engagements: shown on the home page and profile while upcoming, and as Event structured data.
EVENTS = {
    "weave-women-entrepreneurs-workshop-ims-noida": {
        "name": "WEAVE 5th in Series: Women Entrepreneurs Acceleration for Value Enhancement",
        "short": "WEAVE: Women Entrepreneurs Workshop",
        "start": "2027-01-07T10:00:00+05:30", "end": "2027-01-08T17:00:00+05:30",
        "when": "7–8 January 2027 · 10 AM to 5 PM",
        "where": "IMS Noida, Sector 62",
        "role": "Speaker: legal requirements, regulations and compliances",
        "blurb": "A two-day physical mentorship workshop for women entrepreneurs by the Textile Sector Skill Council, supported by IMS Noida, with 13 speakers from industry, academia, incubators and NASSCOM.",
        "description": "Two-day physical mentorship workshop for existing and budding women entrepreneurs by the Textile Sector Skill Council (TSC), supported by the Institute of Management Studies (IMS), Noida, covering funding, go-to-market, finance, incubators and legal compliance.",
        "venue": {"name": "Institute of Management Studies (IMS), Noida", "street": "A-8B, A Block, Institutional Area, Sector 62",
                  "city": "Noida", "region": "Uttar Pradesh"},
        "organizer": {"name": "Textile Sector Skill Council", "url": "https://texskill.in", "email": "info@texskill.in"},
        "supporter": {"name": "Institute of Management Studies (IMS), Noida"},
        "price": "749", "currency": "INR", "lang": ["en", "hi"],
        "speakers": [
            ("Veena Swarup", "Program Mentor and Former Director, HR", "Engineers India Ltd"),
            ("Dr. Swapna Mishra", "Chief Executive Officer", "Textile Sector Skill Council"),
            ("Chirag Gupta", "Vice President", "IMS Noida"),
            ("Meenu Chopra", "Executive Director", "All India Artisans and Craftspersons Welfare Association (AIACA)"),
            ("Shilpy Kochhar", "Director, Research and Development Office", "Ashoka University"),
            ("Dr. Anita Tripathy Lal", "Professor, Communication and Entrepreneurship", "FORE School of Management"),
            ("Alok Pandey", "Chief Executive Officer", "Atal Incubation Center, IIT Delhi Technopark, Sonipat"),
            ("Pooja Goswami", "Founder and CEO", "Ramja Genosensor Pvt. Ltd."),
            ("Dr. Swati Dhir", "Professor, OB/HRM Area, and Program Chair, PGDM (HRM)", "IMI"),
            ("Varun Bhutani", "Managing Advocate", "Millennium Chambers"),
            ("Dr. Shivani Gupta", "Co-founder and CEO", "Inochi Care"),
            ("Prof. Dr. Pragati Chauhan", "Associate Director, Peace and Sustainability; Professor, School of Business", "Manav Rachna University"),
            ("Kaamna Jain", "Lead, Communication and Collaboration", "NASSCOM"),
        ],
    },
}

def upcoming_events():
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))
    return [(s, e) for s, e in sorted(EVENTS.items(), key=lambda x: x[1]["start"])
            if datetime.datetime.fromisoformat(e["end"]) >= now]

def upcoming_html(heading_tag="h2", hid="up"):
    items = upcoming_events()
    if not items:
        return ""
    cards = "".join(
        f'<li><a href="/{s}"><img src="/assets/img/{s}-2027.webp" alt="{esc(e["short"])} poster" loading="lazy" width="1206" height="1620">'
        f'<span class="ev-body"><span class="ev-date"><time datetime="{e["start"][:10]}">{esc(e["when"])}</time> · {esc(e["where"])}</span>'
        f'<strong>{esc(e["short"])}</strong><span>{esc(e["blurb"])}</span><span class="ev-role">{esc(e["role"])}</span></span></a></li>'
        for s, e in items)
    return (f'<section class="band upcoming-band" aria-labelledby="{hid}"><div class="wrap">'
            f'<{heading_tag} id="{hid}">Upcoming</{heading_tag}>'
            f'<p class="sub">Talks, workshops and sessions where Advocate Varun Bhutani is speaking.</p>'
            f'<ul class="events">{cards}</ul></div></section>')

def event_schema(slug, image):
    e = EVENTS[slug]
    url = DOMAIN + "/" + slug
    performers = []
    for n, t, o in e["speakers"]:
        if n == "Varun Bhutani":
            performers.append({"@id": DOMAIN + "/varun-bhutani-advocate-gurugram#varun"})
        else:
            performers.append({"@type": "Person", "name": n, "jobTitle": t, "affiliation": {"@type": "Organization", "name": o}})
    v = e["venue"]
    return {
        "@type": "Event", "@id": url + "#event", "name": e["name"], "description": e["description"], "url": url,
        "startDate": e["start"], "endDate": e["end"], "inLanguage": e["lang"],
        "eventStatus": "https://schema.org/EventScheduled",
        "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
        "location": {"@type": "Place", "name": v["name"], "address": {"@type": "PostalAddress",
                     "streetAddress": v["street"], "addressLocality": v["city"], "addressRegion": v["region"], "addressCountry": "IN"}},
        "image": [image] if image else [],
        "organizer": [{"@type": "Organization", "name": e["organizer"]["name"], "url": e["organizer"]["url"], "email": e["organizer"]["email"]}],
        "sponsor": {"@type": "Organization", "name": e["supporter"]["name"]},
        "performer": performers,
        "audience": {"@type": "BusinessAudience", "audienceType": "Women entrepreneurs, existing and budding"},
        "offers": {"@type": "Offer", "price": e["price"], "priceCurrency": e["currency"], "url": e["organizer"]["url"],
                   "availability": "https://schema.org/LimitedAvailability", "validFrom": "2026-12-01T00:00:00+05:30"},
    }

def org_schema():
    return {
        "@type": ["LegalService", "LocalBusiness"],
        "@id": DOMAIN + "/#firm",
        "name": FIRM["name"],
        "url": DOMAIN + "/",
        "email": FIRM["email"],
        "telephone": FIRM["phone"],
        "description": "Advocate's practice in Sector 38, Gurugram (Gurgaon), Haryana, advising founders and growing companies on corporate, commercial and regulatory matters.",
        "address": {"@type": "PostalAddress", "streetAddress": FIRM["street"], "addressLocality": FIRM["city"],
                    "addressRegion": FIRM["region"], "postalCode": FIRM["pin"], "addressCountry": "IN"},
        "areaServed": [{"@type": "City", "name": "Gurugram", "alternateName": "Gurgaon"}, {"@type": "City", "name": "New Delhi"}, {"@type": "City", "name": "Noida"}, {"@type": "Country", "name": "India"}],
        "hasMap": "https://www.google.com/maps/search/?api=1&query=Millennium+Chambers+325H+Sector+38+Gurugram",
        "priceRange": "On request",
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "10:00", "closes": "19:00"}],
        "image": DOMAIN + "/assets/img/og-default.jpg",
        "logo": DOMAIN + "/assets/icon-512.png",
        "knowsAbout": ["Startup law", "Venture capital transactions", "Commercial contracts", "DPDP Act 2023",
                       "Labour Codes", "Gig worker compliance", "Consumer protection", "FSSAI food and nutraceutical regulation", "Trademarks", "Commercial leasing",
                       "Debt recovery", "Cheque bounce cases under Section 138 NI Act", "SARFAESI Act", "Insolvency and Bankruptcy Code",
                       "Arbitration", "NBFC and fintech regulation", "Non-convertible debentures and structured finance", "MSME payment recovery",
                       "Cross-border debt recovery in India", "Enforcement of foreign judgments and arbitral awards in India", "FEMA and foreign investment", "India market entry and licences"],
        "founder": {"@id": DOMAIN + "/varun-bhutani-advocate-gurugram#varun"},
        "sameAs": [FIRM["linkedin_firm"], FIRM["youtube"], "https://www.crunchbase.com/organization/millennium-chambers-1c85", "https://www.f6s.com/millennium-chambers", "https://g.page/r/CW2Gd4iYXakHEBM", "https://www.blinx.biz/millennium-chambers", "https://www.trustpilot.com/review/millenniumchambers.in"],
    }

BNB_COLUMN = "https://www.barandbench.com/columns/dpdp-is-not-a-paper-tiger-a-candid-note-to-founders"
BNB_TITLE = "DPDP is not a paper tiger: A candid note to founders"

# Bar & Bench's own picture for the column: shown from their server, credited and linked, never copied into this site.
BNB_IMG = "https://cf-images.assettype.com/barandbench/2026-11-26/l7f98bsa/ViewPoint-MIddle-Single-Image-543copy.jpg?w={w}&h={h}&auto=format%2Ccompress&fit=max"
BNB_ALT = "A sign reading Why DPDP Now?, the picture published with Advocate Varun Bhutani's Bar & Bench column, DPDP is not a paper tiger"

def column_figure():
    small, large = esc(BNB_IMG.format(w=640, h=360)), esc(BNB_IMG.format(w=1200, h=675))
    return (f'<figure class="column-photo"><a href="{BNB_COLUMN}" rel="noopener"><img src="{small}" srcset="{small} 640w, {large} 1200w" '
            f'sizes="(max-width: 760px) 92vw, 520px" alt="{esc(BNB_ALT)}" width="1200" height="675" loading="lazy" decoding="async"></a>'
            f'<figcaption>Image: Bar &amp; Bench</figcaption></figure>')

def column_schema():
    """Varun Bhutani's column published by Bar & Bench, linked to him as author."""
    return {"@type": "Article", "@id": BNB_COLUMN + "#article", "headline": BNB_TITLE, "url": BNB_COLUMN,
            "description": "Most business websites reviewed have not yet met the privacy rules of 2011. What founders should do before the DPDP Act's main duties apply on 13 May 2027.",
            "image": BNB_IMG.format(w=1200, h=675), "articleSection": "Columns",
            "about": [{"@type": "Legislation", "name": "Digital Personal Data Protection Act, 2023"},
                      {"@type": "Legislation", "name": "Digital Personal Data Protection Rules, 2025"}],
            "datePublished": "2026-12-21", "inLanguage": "en-IN",
            "author": {"@id": DOMAIN + "/varun-bhutani-advocate-gurugram#varun"},
            "publisher": {"@type": "Organization", "name": "Bar and Bench", "url": "https://www.barandbench.com"},
            "subjectOf": [{"@type": "WebPage", "url": u, "name": n, "publisher": {"@type": "Organization", "name": pub}}
                          for pub, n, u in COLUMN_COVERAGE]}

# Other publications that republished, summarised or listed the column (checked live on 29 December 2026; the four regional AI News copies were taken down).
COLUMN_COVERAGE = [
    ("DPDP News", "DPDP News daily digest, 22 December 2026", "https://www.dpdpnews.in/digest/2026-12-22"),
    ("Newshunt", BNB_TITLE, "https://newshunt.io/opinions/86930806260223/bar-bench-dpdp-is-not-a-paper-tiger-a-candid-note-to-founders-a480ebe016e617e9"),  # added 29 December 2026
    ("HackerNews24", BNB_TITLE, "https://www.hackernews24.com/story/20284"),
    ("AmicusOne", "AmicusOne summary of the column on Instagram", "https://www.instagram.com/p/DhN1rLdj9gG/"),
]

COLUMN_PAGES = {"varun-bhutani-articles-media", "varun-bhutani-advocate-gurugram", "dpdp-act-compliance-startups-india", "dpdp-website-checklist-founders", "dpdp-lawyer-gurugram", "does-dpdp-act-apply-small-business-d2c",
                "data-breach-72-hours-dpdp-act", "whatsapp-marketing-consent-dpdp-act", "dpdp-vendor-contract-data-processor-agreement", "dpdp-act-employee-data-hr"}

def person_schema():
    return {
        "@type": "Person",
        "@id": DOMAIN + "/varun-bhutani-advocate-gurugram#varun",
        "name": "Varun Bhutani",
        "jobTitle": "Managing Advocate",
        "disambiguatingDescription": "Advocate in Gurugram, India, and founder of the law practice Millennium Chambers; formerly Head of Legal at YesMadam and Zypp Electric.",
        "hasOccupation": {"@type": "Occupation", "name": "Advocate", "occupationLocation": {"@type": "Country", "name": "India"}},
        "hasCredential": [
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "Enrolment as an advocate", "name": "Enrolment No. D/9450/2018",
             "recognizedBy": {"@type": "Organization", "name": "Bar Council of Delhi"}},
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "B.A. LL.B., Ramaiah College of Law, Bengaluru (2018)"},
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "LL.M. in Corporate Law, MUIT University, Noida (2020)"},
            {"@type": "EducationalOccupationalCredential", "credentialCategory": "certificate", "name": "Certificate course on Corporate and Investment Laws, conducted with NLSIU, Bengaluru (2017)"}],
        "worksFor": {"@id": DOMAIN + "/#firm"},
        "url": DOMAIN + "/varun-bhutani-advocate-gurugram",
        "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Ramaiah College of Law, Bengaluru"},
                     {"@type": "CollegeOrUniversity", "name": "MUIT University, Noida"}],
        "address": {"@type": "PostalAddress", "addressLocality": "Gurugram", "addressRegion": "Haryana", "addressCountry": "IN"},
        "knowsAbout": ["Startup and venture capital law", "DPDP Act 2023", "Labour Codes", "Fintech and NBFC regulation",
                       "Commercial contracts", "Trademarks", "IBC and SARFAESI", "Debt recovery", "Section 138 Negotiable Instruments Act",
                       "Arbitration", "Structured finance and non-convertible debentures", "IPO and DRHP readiness",
                       "Road safety SOPs and motor accident claims", "Corporate governance"],
        "sameAs": [FIRM["linkedin_varun"], FIRM["superlawyer"], FIRM["youtube"], "https://lawrato.com/advocate-varun-bhutani", "https://lawtribe.com/community/varunbhutani", "https://www.startupindia.gov.in/bhaskar/profile?bhaskarid=IN-1126-9572LF",
                   "https://ecourtsindia.com/advocate/varun-bhutani-3233", "https://lawyers.justia.com/lawyer/varun-bhutani-2508542",
                   "https://sessionize.com/varunbhutani", "https://www.barandbench.com/author/varun-bhutani",
                   "https://www.f6s.com/varun-bhutani", "https://independentresearcher.academia.edu/VarunBhutani"],
        "subjectOf": [{
            "@type": "VideoObject",
            "name": "Multi-Crore Chairman & a Padma Bhushan awardee Lost ₹7Cr to 1 WhatsApp Call (Yes Madam’s Legal Head)",
            "description": "Creator IRL podcast episode in which Advocate Varun Bhutani explains digital-arrest and WhatsApp scams, the 1930 cyber helpline, RBI rules on unauthorised transactions, the RBI Ombudsman, and legal blind spots for startup founders.",
            "uploadDate": "2026-05-18T22:58:55-07:00",
            "duration": "PT53M20S",
            "thumbnailUrl": "https://i.ytimg.com/vi/9z-4HXI7N98/hqdefault.jpg",
            "contentUrl": "https://www.youtube.com/watch?v=9z-4HXI7N98",
            "embedUrl": "https://www.youtube.com/embed/9z-4HXI7N98",
            "inLanguage": "en",
            "publisher": {"@type": "Organization", "name": "Creator In Real Life"},
        }],
    }

def about_folds():
    return "".join(
        f'<details class="fcat"><summary>{esc(n)} <span class="n">{len(l)}</span></summary><ul>'
        + "".join("<li>" + x.replace("{BNB_COLUMN}", BNB_COLUMN).replace("{BNB_TITLE}", esc(BNB_TITLE)) + "</li>" for x in l)
        + "</ul></details>" for n, l in ABOUT_CATS)


def esc(s):
    return html.escape(s, quote=True)

CSS_VER = "17"

def page(slug, title, description, body, h1, *, schema_extra=None, image=None, image_alt=None, lead=None, crumbs=True, kind="page", lang="en", trail=None):
    url = DOMAIN + ("/" if slug == "" else "/" + slug)
    graph = [org_schema()]
    if schema_extra:
        graph += schema_extra
    if crumbs and slug:
        steps = [("Home", DOMAIN + "/")] + [(n, DOMAIN + u) for n, u in (trail or [])] + [(h1, url)]
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(steps, 1)]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if (h == "/" + slug or (h == "/" and slug == "")) else ""}>{esc(t)}</a>'
        for h, t in NAV)
    og_img = image or (DOMAIN + "/assets/img/og-default.jpg")
    og_alt = image_alt if image and image_alt else (h1 if image else "Millennium Chambers, Gurugram")
    og_dim = img_size(og_img[len(DOMAIN):]) if og_img.startswith(DOMAIN) else None
    og_size = (f'<meta property="og:image:width" content="{og_dim[0]}">\n<meta property="og:image:height" content="{og_dim[1]}">\n') if og_dim else ""
    mid = "".join(f'<a href="{u}">{esc(n)}</a> <span aria-hidden="true">/</span> ' for n, u in (trail or []))
    crumb_html = (f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> '
                  f'{mid}<span>{esc(h1)}</span></nav>') if (crumbs and slug) else ""
    hero = "" if slug == "" else f"""
<header class="pagehead">
  <div class="wrap">
    {crumb_html}
    <h1>{esc(h1)}</h1>
    {f'<p class="lead">{esc(lead)}</p>' if lead else ''}
  </div>
</header>"""
    return f"""<!doctype html>
<html lang="{'hi-IN' if lang == 'hi' else 'en-IN'}">
<head>
<meta charset="utf-8">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});
try{{var a=JSON.parse(localStorage.getItem("mc_agree")||"null");if(a&&Date.now()-a.t<2592e6){{document.documentElement.className+=" agreed";if(a.stats)gtag('consent','update',{{analytics_storage:'granted'}});}}}}catch(e){{}}
(function(){{var q=/[?&]mc-visits=(on|off)(?:&|$)/.exec(location.search),k="mc_no_count";try{{if(q){{if(q[1]==='off')localStorage.setItem(k,"1");else localStorage.removeItem(k);}}if(localStorage.getItem(k))window['ga-disable-G-3J7MX1NHP5']=true;}}catch(e){{q=null;}}
if(q)document.addEventListener('DOMContentLoaded',function(){{var d=document.createElement('p');d.setAttribute('role','status');d.style.cssText='position:fixed;top:0;left:0;right:0;z-index:9999;margin:0;padding:14px;background:#111;color:#fff;text-align:center';d.textContent=q[1]==='off'?'Visits from this browser will not be counted.':'Visits from this browser will be counted again.';document.body.appendChild(d);setTimeout(function(){{d.remove();}},8000);}});}})();</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="{'article' if kind == 'article' else 'website'}">
<meta property="og:site_name" content="Millennium Chambers">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{'hi_IN' if lang == 'hi' else 'en_IN'}">
<meta property="og:image" content="{esc(og_img)}">
{og_size}<meta property="og:image:alt" content="{esc(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{esc(og_img)}">
<meta name="twitter:image:alt" content="{esc(og_alt)}">
<meta name="theme-color" content="#1c1d1f">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/icon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/assets/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v={CSS_VER}">
<script type="application/ld+json">
{ld}
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-3J7MX1NHP5"></script>
<script>gtag('js',new Date());gtag('config','G-3J7MX1NHP5',{{anonymize_ip:true}});</script>
</head>
<body class="{'home' if slug == '' else 'inner'}">
<a class="skip" href="#main">Skip to main content</a>
<div class="gate" id="gate" data-nosnippet role="region" aria-labelledby="gate-h">
  <div class="gate-box">
    <p><strong class="gate-h" id="gate-h">Disclaimer.</strong> Under the rules of the Bar Council of India, advocates may not solicit work or advertise. This website is for general information only, is not legal advice, and does not create an advocate-client relationship. See the <a href="/disclaimer">Disclaimer</a>, <a href="/privacy-policy">Privacy Policy</a> and <a href="/terms-of-use">Terms of Use</a>.</p>
    <div class="gate-act"><label class="gate-ck"><input type="checkbox" id="gate-stats"><span>Allow analytics cookies (visit counts only)</span></label><button type="button" class="btn" id="gate-ok" onclick="mcAgree()">Close</button></div>
  </div>
</div>
<header class="site">
  <div class="wrap bar">
    <a class="brand" href="/" aria-label="Millennium Chambers home"><span class="mark" aria-hidden="true">MC</span><span>Millennium Chambers</span></a>
    <button class="menu" aria-expanded="false" aria-controls="nav" onclick="var n=document.getElementById('nav');var o=n.classList.toggle('open');this.setAttribute('aria-expanded',o)">Menu</button>
    <nav id="nav" aria-label="Main">{nav}</nav>
  </div>
</header>
{hero}
<main id="main">
{body}
</main>
<footer class="site">
  <div class="wrap cols">
    <div>
      <p class="fbrand">Millennium Chambers</p>
      <address>{FIRM['street']}, {FIRM['city']}, {FIRM['region']} {FIRM['pin']}<br>
      General: <a href="mailto:{FIRM['email']}">{FIRM['email']}</a><br>
      Partnerships: <a href="mailto:{FIRM['partner']}">{FIRM['partner']}</a><br>
      Internships: <a href="mailto:{FIRM['internships']}">{FIRM['internships']}</a><br>
      Billing: <a href="mailto:{FIRM['invoice']}">{FIRM['invoice']}</a><br>
      <a href="tel:+919217648824">Call {FIRM['phone']}</a> · <a href="{FIRM['wa']}">WhatsApp</a><br>
      <button type="button" class="linkbtn" onclick="mcShare(this)">Share contact</button> · <a href="/varun-bhutani.vcf" type="text/vcard">Save to phone</a><br>
      Serving clients in Gurugram, New Delhi and Noida</address>
    </div>
    <div>
      <p class="fhead"><a href="/{GUIDES_HUB}">Guides for founders</a></p>
      {guide_folds("fcat")}
    </div>
    <div>
      <p class="fhead">About</p>
      {about_folds()}
      <ul>
        <li><a href="/startup-lawyer-delhi">Startup lawyer, Delhi</a> · <a href="/startup-lawyer-noida">Noida</a></li>
        <li lang="hi">हिंदी में: <a href="/paisa-vasooli-vakil-gurgaon">पैसा वसूली</a> · <a href="/cheque-bounce-vakil-gurgaon">चेक बाउंस</a> · <a href="/legal-notice-jawab-vakil-gurgaon">लीगल नोटिस का जवाब</a> · <a href="/rera-shikayat-vakil-gurugram">RERA शिकायत</a></li>
        <li><a href="{FIRM['linkedin_firm']}">LinkedIn</a> · <a href="{FIRM['youtube']}">YouTube</a></li>
        <li><a href="/disclaimer">Disclaimer</a> · <a href="/privacy-policy">Privacy</a> · <a href="/terms-of-use">Terms</a> · <button type="button" class="linkbtn" onclick="mcGate(true)">Cookie settings</button></li>
      </ul>
    </div>
  </div>
  <div class="wrap fine">{esc(BCI_SHORT)} Nothing on this site is legal advice, and viewing it or contacting us does not create an advocate-client relationship.</div>
</footer>
<button type="button" class="share-fab" onclick="mcShare(this)" aria-label="Share the contact details of Advocate Varun Bhutani">Share contact</button>
<button type="button" class="help-fab" aria-controls="help" aria-expanded="false" onclick="mcHelp()">Need help?</button>
<div class="help" id="help" data-nosnippet role="dialog" aria-modal="false" aria-labelledby="help-h" hidden>
  <div class="help-top"><p id="help-h">How can we help?</p><button type="button" class="help-x" aria-label="Close" onclick="mcHelp(false)">&times;</button></div>
  <form onsubmit="return mcSend(event)">
    <label for="h-topic">Topic</label>
    <select id="h-topic">
      <option value="{FIRM['email']}">General query or legal help</option>
      <option value="{FIRM['partner']}">Partnership or collaboration</option>
      <option value="{FIRM['internships']}">Internship</option>
      <option value="{FIRM['invoice']}">Billing or invoice</option>
    </select>
    <label for="h-name">Your name</label>
    <input id="h-name" autocomplete="name" required>
    <label for="h-email">Your email or phone</label>
    <input id="h-email" autocomplete="email" required>
    <label for="h-msg">Your question</label>
    <textarea id="h-msg" rows="4" required placeholder="Briefly describe what you need help with"></textarea>
    <input type="text" id="h-hp" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
    <label class="ck"><input type="checkbox" id="h-ok" required><span>I agree that Millennium Chambers may use these details only to reply to my query, as set out in the <a href="/privacy-policy">Privacy Policy</a>.</span></label>
    <button type="submit" class="btn" id="h-send">Send</button>
    <p class="help-alt" id="h-status">Or WhatsApp <a href="{FIRM['wa']}">{FIRM['phone']}</a>. Your message goes to <span id="h-to">{FIRM['email']}</span>.</p>
    <p class="note">Please do not share confidential details here. Contacting us does not create an advocate-client relationship.</p>
  </form>
</div>
<script>
function mcGate(o){{var g=document.getElementById('gate');if(o){{g.classList.add('gate-settings');try{{var a=JSON.parse(localStorage.getItem("mc_agree")||"null");document.getElementById('gate-stats').checked=!!(a&&a.stats);}}catch(e){{}}document.documentElement.classList.remove('agreed');}}}}
function mcAgree(){{var s=document.getElementById('gate-stats').checked;try{{localStorage.setItem("mc_agree",JSON.stringify({{t:Date.now(),stats:s}}));}}catch(e){{}}gtag('consent','update',{{analytics_storage:s?'granted':'denied'}});document.documentElement.classList.add('agreed');}}
(function(){{
function o(){{var h=location.hash;if(!h||h.length<2)return;var e=document.getElementById(decodeURIComponent(h.slice(1)));while(e){{if(e.tagName==='DETAILS')e.open=true;e=e.parentElement;}}}}
addEventListener('hashchange',o);
document.addEventListener('DOMContentLoaded',function(){{
o();
var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
var bar=document.createElement('div');bar.className='progress';bar.setAttribute('aria-hidden','true');document.body.appendChild(bar);
var tp=document.createElement('button');tp.type='button';tp.className='to-top';tp.setAttribute('aria-label','Back to top');tp.textContent='↑';tp.onclick=function(){{scrollTo({{top:0,behavior:rm?'auto':'smooth'}});}};document.body.appendChild(tp);
var hd=document.querySelector('header.site'),tick=false;
function sc(){{var m=document.documentElement.scrollHeight-innerHeight,y=scrollY;bar.style.transform='scaleX('+(m>0?y/m:0)+')';if(hd)hd.classList.toggle('scrolled',y>40);tp.classList.toggle('show',y>700);tick=false;}}
addEventListener('scroll',function(){{if(!tick){{tick=true;requestAnimationFrame(sc);}}}},{{passive:true}});sc();
var ns=document.querySelectorAll('[data-count]');
if(ns.length&&!rm&&('IntersectionObserver' in window)){{var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(!e.isIntersecting)return;io.unobserve(e.target);var n=e.target,t=+n.dataset.count,st=null;function f(ts){{if(!st)st=ts;var p=Math.min((ts-st)/1400,1);n.textContent=Math.round(t*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f);}}requestAnimationFrame(f);}});}},{{threshold:.4}});ns.forEach(function(n){{io.observe(n);}});}}
var r=document.querySelector('.rotate');
if(r&&!rm){{var w=r.dataset.words.split('|'),k=0;setInterval(function(){{r.classList.add('out');setTimeout(function(){{k=(k+1)%w.length;r.textContent=w[k];r.classList.remove('out');}},350);}},2600);}}
}});
}})();
function mcHelp(o){{var d=document.getElementById('help'),b=document.querySelector('.help-fab');if(o===undefined)o=d.hidden;d.hidden=!o;b.setAttribute('aria-expanded',o);if(o)document.getElementById('h-topic').focus();}}
document.addEventListener('change',function(e){{if(e.target.id==='h-topic')document.getElementById('h-to').textContent=e.target.value;}});
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href');if(h.indexOf('https://wa.me/919217648824')===0)gtag('event','contact_whatsapp');else if(h.indexOf('tel:')===0)gtag('event','contact_call');}});
function mcShare(b){{var t="Advocate Varun Bhutani\\nManaging Advocate, Millennium Chambers\\nPhone and WhatsApp: {FIRM['phone']}\\nEmail: {FIRM['email']}\\n{FIRM['street']}, {FIRM['city']}, {FIRM['region']} {FIRM['pin']}\\nSave contact: {DOMAIN}/varun-bhutani.vcf",o=b.textContent;
function done(m){{b.textContent=m;setTimeout(function(){{b.textContent=o;}},2500);}}
function old(){{var a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();var k=false;try{{k=document.execCommand('copy');}}catch(e){{}}a.remove();if(k)done('Copied');else location.href='/varun-bhutani.vcf';}}
if(navigator.share){{navigator.share({{title:'Advocate Varun Bhutani',text:t}}).catch(function(e){{if(e.name!=='AbortError')old();}});}}
else if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){{done('Copied');}},old);else old();}}
function mcSend(e){{e.preventDefault();if(document.getElementById('h-hp').value)return false;var t=document.getElementById('h-topic'),n=document.getElementById('h-name').value.trim(),c=document.getElementById('h-email').value.trim(),m=document.getElementById('h-msg').value.trim(),st=document.getElementById('h-status'),btn=document.getElementById('h-send');
var sub=t.options[t.selectedIndex].text+' - website query from '+n;
function fallback(){{location.href='mailto:'+t.value+'?subject='+encodeURIComponent(sub)+'&body='+encodeURIComponent(m+'\\n\\n'+n+' ('+c+')');}}
btn.disabled=true;btn.textContent='Sending...';
fetch('https://formsubmit.co/ajax/'+t.value,{{method:'POST',headers:{{'Content-Type':'application/json','Accept':'application/json'}},body:JSON.stringify({{_subject:sub,name:n,contact:c,message:m,page:location.href,_template:'table',_captcha:'false'}})}})
.then(function(r){{return r.json();}}).then(function(d){{if(d&&(d.success===true||d.success==='true')){{st.textContent='Thank you. Your message has been sent and we will reply shortly.';e.target.reset();btn.textContent='Sent';gtag('event','contact_form');}}else{{fallback();btn.disabled=false;btn.textContent='Send';}}}})
.catch(function(){{fallback();btn.disabled=false;btn.textContent='Send';}});return false;}}
</script>
<script>
(function(){{if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var els=document.querySelectorAll('.band h2,.band .sub,.areas li,.cards li,.videos li,.prose h2,.prose table,.prose figure:not(.wide),.related,details,.sidecard,.desk-strip figure,.stats li');
if(!els.length)return;document.documentElement.classList.add('js-rv');
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}});}},{{rootMargin:'0px 0px -8% 0px'}});
var g={{}};els.forEach(function(el){{var p=el.parentElement,k=p?([].indexOf.call(p.children,el)%6):0;el.classList.add('rv');el.style.transitionDelay=(k*70)+'ms';var r=el.getBoundingClientRect();if(r.top<innerHeight)el.classList.add('in');else io.observe(el);}});}})();
</script>
</body>
</html>
"""

MD = markdown.Markdown(extensions=["extra", "sane_lists", "toc"], extension_configs={"toc": {"permalink": False}})

NO_FOLD = {"varun-bhutani-articles-media", "disclaimer", "privacy-policy", "terms-of-use", "law-in-the-news", "law-by-industry"}


def _fold_level(html, tag, cls):
    parts = re.split(r'(?=<%s[ >])' % tag, html)
    out = parts[0]
    for sec in parts[1:]:
        m = re.match(r'<%s([^>]*)>(.*?)</%s>' % (tag, tag), sec, flags=re.S)
        if not m:
            out += sec
            continue
        out += (f'<details class="fold {cls}"><summary><{tag}{m.group(1)}>{m.group(2)}</{tag}></summary>'
                f'<div class="fold-body">{sec[m.end():]}</div></details>')
    return out


def fold_sections(html):
    """Show headings only: each section opens when its heading is clicked. The text stays in the page
    for search engines. The first h2 is the page's sub-title and its opening text stays visible."""
    chunks = re.split(r'(?=<h2[ >])', html)
    out = ""
    seen_h2 = 0
    for ch in chunks:
        is_h2 = ch.startswith("<h2")
        if is_h2:
            seen_h2 += 1
        if "<h3" in ch or not is_h2 or seen_h2 == 1:
            body = re.split(r'(?=<h3[ >])', ch)
            folded = body[0]
            for sec in body[1:]:
                m = re.match(r'<h3([^>]*)>(.*?)</h3>', sec, flags=re.S)
                inner = _fold_level(sec[m.end():], "h4", "sub")
                folded += (f'<details class="fold"><summary><h3{m.group(1)}>{m.group(2)}</h3></summary>'
                           f'<div class="fold-body">{inner}</div></details>')
            out += folded
        else:
            out += _fold_level(ch, "h2", "top")
    return out


def render_md(text):
    MD.reset()
    out = MD.convert(text)
    # external links open normally but get rel attributes
    out = re.sub(r'<a href="(https?://(?!www\.millenniumchambers\.in)[^"]+)"', r'<a href="\1" rel="noopener"', out)
    return out

def write(slug, content):
    d = OUT if slug == "" else os.path.join(OUT, slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(rebase(content))

def plain(md):
    """Markdown line without links and bold marks."""
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md).replace("**", "").strip()

def first_para(text):
    for block in text.split("\n\n"):
        b = block.strip()
        if b and not b.startswith("#") and not b.startswith("-") and not b.startswith("["):
            return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", re.sub(r"\*\*", "", b))
    return ""

def build_inner(slug, meta):
    src = open(os.path.join(ROOT, "content", slug + ".md")).read().strip()
    m = re.match(r"#\s+(.+)\n", src)
    h1 = m.group(1).strip()
    body_md = src[m.end():].strip()
    img = meta.get("image")
    img_abs = (DOMAIN + img) if img and img.startswith("/") else img
    figure = ""
    if img:
        cls = {"person": "portrait", "event": "poster"}.get(meta.get("type"), "wide")
        dim = img_size(img)
        size = f'width="{dim[0]}" height="{dim[1]}" ' if dim else ""
        figure = (f'<figure class="{cls}"><img src="{esc(img)}" alt="{esc(meta.get("image_alt", h1))}" '
                  f'{size}loading="eager" fetchpriority="high" referrerpolicy="no-referrer">'
                  + (f'<span class="photo-tag">{esc(meta["image_tag"])}</span>' if meta.get("image_tag") else "")
                  + '</figure>')
    article = render_md(body_md).replace("<p>{{bar-and-bench-column-image}}</p>", column_figure())
    if slug not in NO_FOLD:
        article = fold_sections(article)
    pdate = page_date(slug, meta)
    if slug in news_archive():
        article = (f'<p class="note"><strong>Earlier topic.</strong> This page gives the position on '
                   f'{datetime.date.fromisoformat(meta["date"]).strftime("%-d %B %Y")} and has not been updated since. '
                   'Check the current position before relying on it. '
                   '<a href="/law-in-the-news">Latest topics</a></p>') + article
    extra = []
    kind = meta.get("type", "page")
    cat = guide_cat(slug)
    trail = [("Guides", "/" + GUIDES_HUB), (cat, "/" + GUIDES_HUB + "#" + cat_id(cat))] if cat else None
    if slug.startswith("law-by-industry/"):
        trail = [("Law by Industry", "/law-by-industry")]
    if slug == "law-by-industry":
        names = re.findall(r"\*\*\[(.+?)\]\(/(law-by-industry/[a-z0-9-]+)\)", body_md)
        extra.append({"@type": "CollectionPage", "@id": DOMAIN + "/" + slug + "#page", "url": DOMAIN + "/" + slug,
                      "name": h1, "description": meta["description"], "inLanguage": "en-IN", "dateModified": pdate,
                      "publisher": {"@id": DOMAIN + "/#firm"},
                      "mainEntity": {"@type": "ItemList", "numberOfItems": len(names), "itemListElement": [
                          {"@type": "ListItem", "position": i, "name": n, "url": DOMAIN + "/" + u} for i, (n, u) in enumerate(names, 1)]}})
    if slug == GUIDES_HUB:
        article = article.replace("<p>{{guide-categories}}</p>", guide_hub_sections())
        extra.append({"@type": "CollectionPage", "@id": DOMAIN + "/" + slug + "#page", "url": DOMAIN + "/" + slug,
                      "name": h1, "description": meta["description"], "inLanguage": "en-IN", "dateModified": pdate,
                      "publisher": {"@id": DOMAIN + "/#firm"},
                      "author": {"@id": DOMAIN + "/varun-bhutani-advocate-gurugram#varun"},
                      "hasPart": [{"@type": "ItemList", "name": name, "description": GUIDE_CAT_BLURB[name],
                                   "url": DOMAIN + "/" + slug + "#" + cat_id(name), "numberOfItems": len(slugs),
                                   "itemListElement": [{"@type": "ListItem", "position": i, "name": _G[x][1], "url": DOMAIN + "/" + x}
                                                       for i, x in enumerate(slugs, 1)]} for name, slugs in GUIDE_CATS]})
        extra.append(person_schema())
    short = re.search(r"\*\*In short:\*\* (.+)", body_md)
    sources = re.search(r"^#{2,3} Sources\n\n(?:[^-\n].*\n\n)?((?:- .+\n?)+)", body_md, flags=re.M)
    if kind == "article":
        cites = []
        for line in (sources.group(1).strip().split("\n") if sources else []):
            link = re.search(r"\]\((https?://[^)]+)\)", line)
            cites.append({"@type": "CreativeWork", "name": plain(line[2:]), **({"url": link.group(1)} if link else {})})
        extra.append({"@type": "Article", "headline": h1, **({"abstract": plain(short.group(1))} if short else {}),
                      **({"citation": cites} if cites else {}), "description": meta["description"],
                      "author": {"@id": DOMAIN + "/varun-bhutani-advocate-gurugram#varun"},
                      "publisher": {"@id": DOMAIN + "/#firm"}, "dateModified": pdate, "inLanguage": "en-IN",
                      **({"articleSection": cat, "isPartOf": {"@id": DOMAIN + "/" + GUIDES_HUB + "#page"}} if cat else {}),
                      **({"isPartOf": {"@id": DOMAIN + "/law-by-industry#page"}, "articleSection": "Law by Industry"} if slug.startswith("law-by-industry/") else {}),
                      **({"datePublished": meta["date"]} if meta.get("date") else {}),
                      "mainEntityOfPage": DOMAIN + "/" + slug, **({"image": img_abs} if img else {})})
        extra.append(person_schema())
    if kind == "person":
        p = person_schema()
        if img:
            p["image"] = img_abs
        extra.append(p)
        extra.append({"@type": "ProfilePage", "mainEntity": {"@id": p["@id"]}, "url": DOMAIN + "/" + slug})
    if kind == "page" and meta.get("faq"):
        extra.append(person_schema())
    if kind == "event" and slug in EVENTS:
        extra.append(event_schema(slug, img_abs))
        extra.append(person_schema())
    if kind == "person" or meta.get("faq"):
        faqs = re.findall(r"\*\*([^*\n]+\?)\*\*\s*\n(.+?)(?:\n\n|$)", body_md, flags=re.S)
        if faqs:
            extra.append({"@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer",
                 "text": re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", a).strip()}} for q, a in faqs]})
    if slug in COLUMN_PAGES:
        if not any(e.get("@type") == "Person" for e in extra):
            extra.append(person_schema())
        extra.append(column_schema())
    byline = ""
    if kind == "article":
        byline = (f'<p class="byline">By <a href="/varun-bhutani-advocate-gurugram">Varun Bhutani, Advocate</a> · '
                  f'Millennium Chambers, Gurugram · ' + " · ".join(
                      f'{w} <time datetime="{d}">{datetime.date.fromisoformat(d).strftime("%-d %B %Y")}</time>'
                      for w, d in (("Published", meta.get("date")), ("Updated", pdate)) if d and not (w == "Updated" and d == meta.get("date"))) + '</p>')
    related = ""
    if kind == "article":
        related = (f'<aside class="related" aria-labelledby="rel"><h2 id="rel"><a href="/{GUIDES_HUB}">More guides for founders</a></h2>'
                   f'{guide_folds("fold gcat", cards=True, skip=slug, open_cat=cat)}</aside>')
    rel = meta.get("related") or []
    if rel:
        hi = meta.get("lang") == "hi"
        head = "संबंधित पेज" if hi else "Related pages"
        article += (f'<section class="see-also" aria-label="{head}"><h2>{head}</h2><ul>'
                    + "".join(f'<li><a href="/{r}">{esc(PAGES[r]["nav"] if PAGES[r].get("nav") else PAGES[r]["title"].split(" | ")[0])}</a></li>' for r in rel)
                    + '</ul></section>')
    note = ('<p class="note">This page is general information only, not legal advice, and is not a solicitation '
            'or advertisement under the Bar Council of India Rules.</p>') if kind in ("article", "person") else ""
    body = f"""<div class="wrap content-grid">
<article class="prose">
{byline}
{figure}
{article}
{note}
</article>
<aside class="side" aria-label="Contact Millennium Chambers">
  <div class="sidecard">
    <p class="fhead">Millennium Chambers</p>
    <p>{FIRM['street']}, {FIRM['city']}, {FIRM['region']} {FIRM['pin']}</p>
    <p><a href="mailto:{FIRM['email']}">{FIRM['email']}</a><br><a href="{FIRM['wa']}">WhatsApp {FIRM['phone']}</a></p>
    <p class="note">Information only. Not a solicitation or legal advice.</p>
  </div>
  <div class="sidecard light">
    <p class="fhead">Startup &amp; MSME Help Desk</p>
    <p>Founders and MSME owners with a question on funding, unpaid dues, notices, licences or contracts: <a href="/startup-msme-help-desk">see the Help Desk</a> or call <a href="tel:+919217648824">{FIRM['phone']}</a>.</p>
  </div>
  {'' if slug == GUIDES_HUB else f'''<div class="sidecard light">
    <p class="fhead"><a href="/{GUIDES_HUB}">Guides for founders</a></p>
    {guide_folds("scat", skip=slug, open_cat=guide_cat(slug))}
  </div>'''}
</aside>
</div>
{f'<div class="wrap">{related}</div>' if related else ''}"""
    html_out = page(slug, meta["title"], meta["description"], body, h1, schema_extra=extra, image=img_abs, image_alt=meta.get("image_alt"), kind=kind, lang=meta.get("lang", "en"), trail=trail)
    if kind == "article":
        dates = f'<meta property="article:modified_time" content="{pdate}">\n<meta property="article:author" content="{DOMAIN}/varun-bhutani-advocate-gurugram">\n'
        if meta.get("date"):
            dates = f'<meta property="article:published_time" content="{meta["date"]}">\n' + dates
        html_out = html_out.replace("</head>", dates + "</head>", 1)
    alt = meta.get("alt_lang")
    if alt:
        me = "hi-IN" if meta.get("lang") == "hi" else "en-IN"
        other = "en-IN" if me == "hi-IN" else "hi-IN"
        links = (f'<link rel="alternate" hreflang="{me}" href="{DOMAIN}/{slug}">\n'
                 f'<link rel="alternate" hreflang="{other}" href="{DOMAIN}/{alt}">\n')
        html_out = html_out.replace("</head>", links + "</head>", 1)
    write(slug, html_out)
    return h1

def build_home():
    title = "Lawyer & Advocate in Gurugram, Gurgaon | Millennium Chambers"
    desc = ("Advocate Varun Bhutani's practice in Sector 38, Gurugram: startup, corporate, contracts, DPDP, Labour Codes, "
            "debt recovery and RERA matters.")
    areas = [
        ("Startups & venture capital", "Incorporation, founder and shareholder agreements, ESOPs, term sheets, investment documentation and post-closing compliance."),
        ("Commercial contracts", "Vendor, customer, SaaS, payment-gateway, franchise and partnership agreements."),
        ("Labour & gig workforce", "The four Labour Codes, gig and platform-worker compliance, employment policies."),
        ("Data protection & technology", "DPDP Act, 2023 compliance, privacy policies and platform terms."),
        ("Consumer protection", "Consumer notices, complaints and e-commerce compliance."),
        ("FSSAI & nutraceuticals", "Label and claims reviews, FSSAI notice replies and product-range compliance for food and supplement brands."),
        ("Intellectual property", 'Trademark filing, prosecution and opposition.'),
        ("Real estate & leasing", "Commercial leases and leave-and-licence agreements."),
        ("Debt recovery & disputes", "Legal notices, cheque-bounce cases, SARFAESI, IBC, arbitration and recovery suits for lenders and businesses."),
        ("NBFC, fintech & debt finance", "Lending documentation, RBI compliance, NCDs, term loans and lease financing."),
        ("Foreign companies & law firms", "India-side counsel for clients abroad: recovery from Indian parties, enforcing foreign judgments and awards, compliance, licences and India entry."),
    ]
    area_html = "".join(f"<li><h3>{esc(a)}</h3><p>{esc(b)}</p></li>" for a, b in areas)
    reviews = "".join(f'<li><blockquote><p>{esc(t)}</p><footer>{esc(n)}, Google review</footer></blockquote></li>' for n, t in REVIEWS)
    guides = "".join(f'<li><a href="/{s}"><strong>{esc(t)}</strong><span>{esc(d)}</span></a></li>' for s, t, d in GUIDES)
    videos = [("KGMC34rtDEY", "Dark patterns on three real screens: basket sneaking, drip pricing and false urgency"),
              ("TBYqLXT53zU", "Startup loan guarantee up to ₹20 crore: three checks before you apply"),
              ("r7C3XZ8Vo5Y", "Telecom Regulatory Sandbox Rules, 2026: what startups should know"),
              ("MrQHZOz9YGk", "NCLAT on share-purchase money and Section 5(8) IBC")]
    vid_html = "".join(
        f'<li><a class="video" href="https://www.youtube.com/watch?v={v}" rel="noopener">'
        f'<img src="https://i.ytimg.com/vi/{v}/hqdefault.jpg" alt="{esc(t)} (video thumbnail)" loading="lazy" width="480" height="360">'
        f'<span class="play" aria-hidden="true"></span><strong>{esc(t)}</strong></a></li>' for v, t in videos)
    faq = [
        ("Where is Millennium Chambers located?", "Millennium Chambers is at 325H, Sector 38, Cabin Number 4, Gurugram (Gurgaon), Haryana 122001, and works with founders and companies across India, and with companies and law firms abroad on their Indian matters."),
        ("Does Millennium Chambers work with companies outside India?", "Yes. It acts as India-side counsel for foreign companies and law firms: recovering dues from Indian parties, enforcing foreign judgments and arbitral awards, compliance with Indian law, licences and registrations, and setting up in India."),
        ("Is Millennium Chambers an advocate's office in Gurgaon?", "Yes. It is the practice of Advocate Varun Bhutani, enrolled with the Bar Council of Delhi (Enrolment No. D/9450/2018), with its office in Sector 38, Gurugram, the city also known as Gurgaon."),
        ("What kind of matters does Millennium Chambers handle?", "Corporate, commercial and regulatory work for startups and growing companies: incorporation and fundraising documents, commercial contracts, DPDP Act and Labour Code compliance, consumer protection, FSSAI labelling and claims for food and nutraceutical brands, trademarks, commercial leases, legal notices and arbitration support."),
        ("Who leads Millennium Chambers?", "Advocate Varun Bhutani, enrolled with the Bar Council of Delhi since December 2018, is the Managing Advocate. He has worked in-house with technology and consumer companies, most recently as Head of Legal at YesMadam."),
        ("When do the main DPDP Act obligations apply?", "Under the DPDP Rules, 2025, consent manager rules apply from 13 November 2026 and the core obligations for data fiduciaries apply from 13 May 2027."),
    ]
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    faq_schema = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    body = f"""
<section class="hero">
  <div class="wrap hero-grid">
   <div>
    <p class="eyebrow">Legal counsel for India's startups · Gurugram · New Delhi · Noida</p>
    <h1>Advocate &amp; startup lawyer in Gurugram (Gurgaon)</h1>
    <p class="lead">Millennium Chambers is the practice of Advocate Varun Bhutani in Sector 38, Gurugram (Gurgaon), advising founders and growing companies on corporate, commercial and regulatory matters, from incorporation and fundraising to contracts, compliance and disputes.</p>
    <p class="rot-line">Working with <span class="rotate" data-words="startup founders|MSME owners|consumer and D2C brands|NBFCs and fintechs|foreign companies entering India">startup founders</span></p>
    <p class="cta"><a class="btn" href="/startup-corporate-law-practice-areas-gurugram">Practice areas</a> <a class="btn ghost" href="#guides">Guides for founders</a> <a class="btn ghost" href="/startup-msme-help-desk">Startup &amp; MSME Help Desk</a> <a class="btn ghost" href="#contact">Contact</a></p>
   </div>
   <figure class="hero-photo"><a href="/varun-bhutani-advocate-gurugram"><img src="/assets/img/varun-bhutani-et-legalworld.webp" alt="Advocate Varun Bhutani in an interview with ET LegalWorld" width="900" height="1200" loading="eager"><span class="photo-tag">As featured on ET LegalWorld</span></a></figure>
  </div>
</section>

<section class="stats-band" aria-label="The practice at a glance">
  <div class="wrap">
    <ul class="stats">
      <li><strong><span data-count="50">50</span>+</strong><span>startups worked with</span></li>
      <li><strong><span data-count="10">10</span></strong><span>desks at the <a href="/startup-msme-help-desk">Startup &amp; MSME Help Desk</a></span></li>
      <li><strong><span data-count="{len(GUIDES)}">{len(GUIDES)}</span></strong><span>plain-English guides for founders</span></li>
      <li><strong><span data-count="3">3</span></strong><span>cities: Gurugram, New Delhi, Noida</span></li>
    </ul>
  </div>
  <div class="marquee"><p class="marquee-label">In the media</p><div class="track"><div class="set"><span><a href="/varun-bhutani-advocate-gurugram#media-and-public-engagements">ET LegalWorld</a></span><span><a href="https://superlawyer.in/when-courtroom-strategy-meets-startup-innovation-the-journey-of-a-legal-leader-varun-bhutani" rel="noopener">SuperLawyer</a></span><span><a href="{BNB_COLUMN}" rel="noopener">Bar &amp; Bench</a></span><span><a href="https://www.linkedin.com/feed/update/urn:li:share:7434120848267104256/" rel="noopener">HR Association of India</a></span><span><a href="https://www.linkedin.com/posts/varun-bhutani-2862b3158_startuplaw-legalfundamentals-imsdiaopenday-ugcPost-7451224247168860161-v6Og" rel="noopener">Salaam Namaste 90.4 FM</a></span><span><a href="https://www.youtube.com/watch?v=9z-4HXI7N98" rel="noopener">Creator IRL Podcast</a></span></div><div class="set" aria-hidden="true"><span><a href="/varun-bhutani-advocate-gurugram#media-and-public-engagements" tabindex="-1">ET LegalWorld</a></span><span><a href="https://superlawyer.in/when-courtroom-strategy-meets-startup-innovation-the-journey-of-a-legal-leader-varun-bhutani" rel="noopener" tabindex="-1">SuperLawyer</a></span><span><a href="{BNB_COLUMN}" rel="noopener" tabindex="-1">Bar &amp; Bench</a></span><span><a href="https://www.linkedin.com/feed/update/urn:li:share:7434120848267104256/" rel="noopener" tabindex="-1">HR Association of India</a></span><span><a href="https://www.linkedin.com/posts/varun-bhutani-2862b3158_startuplaw-legalfundamentals-imsdiaopenday-ugcPost-7451224247168860161-v6Og" rel="noopener" tabindex="-1">Salaam Namaste 90.4 FM</a></span><span><a href="https://www.youtube.com/watch?v=9z-4HXI7N98" rel="noopener" tabindex="-1">Creator IRL Podcast</a></span></div></div></div>
</section>

<section class="band alt" aria-labelledby="col" style="padding:40px 0">
  <div class="wrap column-feature">
   {column_figure()}
   <div>
    <p class="eyebrow">Column in Bar &amp; Bench · 21 December 2026</p>
    <h2 id="col"><a href="{BNB_COLUMN}" rel="noopener">{BNB_TITLE}</a></h2>
    <p>Advocate Varun Bhutani on what a review of more than 300 Indian business websites showed, and what small companies should do before the data protection law applies on 13 May 2027.</p>
    <p><a class="more" href="{BNB_COLUMN}" rel="noopener">Read the column in Bar &amp; Bench</a> · <a class="more" href="/varun-bhutani-articles-media">All articles and interviews</a></p>
   </div>
  </div>
</section>

{upcoming_html()}

<section class="band" aria-labelledby="pa">
  <div class="wrap">
    <h2 id="pa">Practice areas</h2>
    <ul class="areas">{area_html}</ul>
    <p><a class="more" href="/startup-corporate-law-practice-areas-gurugram">Practice areas in detail</a></p>
    <details class="fold"><summary><h3>All pages by topic</h3></summary><div class="fold-body">
    <p><a class="more" href="/startup-msme-help-desk">Startup &amp; MSME Help Desk: one number for registrations, unpaid dues, notices, contracts and compliance</a></p>
    <p><a class="more" href="/startup-lawyer-gurgaon-gurugram">Startup lawyer in Gurgaon: how we work with founders</a></p>
    <p><a class="more" href="/dpdp-lawyer-gurugram">DPDP lawyer in Gurugram: data protection compliance for companies</a> · <a class="more" href="/dpdp-website-checklist-founders">DPDP website checklist</a></p>
    <p><a class="more" href="/corporate-lawyer-gurgaon">Corporate lawyer in Gurgaon: company law and funding</a> · <a class="more" href="/fractional-general-counsel-gurugram">Fractional general counsel</a></p>
    <p><a class="more" href="/debt-recovery-lawyer-gurgaon">Debt recovery lawyer in Gurgaon: routes to recover loans and unpaid dues</a></p>
    <p><a class="more" href="/nbfc-fintech-lawyer-gurgaon">NBFC and fintech lawyer in Gurgaon: lending documents, RBI compliance and recovery</a></p>
    <p><a class="more" href="/business-registrations-licences-india">Starting up? Business registrations and licences: Udyam, GST, FSSAI, IEC and more</a></p>
    <p><a class="more" href="/india-legal-counsel-foreign-companies">Outside India? Recovery, compliance and licences for foreign companies and law firms</a></p>
    <p><a class="more" href="/physical-ai-robot-training-data-india-law">Physical AI and robot training data collected in India: what the law requires of buyers, collectors and hosts</a></p>
    <p><a class="more" href="/robotics-law-india-robot-makers">Robotics law in India: safety duties, liability, imports and contracts for robot makers and their customers</a></p>
    <p><a class="more" href="/reply-to-legal-notice-gurugram">Received a legal notice in Gurugram? How a reply works</a></p>
    <p><a class="more" href="/cheque-bounce-section-138-guide-businesses">Customer's cheque bounced? Section 138 deadlines and process</a></p>
    <p><a class="more" href="/hrera-advocate-gurugram">Builder delayed possession? RERA complaints before HRERA Gurugram</a></p>
    <p><a class="more" href="/company-registration-gurgaon">Company registration in Gurgaon: private limited, LLP and OPC</a> · <a class="more" href="/trademark-registration-gurgaon">Trademark registration in Gurgaon</a></p>
    <p><a class="more" href="/employment-labour-lawyer-gurgaon">Employment and labour lawyer in Gurgaon</a> · <a class="more" href="/contract-drafting-lawyer-gurgaon">Contract drafting and review</a></p>
    <p><a class="more" href="/posh-external-member-internal-committee">POSH training and compliance for employers: policy, Internal Committee, external member and annual report</a></p>
    <p><a class="more" href="/consumer-court-gurgaon-complaint">Consumer court in Gurgaon: filing a complaint online</a></p>
    <p><a class="more" href="/startup-lawyer-delhi">Based in Delhi? Startup lawyer for Delhi companies</a> · <a class="more" href="/startup-lawyer-noida">Based in Noida? Startup lawyer for Noida companies</a></p>
    <p><a class="more" href="/legal-retainer-outside-counsel-startups">Legal retainer: an outside legal team for companies without an in-house lawyer</a></p>
    </div></details>
    <p><a class="more" href="/startup-msme-help-desk">Startup &amp; MSME Help Desk: call {FIRM['phone']}</a></p>
  </div>
</section>

<section class="band guides-band" id="guides" aria-labelledby="gd">
  <div class="wrap">
    <h2 id="gd">Guides for founders</h2>
    <p class="sub">Plain-English notes on the legal questions Indian startups ask most. General information only.</p>
    {guide_folds("fold gcat", cards=True)}
    <p><a class="more" href="/{GUIDES_HUB}">All guides on one page, by topic</a></p>
  </div>
</section>

<section class="band alt" id="reviews" aria-labelledby="rv">
  <div class="wrap">
    <h2 id="rv">Reviews on Google</h2>
    <p class="sub">Posted by reviewers on the Millennium Chambers Google profile and reproduced as written.</p>
    <ul class="quotes">{reviews}</ul>
    <p><a class="more" href="{REVIEWS_URL}" rel="noopener">Read all reviews on Google</a></p>
  </div>
</section>

<section class="band" aria-labelledby="brief">
  <div class="wrap two">
    <div>
      <h2 id="brief">Startup Legal Brief: the DPDP countdown</h2>
      <p class="date">29 October 2026</p>
      <details class="fold"><summary><h3>Read the note</h3></summary><div class="fold-body">
      <p>The Digital Personal Data Protection Rules, 2025 were notified on 13 November 2025 and are coming into force in phases. Rules on the Data Protection Board applied immediately. Rule 4 on the registration and obligations of Consent Managers applies from 13 November 2026. The core obligations (notice and consent, reasonable security safeguards, breach intimation, data retention, verifiable parental consent for children's data, data principal rights, Significant Data Fiduciary duties and cross-border transfers) apply from 13 May 2027.</p>
      <p>Points startups commonly review before May 2027: a map of what personal data is collected and why; consent notices in clear language; security safeguards and a breach-response plan; retention and deletion schedules; processes for handling access, correction and erasure requests; age-gating where children may use the product; and data-processing terms with vendors. Penalties under the DPDP Act can go up to Rs 250 crore for a failure to take reasonable security safeguards.</p>
      </div></details>
      <p class="note">This note is general information only and is not legal advice. <a href="/dpdp-act-compliance-startups-india">Read the full DPDP guide</a> · <a href="/startup-insights">Weekly Startup Insights</a></p>
    </div>
    <div>
      <h2>Explainers</h2>
      <ul class="videos">{vid_html}</ul>
    </div>
  </div>
</section>

<section class="band media-band" aria-labelledby="md">
  <div class="wrap two">
    <figure class="media-photo"><img src="/assets/img/et-legalworld-interview-2.webp" alt="Advocate Varun Bhutani in an interview with ET LegalWorld" loading="lazy" width="750" height="1000"></figure>
    <div>
      <h2 id="md">In the media</h2>
      <p>Advocate Varun Bhutani was interviewed on camera by <strong>ET LegalWorld</strong>, The Economic Times' platform for the legal community, on startup law and in-house legal practice.</p>
      <p>His column on the data protection law, <a href="{BNB_COLUMN}" rel="noopener">{BNB_TITLE}</a>, was published in <strong>Bar &amp; Bench</strong> on 21 December 2026.</p>
      <p>He has also been interviewed by <a href="https://superlawyer.in/when-courtroom-strategy-meets-startup-innovation-the-journey-of-a-legal-leader-varun-bhutani" rel="noopener">SuperLawyer</a>, featured by <a href="https://www.barandbench.com/law-firms/corporate/varun-bhutani-joins-yesmadam-as-head-of-legal" rel="noopener">Bar &amp; Bench</a>, <a href="https://hrtoday.in/varun-bhutani-appointed-as-head-of-legal-at-yesmadam/" rel="noopener">HR Today</a> and the <a href="https://www.linkedin.com/feed/update/urn:li:share:7434120848267104256/" rel="noopener">HR Association of India</a>, and has appeared on <a href="https://www.linkedin.com/posts/varun-bhutani-2862b3158_startuplaw-legalfundamentals-imsdiaopenday-ugcPost-7451224247168860161-v6Og" rel="noopener">Salaam Namaste 90.4 FM</a> and the <a href="https://www.youtube.com/watch?v=9z-4HXI7N98" rel="noopener">Creator IRL Podcast</a>, where he spoke on digital scams and how victims can recover money.</p>
      <p><a class="more" href="https://superlawyer.in/when-courtroom-strategy-meets-startup-innovation-the-journey-of-a-legal-leader-varun-bhutani" rel="noopener">Read the SuperLawyer interview</a></p>
      <p><a class="more" href="/varun-bhutani-articles-media">All articles, interviews and coverage</a></p>
      <p><a class="more" href="/varun-bhutani-advocate-gurugram#media-and-public-engagements">More photos and engagements</a></p>
    </div>
  </div>
</section>

<section class="band contact-band" aria-labelledby="ab">
  <div class="wrap two">
    <div>
      <h2 id="ab">About</h2>
      <p><strong>Varun Bhutani, Managing Advocate.</strong> LL.M. (Corporate Law), MUIT University, Noida (2020); BA LLB, Ramaiah College of Law, Bengaluru (2018). Nearly eight years in legal practice, most of them in-house with technology and consumer businesses, most recently as Head of Legal at YesMadam, and earlier with Zypp Electric, Ecom Express and OfBusiness/Oxyzo, after beginning in litigation practice before the Delhi High Court. Guest lecturer at law schools in the NCR.</p>
      <p><a class="more" href="/varun-bhutani-advocate-gurugram">Full profile of Advocate Varun Bhutani</a></p>
      <h3>Internships</h3>
      <p>We take a small number of recent law graduates (not current students) for internships focused on legal research and regulatory compliance for startups (no litigation work). To apply, email your CV and a short note on your areas of interest to <a href="mailto:{FIRM['internships']}?subject=Internship%20Application">{FIRM['internships']}</a> with the subject "Internship Application".</p>
    </div>
    <div id="contact">
      <h2>Contact</h2>
      <address class="contact">
        {FIRM['street']}, {FIRM['city']}, {FIRM['region']} {FIRM['pin']}<br>
        General enquiries: <a href="mailto:{FIRM['email']}">{FIRM['email']}</a><br>
        Partnerships &amp; collaborations: <a href="mailto:{FIRM['partner']}">{FIRM['partner']}</a><br>
        Internships: <a href="mailto:{FIRM['internships']}">{FIRM['internships']}</a><br>
        Billing &amp; invoices: <a href="mailto:{FIRM['invoice']}">{FIRM['invoice']}</a><br>
        Phone: <a href="tel:+919217648824">{FIRM['phone']}</a> · WhatsApp: <a href="{FIRM['wa']}">{FIRM['phone']}</a><br>
        <a href="{FIRM['linkedin_firm']}">LinkedIn: Millennium Chambers</a><br>
        <a href="{FIRM['youtube']}">YouTube: startup law explainers</a>
      </address>
      <p><button type="button" class="btn" onclick="mcHelp(true)">Ask a question</button></p>
      <iframe class="map" title="Map: Millennium Chambers, 325H Sector 38, Gurugram" src="https://www.google.com/maps?q=325H+Sector+38+Gurugram+Haryana+122001&amp;output=embed" width="100%" height="260" style="border:0;border-radius:8px" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      <p class="note">Under the rules of the Bar Council of India, advocates are not permitted to solicit work or advertise. This website is for general information only and does not constitute solicitation, advertisement or legal advice. By using it, you acknowledge that you are seeking information about Millennium Chambers of your own accord and that no advocate-client relationship is created by viewing this website or contacting us through it.</p>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="fq">
  <div class="wrap narrow">
    <h2 id="fq">Common questions</h2>
    {faq_html}
  </div>
</section>
"""
    page_date("", src=body)  # the home page has no content file, so its sitemap date follows its rendered text
    write("", page("", title, desc, body, "Home", schema_extra=[person_schema(), column_schema(), faq_schema,
                   {"@type": "WebSite", "@id": DOMAIN + "/#site", "url": DOMAIN + "/", "name": "Millennium Chambers",
                    "publisher": {"@id": DOMAIN + "/#firm"}, "inLanguage": "en-IN"}], crumbs=False))
    return title, desc

def build_extras(pages, titles):
    urls = [("", "1.0")] + [(s, "0.8" if (m.get("type") in ("article", "person") or s == GUIDES_HUB) else "0.5") for s, m in pages.items()]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for s, pr in urls:
        d = LASTMOD_NEW.get(s or "/", {}).get("date") or page_date(s, pages.get(s) if s else None)
        sm.append(f"  <url><loc>{DOMAIN}/{s}</loc><lastmod>{d}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    lines = ["# Millennium Chambers", "",
             "> Gurugram-based legal practice (325H, Sector 38, Cabin Number 4, Gurugram, Haryana 122001) advising Indian founders and growing "
             "companies on corporate, commercial and regulatory law, and acting as India-side counsel for foreign companies and law firms. Led by Advocate Varun Bhutani (Bar Council of Delhi, 2018). "
             "Website content is general information only, not legal advice or solicitation (Bar Council of India rules).", "",
             "## Facts", "",
             f"- Name: {FIRM['name']}",
             f"- Managing Advocate: Varun Bhutani, Bar Council of Delhi, Enrolment No. D/9450/2018 (December 2018)",
             f"- Office: {FIRM['street']}, {FIRM['city']} (Gurgaon), {FIRM['region']} {FIRM['pin']}, India",
             "- Works with clients in: Gurugram, New Delhi, Noida and across India, and with foreign companies and law firms on Indian matters",
             "- Practice: startup and corporate law, commercial contracts, DPDP Act and privacy, Labour Codes, debt recovery and cheque bounce, NBFC and fintech, trademarks, FSSAI, consumer disputes, HRERA and commercial leasing",
             "- Languages of this website: English, with some pages in Hindi",
             f"- Published work: [{BNB_TITLE}]({BNB_COLUMN}), Bar & Bench, 21 December 2026",
             "- The column has also been carried by: " + ", ".join(f"[{pub}]({u})" for pub, _, u in COLUMN_COVERAGE)]
    archived = news_archive()
    policies = ("disclaimer", "privacy-policy", "terms-of-use")
    def group(s, m):
        if s in policies: return "Optional"
        if s.startswith("startup-insights"): return "Startup Insights (dated issues)"
        if s in archived: return "Law in the News (earlier topics, not updated)"
        if s.startswith("law-in-the-news"): return "Law in the News (current topics)"
        if s.startswith("law-by-industry"): return "Law by Industry"
        if m.get("type") == "person" or s in ("varun-bhutani-articles-media", "startup-corporate-law-practice-areas-gurugram", "startup-msme-help-desk"): return "About the practice"
        if s == GUIDES_HUB: return "Guides"
        if guide_cat(s): return "Guides: " + guide_cat(s)
        return "Guides" if m.get("type") == "article" else "Practice pages"
    for head in ("About the practice", "Guides", *("Guides: " + n for n, _ in GUIDE_CATS), "Practice pages", "Law by Industry", "Startup Insights (dated issues)", "Law in the News (current topics)", "Law in the News (earlier topics, not updated)", "Optional"):
        items = [f"- [{titles[s]}]({DOMAIN}/{s}): {m['description']}" for s, m in pages.items() if group(s, m) == head]
        if items:
            lines += ["", f"## {head}", ""] + items
    lines += ["", "## Contact", "", f"- General enquiries: {FIRM['email']}", f"- Partnerships: {FIRM['partner']}", f"- Internships: {FIRM['internships']}", f"- Billing and invoices: {FIRM['invoice']}", f"- WhatsApp: {FIRM['phone']}"]
    open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(lines) + "\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    # contact card: opens the phone's "add contact" screen
    open(os.path.join(OUT, "varun-bhutani.vcf"), "w", newline="").write("\r\n".join([
        "BEGIN:VCARD", "VERSION:3.0", "N:Bhutani;Varun;;Adv.;", "FN:Adv. Varun Bhutani", f"ORG:{FIRM['name']}", "TITLE:Managing Advocate",
        "TEL;TYPE=CELL,VOICE,PREF:" + FIRM["phone"].replace(" ", ""), f"EMAIL;TYPE=WORK:{FIRM['email']}",
        f"ADR;TYPE=WORK:;;{FIRM['street'].replace(',', chr(92) + ',')};{FIRM['city']};{FIRM['region']};{FIRM['pin']};India",
        f"URL:{DOMAIN}/", "END:VCARD", ""]))
    open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w").write(INDEXNOW_KEY)
    json.dump(LASTMOD_NEW, open(LASTMOD_FILE, "w"), indent=1, sort_keys=True)
    # /home on the old Google Site -> redirect to /
    os.makedirs(os.path.join(OUT, "home"), exist_ok=True)
    open(os.path.join(OUT, "home", "index.html"), "w").write(
        f'<!doctype html><meta charset="utf-8"><title>Millennium Chambers</title><link rel="canonical" href="{DOMAIN}/">'
        f'<meta http-equiv="refresh" content="0; url={DOMAIN}/"><script>location.replace("/")</script><a href="/">Continue to Millennium Chambers</a>')
    nf = page("404", "Page not found | Millennium Chambers", "This page could not be found.",
              '<div class="wrap prose"><p>The page you were looking for has moved or does not exist. '
              'Try the <a href="/">home page</a>, our <a href="/startup-legal-guides-india">guides for founders</a> or '
              '<a href="/startup-insights">Startup Insights</a>.</p></div>', "Page not found", crumbs=False)
    nf = nf.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    # no address of its own: a canonical pointing at /404 sends Google to a page that does not exist
    nf = re.sub(r'<link rel="canonical"[^>]*>\n?|<meta property="og:url"[^>]*>\n?', "", nf)
    open(os.path.join(OUT, "404.html"), "w").write(rebase(nf))
    css = open(os.path.join(ROOT, "assets-src", "site.css")).read()
    open(os.path.join(OUT, "assets", "site.css"), "w").write(rebase(css) if BASE else css)
    if BASE:  # keep the preview out of Google
        for root, _, files in os.walk(OUT):
            for fn in files:
                if fn.endswith(".html"):
                    p = os.path.join(root, fn); h = open(p).read()
                    open(p, "w").write(h.replace('content="index, follow, max-image-preview:large"', 'content="noindex"'))

def main():
    pages = json.load(open(os.path.join(ROOT, "pages.json")))
    PAGES.update(pages)
    for item in os.listdir(OUT):
        if item in ("assets", "CNAME", "favicon.ico", "BingSiteAuth.xml", "lastmod.json") or item.startswith("google"):
            continue
        p = os.path.join(OUT, item)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    titles = {}
    for slug, meta in pages.items():
        titles[slug] = build_inner(slug, meta)
    build_home()
    build_extras(pages, titles)
    add_trailing_slashes(pages)
    print("built", len(pages) + 1, "pages")


def add_trailing_slashes(pages):
    """GitHub Pages serves /slug/ and 301-redirects /slug to it. Every canonical, sitemap entry,
    schema URL and internal link must point at the final /slug/ address, or Google reports the
    pages as 'Page with redirect'."""
    pat = re.compile(r'/(' + "|".join(map(re.escape, pages)) + r')(?=["\'<)#?\s])')
    for dirpath, _, files in os.walk(OUT):
        for f in files:
            if f.endswith((".html", ".xml", ".txt")):
                fp = os.path.join(dirpath, f)
                txt = open(fp).read()
                new = pat.sub(r'/\1/', txt)
                if new != txt:
                    open(fp, "w").write(new)

if __name__ == "__main__":
    main()
