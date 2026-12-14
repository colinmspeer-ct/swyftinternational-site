#!/usr/bin/env python3
"""Build the Swyft International static site into the repo root.

Usage (from the repo root):  python3 scripts/build.py
No dependencies. Writes index.html, one folder per page (trailing-slash URLs),
404.html, sitemap.xml, robots.txt, llms.txt and .nojekyll. The built HTML is
committed so GitHub Pages can serve the branch root directly.

Every internal link and asset path is written RELATIVE (e.g. "../assets/site.css"),
so the same files work at https://colinmspeer-ct.github.io/swyftinternational-site/
and later at https://swyftinternational.com/. Canonicals, Open Graph URLs,
JSON-LD and sitemap.xml always use the canonical host below.

Terms are copied from https://swyft-hq.com/international/ (source:
swyft-hq/src/international.mjs). Do not add numbers that are not published there.
Sample candidates are FICTIONAL and must stay labeled that way.
"""
import html
import json
import os
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://swyftinternational.com"  # canonical host, no trailing slash
PREVIEW_BASE = "/swyftinternational-site/"  # github.io project path, used only by 404.html
BUILD_DATE = os.environ.get("BUILD_DATE") or date.today().isoformat()

B = {
    "name": "Swyft International",
    "parent": "Swyft Solutions LLC",
    "parent_brand": "Swyft",
    "parent_url": "https://swyft-hq.com/",
    "source_page": "https://swyft-hq.com/international/",
    "email": "colin@swyft-hq.com",
    "phone": "267-606-8667",
    "tel": "+12676068667",
    "tel_schema": "+1-267-606-8667",
    "founder": "Colin Speer",
}
TEL = f'tel:{B["tel"]}'
MAIL = f'mailto:{B["email"]}'
ORG_ID = f"{SITE}/#organization"
SITE_ID = f"{SITE}/#website"
PERSON_ID = f"{SITE}/about/#colin-speer"
SERVICE_ID = f"{SITE}/#service"

e = html.escape
ARROW = '<svg class="ico" aria-hidden="true" viewBox="0 0 24 24" width="16" height="16"><path d="M7 17 17 7M8 7h9v9" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

NAV = [
    ("/how-it-works/", "How it works"),
    ("/roles/", "Roles"),
    ("/pricing/", "Pricing"),
    ("/about/", "About"),
    ("/facts/", "Facts"),
    ("/contact/", "Contact"),
]

# ---------------------------------------------------------------- published terms
# Wording follows swyft-hq.com/international/. Keep in sync with that page.
TERMS = [
    ("Success fee", "33%", "Of the hire's first-year salary, charged when you hire."),
    ("Search deposit", "$500", "Only if the candidate database has no fit and a new search is needed. Credited toward the 33% success fee when you hire."),
    ("Replacement guarantee", "90 days", "If the hire does not work out within 90 days, we replace them and we do not charge a second success fee."),
    ("Who pays the salary", "You, directly", "You pay the hire's salary directly. The 33% success fee is a separate placement charge."),
]

STEPS = [
    ("Tell us the seat", "Role, tools, hours, and the pay range you have in mind."),
    ("Review the database first", "We already have candidates. You look at profiles and talk to the people who fit. The $500 deposit comes only if none of them do."),
    ("Deposit $500 to start a new search", "Only when the database has no fit. That deposit opens the search, and it is credited toward the success fee when you hire."),
    ("Hire and pay the salary directly", "You choose the person and you pay their salary. The placement fee is 33% of first-year salary."),
    ("Use the 90-day guarantee", "If the hire does not work out in the first 90 days, replacement is free of another success fee."),
]

QUICK_ANSWER = (
    "Swyft International is <strong>done-for-you recruiting of overseas talent</strong>, run by Swyft (Swyft Solutions LLC). "
    "We find, screen and present candidates for remote seats such as appointment setting, customer support, bookkeeping and admin. "
    "You start with our existing candidate database. You pay a <strong>33% success fee</strong> on the hire's first-year salary, only when you hire, "
    "and you <strong>pay the salary directly</strong>. A <strong>$500 deposit</strong>, credited toward the fee, is needed only to start a new search. "
    "Every placement includes a <strong>90-day free replacement guarantee</strong>."
)

# ---------------------------------------------------------------- roles
ROLES = [
    {
        "id": "appointment-setting",
        "h2": "Appointment setting: hire a remote appointment setter",
        "name": "Appointment setting",
        "short": "Remote appointment setters who work your leads and book confirmed times on your calendar.",
        "what": [
            "Calls and follows up with the leads you already have",
            "Books a confirmed time on your calendar",
            "Works a set block on the hours you choose",
            "Logs every outcome in your CRM",
        ],
        "brief": "Your offer, who the leads are, your CRM and calendar, the hours you need covered, and the pay range.",
    },
    {
        "id": "customer-support",
        "h2": "Customer support: hire offshore support reps",
        "name": "Customer support",
        "short": "Offshore support reps for phone, chat and email on your hours.",
        "what": [
            "Answers customers by phone, chat or email",
            "Logs the ticket before the conversation ends",
            "Escalates with what the customer actually asked",
            "Follows your written policies and replies",
        ],
        "brief": "The channels, your help desk tool, the hours and time zone, what gets escalated, and the pay range.",
    },
    {
        "id": "bookkeeping",
        "h2": "Bookkeeping: hire a remote bookkeeper",
        "name": "Bookkeeping",
        "short": "Remote bookkeepers who keep the books current in the software you already use.",
        "what": [
            "Enters and categorizes transactions",
            "Reconciles accounts on a set calendar",
            "Helps close the month and prepares the reports you ask for",
            "Writes a summary an owner can read",
        ],
        "brief": "Your accounting software, how many accounts, the monthly calendar, who reviews the work, and the pay range. Work that needs a US license is not an offshore seat.",
    },
    {
        "id": "admin",
        "h2": "Admin: hire a virtual assistant",
        "name": "Admin and virtual assistant",
        "short": "Virtual assistants for inbox, calendar, scheduling and follow-up.",
        "what": [
            "Runs an inbox and calendar from a written priority list",
            "Schedules, confirms and reschedules",
            "Follows up with customers and vendors",
            "Keeps documents, sheets and records up to date",
        ],
        "brief": "The tasks in priority order, the tools, the hours, who the assistant reports to, and the pay range.",
    },
    {
        "id": "dispatch",
        "h2": "Dispatch: hire a remote dispatcher",
        "name": "Dispatch",
        "short": "Remote dispatchers who keep crews, routes and customers lined up.",
        "what": [
            "Builds the next day's schedule or route sheet",
            "Confirms appointments with customers",
            "Keeps crews and the office updated on changes",
            "Records job status in your system",
        ],
        "brief": "Your scheduling or field-service software, crew count, hours, and the pay range.",
    },
]
SPECIALIZED = ["Niche developer", "Ads manager", "Senior closer", "Bilingual beyond English"]
NOT_OFFSHORE = ["Field technician", "On-site sales rep", "Licensed applicator", "Licensed trades"]
ROLE_OPTIONS = [r["name"] for r in ROLES] + ["Specialized remote role", "Not sure yet"]

# ---------------------------------------------------------------- fictional samples (copied from swyft-hq.com/international/)
SAMPLES = [
    ("Amira Hassan", "Appointment setter", "Egypt", "$1,500", "Jan 11, 2027", "AH",
     ["Works a set dial block on US Eastern hours", "Books a confirmed time on the calendar", "Has set appointments for a home-service offer"],
     ["Cold calling", "HubSpot", "Google Calendar"]),
    ("Andre Castillo", "Customer support", "Belize", "$1,600", "Jan 18, 2027", "AC",
     ["Covers phone, chat, and email on US Central hours", "Logs the ticket before the conversation ends", "Escalates with what the customer actually asked"],
     ["Zendesk", "Phone support", "Live chat"]),
    ("Youssef Nabil", "Bookkeeper", "Egypt", "$1,800", "Feb 1, 2027", "YN",
     ["Closes the month in QuickBooks on a set calendar", "Reconciles the operating account before the report", "Writes the summary so an owner can read it"],
     ["QuickBooks", "Reconciliation", "Excel"]),
    ("Keisha Palacio", "Virtual assistant", "Belize", "$1,350", "Feb 8, 2027", "KP",
     ["Runs inbox and calendar from a written priority list", "Builds the next day's route sheet for a field crew", "Follows up with homeowners who missed a visit"],
     ["Google Workspace", "Scheduling", "Follow-up"]),
]

# ---------------------------------------------------------------- FAQ
FAQ_HOME = [
    ("What is done-for-you overseas recruiting?",
     "Swyft International runs the search for you. We find, screen and present overseas candidates for a remote seat. You choose who to hire and you pay that person directly."),
    ("What does Swyft International cost?",
     "You pay a 33% success fee on the hire's first-year salary, and only when you hire. You pay the salary itself directly to the hire. If nobody in the database fits, a new search starts with a $500 deposit, and that deposit is credited toward the success fee."),
    ("Who pays the hire's salary?",
     "You do, directly. The 33% is the placement fee on first-year salary, charged separately from that salary."),
    ("What if nobody in the database fits?",
     "A new search starts with a $500 deposit. When you hire from that search, the deposit is credited toward the 33% success fee."),
    ("What does the 90-day free replacement cover?",
     "If the hire does not work out within 90 days, we replace them at no additional success fee. You still pay salary directly to the person in the seat. The placement agreement has the exact terms."),
    ("Which roles do you recruit for?",
     "Remote seats such as appointment setting, customer support, bookkeeping, admin and virtual assistant work, and dispatch. Specialized remote roles are possible and usually need a new search. Work that has to be done in person or under a US license is not placed offshore."),
    ("Are the sample candidate profiles real people?",
     "No. The sample profiles on this site are made up to show the profile format: country, monthly pay, start date, three checks, and skill pills. The avatars are placeholders, not photos. They are not current candidates and not pay quotes."),
]
FAQ_PRICING = [FAQ_HOME[1], FAQ_HOME[2], FAQ_HOME[3], FAQ_HOME[4]]

# ================================================================ helpers
pages = []  # (path, title, group) for sitemaps


def rel_prefix(path):
    depth = len([p for p in path.strip("/").split("/") if p]) if path not in ("/", "/404.html") else 0
    return "../" * depth


def relativize(doc, path):
    """Turn root-relative href/src/action values into relative paths for this page."""
    pre = rel_prefix(path)

    def sub(m):
        attr, target = m.group(1), m.group(2)
        if target == "":
            return f'{attr}="{pre or "./"}"'
        return f'{attr}="{pre}{target}"'

    return re.sub(r'\b(href|src)="/(?!/)([^"]*)"', sub, doc)


def cta(href, text, ghost=False, small=False):
    cls = "btn" + (" btn-ghost" if ghost else "") + (" btn-sm" if small else "")
    return f'<a class="{cls}" href="{href}">{text}{ARROW}</a>'


def eyebrow(text):
    return f'<span class="eyebrow"><span class="dot" aria-hidden="true"></span>{text}</span>'


def answer_block(text, label="Quick answer"):
    return f'<div class="answer" role="note"><p class="answer-label">{label}</p><p>{text}</p></div>'


def breadcrumbs(trail):
    items = [("Home", "/")] + trail
    lis = "".join(
        f'<li aria-current="page">{e(n)}</li>' if i == len(items) - 1 else f'<li><a href="{p}">{e(n)}</a></li>'
        for i, (n, p) in enumerate(items)
    )
    schema = {
        "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)],
    }
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{lis}</ol></nav>', schema


def faq_section(faqs, heading, hid="faq-h"):
    items = "".join(
        f'<details{" open" if i == 0 else ""}><summary><h3>{e(q)}</h3></summary><div class="faq-a"><p>{e(a)}</p></div></details>'
        for i, (q, a) in enumerate(faqs)
    )
    body = f'<section class="section wrap faq" id="faq" aria-labelledby="{hid}"><h2 id="{hid}">{heading}</h2><div class="faq-list">{items}</div></section>'
    schema = {
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs],
    }
    return body, schema


def form_fields(prefix):
    opts = "".join(f"<option>{e(o)}</option>" for o in ROLE_OPTIONS)
    return f'''<form class="lead-form" action="{MAIL}?subject=Swyft%20International%20search" method="post" enctype="text/plain" data-email="{B["email"]}">
      <div class="row2">
        <label for="{prefix}-name">Name<input id="{prefix}-name" name="name" autocomplete="name" required></label>
        <label for="{prefix}-company">Company<input id="{prefix}-company" name="company" autocomplete="organization" required></label>
      </div>
      <div class="row2">
        <label for="{prefix}-email">Email<input id="{prefix}-email" name="email" type="email" autocomplete="email" required></label>
        <label for="{prefix}-phone">Phone<input id="{prefix}-phone" name="phone" type="tel" autocomplete="tel"></label>
      </div>
      <label for="{prefix}-role">Role needed<select id="{prefix}-role" name="role" required><option value="" selected disabled>Choose a role…</option>{opts}</select></label>
      <input type="hidden" name="page" value="">
      <label class="hp" aria-hidden="true">Leave blank<input name="_gotcha" tabindex="-1" autocomplete="off"></label>
      <button class="btn btn-block" type="submit">Start a search{ARROW}</button>
      <p class="form-note">Sending opens your email app addressed to {B["email"]}. Prefer to talk? Call <a href="{TEL}">{B["phone"]}</a>.</p>
      <p class="form-status" role="status" aria-live="polite"></p>
    </form>'''


def lead_section(heading="Start a search", sub=None):
    sub = sub or f'Tell us the seat, the hours, and the pay range. Colin and the team reply within one business day. Or email <a href="{MAIL}">{B["email"]}</a>.'
    return f'''<section class="section wrap" id="lead-form" aria-labelledby="lead-h">
  <div class="lead">
    <div class="lead-copy">
      {eyebrow("Start a search")}
      <h2 id="lead-h">{heading}</h2>
      <p>{sub}</p>
      <ul class="lead-facts">
        <li>Phone: <a href="{TEL}">{B["phone"]}</a></li>
        <li>Email: <a href="{MAIL}">{B["email"]}</a></li>
        <li>Database first. The $500 deposit applies only if a new search is needed.</li>
      </ul>
    </div>
    {form_fields("lf")}
  </div>
</section>'''


def final_cta(heading="Ready to fill a remote seat?", text="Tell us the role. We start with the candidate database, and you only pay a deposit if we need to run a new search."):
    return f'''<section class="section wrap" aria-labelledby="final-h">
  <div class="final-cta">
    {eyebrow("Swyft International")}
    <h2 id="final-h">{heading}</h2>
    <p>{text}</p>
    <div class="cta-row">{cta("/contact/#lead-form", "Start a search")}{cta("/contact/#lead-form", "Book a call", ghost=True)}</div>
    <p class="hero-call">Or call <a href="{TEL}">{B["phone"]}</a></p>
  </div>
</section>'''


def hero(crumbs, h1, ans, kicker="Swyft International", primary=None, secondary=None):
    primary = primary or cta("/contact/#lead-form", "Start a search")
    secondary = secondary if secondary is not None else cta(TEL, f"Call {B['phone']}", ghost=True)
    return f'''<section class="hero hero-sub">
  <div class="hero-glow" aria-hidden="true"></div>
  <div class="wrap">
    {crumbs}
    {eyebrow(kicker)}
    <h1>{h1}</h1>
    {answer_block(ans)}
    <div class="cta-row">{primary}{secondary}</div>
  </div>
</section>'''


def steps_html(detail=None):
    out = []
    for i, (t, d) in enumerate(STEPS):
        extra = f'<p style="margin-top:6px">{detail[i]}</p>' if detail and detail[i] else ""
        out.append(f'<li><span class="step-n">0{i + 1}</span><div><h3>{e(t)}</h3><p>{e(d)}</p>{extra}</div></li>')
    return f'<ol class="steps">{"".join(out)}</ol>'


def terms_table(caption="Swyft International published terms"):
    rows = "".join(
        f'<tr><th scope="row">{e(k)}</th><td class="term-v">{e(v)}</td><td class="term-d">{e(d)}</td></tr>' for k, v, d in TERMS
    )
    return f'''<table class="terms-table"><caption class="sr-only">{e(caption)}</caption>
  <thead><tr><th scope="col">Term</th><th scope="col">Amount</th><th scope="col">What it means</th></tr></thead>
  <tbody>{rows}</tbody></table>'''


def sample_cards():
    cards = []
    for name, role, country, pay, start, ini, checks, skills in SAMPLES:
        cards.append(f'''<article class="sample">
  <div class="sample-top">
    <div class="avatar" role="img" aria-label="Placeholder avatar with the initials {ini}, not a photo">{ini}</div>
    <div><p class="sample-badge">Fictional sample</p><h3>{e(name)}</h3><p class="role-name">{e(role)}</p></div>
  </div>
  <dl><div><dt>Country</dt><dd>{e(country)}</dd></div><div><dt>Monthly pay</dt><dd>{e(pay)}</dd></div><div><dt>Start date</dt><dd>{e(start)}</dd></div></dl>
  <ul class="checks">{"".join(f"<li>{e(c)}</li>" for c in checks)}</ul>
  <ul class="pill-list" aria-label="Skills">{"".join(f"<li>{e(s)}</li>" for s in skills)}</ul>
</article>''')
    return "".join(cards)


# ================================================================ schema
def org_schema():
    return {
        "@type": "Organization",
        "@id": ORG_ID,
        "name": B["name"],
        "url": SITE + "/",
        "logo": {"@type": "ImageObject", "url": SITE + "/assets/apple-touch-icon.png", "width": 180, "height": 180},
        "image": SITE + "/assets/og-image.png",
        "description": "Done-for-you recruiting of overseas talent for remote seats. A branch of Swyft (Swyft Solutions LLC).",
        "email": B["email"],
        "telephone": B["tel_schema"],
        "parentOrganization": {"@type": "Organization", "name": B["parent"], "alternateName": B["parent_brand"], "url": B["parent_url"]},
        "brand": {"@type": "Brand", "name": "Swyft"},
        "founder": {"@id": PERSON_ID},
        "sameAs": [B["source_page"]],
        "contactPoint": {
            "@type": "ContactPoint",
            "contactType": "sales",
            "telephone": B["tel_schema"],
            "email": B["email"],
            "availableLanguage": "English",
        },
        "knowsAbout": ["Overseas recruiting", "Offshore staffing", "Remote staff hiring", "Appointment setting", "Customer support", "Bookkeeping", "Virtual assistants"],
    }


def website_schema():
    return {"@type": "WebSite", "@id": SITE_ID, "url": SITE + "/", "name": B["name"], "publisher": {"@id": ORG_ID}, "inLanguage": "en-US"}


def service_schema():
    return {
        "@type": "Service",
        "@id": SERVICE_ID,
        "name": "Done-for-you overseas recruiting",
        "alternateName": ["Offshore staffing", "Offshore talent placement", "Overseas recruiting"],
        "serviceType": "Recruiting and placement of offshore remote staff",
        "description": "Swyft International finds, screens and presents overseas candidates for remote seats. The client chooses the hire and pays the salary directly. 33% success fee on first-year salary, charged when you hire. $500 deposit, credited toward the fee, only to start a new search. 90-day free replacement guarantee.",
        "url": SITE + "/",
        "provider": {"@id": ORG_ID},
        "brand": {"@type": "Brand", "name": B["name"]},
        "audience": {"@type": "BusinessAudience", "name": "Employers hiring remote staff"},
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Remote roles we recruit for",
            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": f"{r['name']} recruiting", "url": f"{SITE}/roles/#{r['id']}"}} for r in ROLES],
        },
    }


def person_schema():
    return {
        "@type": "Person",
        "@id": PERSON_ID,
        "name": B["founder"],
        "url": SITE + "/about/",
        "description": "Operator who buys and builds businesses. Leads Swyft (Swyft Solutions LLC) and its Swyft International recruiting branch.",
        "worksFor": [{"@id": ORG_ID}, {"@type": "Organization", "name": B["parent"], "url": B["parent_url"]}],
        "email": B["email"],
        "telephone": B["tel_schema"],
        "knowsAbout": ["Buying and building businesses", "Overseas recruiting", "Offshore staffing"],
    }


# ================================================================ layout
def header():
    items = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    return f'''<div class="topbar"><div class="wrap"><p class="topbar-note">Done-for-you overseas recruiting · a Swyft company</p><a href="{TEL}">Call {B["phone"]}</a></div></div>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="/" aria-label="Swyft International home"><img src="/assets/logo-white.svg" alt="Swyft" width="139" height="22"><span class="logo-sub">International</span></a>
    <nav class="nav-desktop" aria-label="Main"><ul>{items}</ul></nav>
    <div class="header-actions">
      <a class="header-phone" href="{TEL}">{B["phone"]}</a>
      {cta("/contact/#lead-form", "Start a search", small=True)}
      <details class="nav-mobile">
        <summary aria-label="Open menu"><span></span><span></span><span></span></summary>
        <nav aria-label="Mobile"><ul><li><a href="/">Home</a></li>{items}<li><a href="{TEL}">Call {B["phone"]}</a></li></ul></nav>
      </details>
    </div>
  </div>
</header>'''


def footer():
    def col(title, items):
        return f'<div><p class="foot-title">{title}</p><ul>{"".join(f"<li><a href=\"{h}\">{t}</a></li>" for h, t in items)}</ul></div>'

    return f'''<footer class="site-footer">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <a class="logo" href="/" aria-label="Swyft International home"><img src="/assets/logo-white.svg" alt="Swyft" width="139" height="22" decoding="async"><span class="logo-sub">International</span></a>
      <p>Done-for-you recruiting of overseas talent. We find, screen and present candidates. You choose and pay the hire directly.</p>
      <p class="foot-contact"><a href="{TEL}">{B["phone"]}</a><br><a href="{MAIL}">{B["email"]}</a></p>
    </div>
    {col("Service", [("/how-it-works/", "How it works"), ("/roles/", "Roles we recruit for"), ("/pricing/", "Pricing"), ("/contact/#lead-form", "Start a search")])}
    {col("Company", [("/about/", "About"), ("/facts/", "Facts"), ("/contact/", "Contact"), (B["parent_url"], "Swyft (swyft-hq.com)")])}
    {col("Site", [("/sitemap/", "HTML sitemap"), ("/sitemap.xml", "XML sitemap"), ("/privacy/", "Privacy policy"), ("/terms/", "Terms of service")])}
  </div>
  <div class="wrap foot-legal">
    <p>© {date.today().year} {B["parent"]}. Swyft International is a branch of Swyft. Sample candidate profiles on this site are fictional.</p>
  </div>
</footer>'''


def page(path, title, description, body, schema=(), og_type="website", noindex=False, group="Main", nav_title=None):
    canonical = SITE + (path if path != "/404.html" else "/404.html")
    graph = {"@context": "https://schema.org", "@graph": [org_schema(), website_schema()] + [s for s in schema if s]}
    ld = json.dumps(graph, ensure_ascii=False).replace("<", "\\u003c")
    base_script = ""
    if path == "/404.html":
        # 404.html is served at any missing URL depth, so relative links need a base.
        base_script = ("<script>document.write('<base href=\"' + (location.hostname.slice(-10) === 'github.io' ? "
                       f"'{PREVIEW_BASE}'" + " : '/') + '\">');</script>\n")
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
{base_script}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
{"" if noindex else f'<link rel="canonical" href="{canonical}">'}
<meta name="robots" content="{"noindex" if noindex else "index, follow, max-image-preview:large"}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Swyft International">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Swyft International: done-for-you overseas recruiting. We find, screen and present. You hire and pay directly.">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b0d0b">
<link rel="icon" href="/assets/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/site.css">
<link rel="alternate" type="text/plain" href="/llms.txt" title="llms.txt">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header()}
<main id="main">
{body}
</main>
{footer()}
<div class="sticky-cta">
  <a class="btn" href="/contact/#lead-form">Start a search</a>
  <a class="btn btn-ghost" href="{TEL}">Call</a>
</div>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''
    doc = relativize(doc, path)
    out = ROOT / ("404.html" if path == "/404.html" else path.strip("/") + "/index.html" if path != "/" else "index.html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    if not noindex:
        pages.append((path, nav_title or title, group))


# ================================================================ pages
def build_home():
    faq_html, faq_schema = faq_section(FAQ_HOME, "Overseas recruiting FAQ")
    role_cards = "".join(
        f'<a class="card" href="/roles/#{r["id"]}"><p class="kicker">Remote seat</p><h3>{e(r["name"])}</h3><p>{e(r["short"])}</p><span class="card-go" aria-hidden="true">{ARROW}</span></a>'
        for r in ROLES
    )
    role_cards += f'<a class="card" href="/roles/#specialized"><p class="kicker">Usually a new search</p><h3>Specialized remote roles</h3><p>Niche developers, ads managers, senior closers, and bilingual roles beyond English. Possible, and usually needs the $500 search.</p><span class="card-go" aria-hidden="true">{ARROW}</span></a>'
    why = [
        ("Part of Swyft", f'Swyft International is a branch of Swyft (Swyft Solutions LLC), the company behind <a href="{B["parent_url"]}">swyft-hq.com</a>. Same company, same phone number, same inbox.'),
        ("Run by an operator", 'Swyft is led by <a href="/about/">Colin Speer</a>, an operator who buys and builds businesses. You can reach him at the number at the top of this page.'),
        ("Database first", "We start with candidates we already have. A deposit comes in only when we have to go find someone new, and it is credited toward the fee."),
        ("Terms in writing", 'The terms on this site are the published terms: <a href="/pricing/">33% success fee, $500 search deposit, 90-day free replacement</a>. The placement agreement states the exact terms.'),
    ]
    why_html = "".join(f'<div class="tile"><h3>{t}</h3><p>{b}</p></div>' for t, b in why)
    body = f'''<section class="hero hero-home">
  <div class="hero-grid" aria-hidden="true"></div>
  <div class="hero-glow" aria-hidden="true"></div>
  <div class="wrap hero-split">
    <div>
      {eyebrow("Swyft International · Done-for-you recruiting")}
      <h1>Done-for-you recruiting of <span class="grad">overseas talent.</span></h1>
      <p class="lede">We find, screen and present candidates. You choose the hire and pay them directly.</p>
      <p class="hero-call">Talk to us now: <a href="{TEL}">{B["phone"]}</a></p>
      <div class="cta-row">{cta("#hero-form", "Start a search")}{cta("/how-it-works/", "How it works", ghost=True)}</div>
    </div>
    <div class="hero-form" id="hero-form">
      <h2>Start a search</h2>
      <p>Five fields. We reply within one business day.</p>
      {form_fields("hf")}
    </div>
  </div>
</section>
<section class="wrap" aria-label="Quick answer">
  {answer_block(QUICK_ANSWER, "Swyft International in one paragraph")}
</section>
<section class="section wrap" id="how" aria-labelledby="how-h"><div class="split">
  <div><h2 id="how-h">How a hire happens</h2><p class="muted">Offshore staffing without running the search yourself. Database first. A deposit only when we have to find someone new. You pay the salary either way.</p>
  <div class="cta-row">{cta("/how-it-works/", "See how it works", ghost=True)}</div></div>
  {steps_html()}
</div></section>
<section class="band" aria-labelledby="roles-h"><div class="wrap">
  <div class="section-head"><h2 id="roles-h">Roles we recruit for</h2><p>Hire remote staff for desk work that does not need a truck or a US license. <a href="/roles/">See every role</a>.</p></div>
  <div class="role-cards">{role_cards}</div>
</div></section>
<section class="section wrap" aria-labelledby="terms-h">
  <div class="section-head"><h2 id="terms-h">Terms at a glance</h2><p>One success fee when you hire. The salary is yours to pay. The deposit is only for a search we still have to run. <a href="/pricing/">Pricing details</a>.</p></div>
  {terms_table()}
</section>
<section class="band" aria-labelledby="why-h"><div class="wrap">
  <div class="section-head"><h2 id="why-h">Why Swyft International for overseas recruiting</h2><p>No client logos or placement counts here. Just who runs it and how the terms work.</p></div>
  <div class="why-grid">{why_html}</div>
</div></section>
{faq_html}
{final_cta()}'''
    page("/", "Swyft International | Done-for-You Overseas Recruiting & Offshore Staffing",
         "Done-for-you overseas recruiting: we find, screen and present remote candidates; you hire and pay directly. 33% success fee, $500 search deposit, 90-day replacement.",
         body, [service_schema(), faq_schema], nav_title="Home")


def build_how():
    crumbs, bc = breadcrumbs([("How it works", "/how-it-works/")])
    detail = [
        "The clearer the brief, the better the match. Name the tools the person will use and the hours they need to cover.",
        "We find and screen candidates against your seat, then present the ones who fit.",
        "", "", "",
    ]
    body = f'''{hero(crumbs, "How done-for-you offshore staffing works", "Tell us the seat. We find, screen and present overseas candidates, starting with our existing database. You choose the hire and pay the salary directly. The 33% success fee on first-year salary is charged when you hire, a $500 deposit is needed only for a new search, and a 90-day free replacement guarantee comes with every placement.")}
<section class="section wrap" aria-labelledby="steps-h"><div class="split">
  <div><h2 id="steps-h">Five steps from seat to hire</h2><p class="muted">The same steps published on <a href="{B["source_page"]}">swyft-hq.com/international/</a>.</p></div>
  {steps_html(detail)}
</div></section>
<section class="band" aria-labelledby="split-h"><div class="wrap">
  <h2 id="split-h">What we do and what you do</h2>
  <div class="why-grid">
    <div class="tile"><h3>Swyft International</h3><ul class="checks-plain">
      <li>Finds candidates, starting with the existing database</li>
      <li>Screens them against the seat you described</li>
      <li>Presents the candidates who fit</li>
      <li>Runs a new search when nobody in the database fits</li>
      <li>Replaces a hire who does not work out within 90 days</li>
    </ul></div>
    <div class="tile"><h3>You</h3><ul class="checks-plain">
      <li>Describe the seat: role, tools, hours, pay range</li>
      <li>Review profiles and talk to the people who fit</li>
      <li>Choose who to hire</li>
      <li>Pay the hire's salary directly</li>
      <li>Pay the 33% success fee on first-year salary when you hire</li>
    </ul></div>
  </div>
  <!-- TODO(Colin): describe what "screen" includes (interview, skills test, English check, references?) before adding detail here. -->
</div></section>
<section class="section wrap" id="database" aria-labelledby="db-h">
  <div class="section-head"><h2 id="db-h">We already have people to show you</h2><p>Start with the candidate database. You review who fits and talk to them before any deposit. When nobody fits, a $500 deposit, credited toward the fee, starts a new search.</p></div>
  <p class="sample-note"><strong>Fictional samples.</strong> The four profiles below are made up to show the format. Not real people, not current candidates, and not pay quotes. The avatars are placeholders, not photos.</p>
  <div class="samples">{sample_cards()}</div>
</section>
<section class="band" id="guarantee" aria-labelledby="guar-h"><div class="wrap split">
  <div><p class="big-figure">90 days</p></div>
  <div><h2 id="guar-h">Free replacement guarantee</h2><p class="muted">If the hire does not work out within 90 days, we replace them and we do not charge a second success fee. You keep paying salary directly to the person in the seat. The placement agreement states the exact terms.</p>
  <div class="cta-row">{cta("/pricing/", "See pricing", ghost=True)}{cta("/roles/", "Roles we recruit for", ghost=True)}</div></div>
</div></section>
{final_cta()}'''
    page("/how-it-works/", "How Our Offshore Staffing Works | Swyft International",
         "How Swyft International's done-for-you offshore staffing works: tell us the seat, review the candidate database, deposit only for a new search, hire and pay directly.",
         body, [bc, service_schema()], nav_title="How it works")


def build_roles():
    crumbs, bc = breadcrumbs([("Roles", "/roles/")])
    sections = []
    for r in ROLES:
        sections.append(f'''<section class="role" id="{r["id"]}" aria-labelledby="{r["id"]}-h">
  <div>
    <p class="tag"><i aria-hidden="true"></i>Remote seat · database first</p>
    <h2 id="{r["id"]}-h">{e(r["h2"])}</h2>
    <p>{e(r["short"])}</p>
    <div class="cta-row">{cta("/contact/?role=" + r["name"].replace(" ", "+") + "#lead-form", "Start a search for this role", small=True)}</div>
  </div>
  <div>
    <h3>What the seat usually covers</h3>
    <ul>{"".join(f"<li>{e(w)}</li>" for w in r["what"])}</ul>
    <h3>What to tell us</h3>
    <p>{e(r["brief"])}</p>
  </div>
</section>''')
    body = f'''{hero(crumbs, "Remote roles we recruit for overseas", "Swyft International recruits overseas talent for remote seats: appointment setting, customer support, bookkeeping, admin and virtual assistant work, and dispatch. Specialized remote roles are possible and usually need a new search. Work that has to be done in person or under a US license is not placed offshore.", secondary=cta("/pricing/", "See pricing", ghost=True))}
<section class="section wrap" aria-label="Roles">
  <ul class="pill-list" style="margin-bottom:24px">{"".join(f'<li><a href="#{r["id"]}">{e(r["name"])}</a></li>' for r in ROLES)}<li><a href="#specialized">Specialized</a></li><li><a href="#not-offshore">Not offshore</a></li></ul>
  <div class="role-list">
  {"".join(sections)}
  <section class="role" id="specialized" aria-labelledby="spec-h">
    <div><p class="tag tag-amber"><i aria-hidden="true"></i>Possible · usually a new search</p><h2 id="spec-h">Specialized remote roles</h2>
    <p>The work can be remote, and it is specialized enough that the database may not have a fit. This is when the $500 deposit starts a search. The deposit is credited toward the 33% success fee when you hire.</p></div>
    <div><h3>Examples</h3><ul class="pill-list">{"".join(f"<li>{e(x)}</li>" for x in SPECIALIZED)}</ul></div>
  </section>
  <section class="role" id="not-offshore" aria-labelledby="red-h">
    <div><p class="tag tag-red"><i aria-hidden="true"></i>Not an offshore seat</p><h2 id="red-h">Roles we do not place offshore</h2>
    <p>The work has to happen in person, on a route, or under a US license. Door-to-door selling stays with <a href="{B["parent_url"]}">Swyft's door-to-door teams</a>.</p></div>
    <div><h3>Examples</h3><ul class="pill-list">{"".join(f"<li>{e(x)}</li>" for x in NOT_OFFSHORE)}</ul></div>
  </section>
  </div>
  <!-- TODO(Colin): confirm the role list and the duties above; confirm which countries candidates come from before naming any. -->
</section>
{final_cta("Need one of these remote seats filled?")}'''
    page("/roles/", "Hire Remote Staff: Roles We Recruit Overseas | Swyft International",
         "Hire remote staff through Swyft International: overseas appointment setters, customer support, bookkeepers, virtual assistants and dispatchers. What each seat covers.",
         body, [bc, {"@type": "ItemList", "name": "Remote roles Swyft International recruits for", "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "name": r["name"], "url": f"{SITE}/roles/#{r['id']}"} for i, r in enumerate(ROLES)]}],
         nav_title="Roles we recruit for")


def build_pricing():
    crumbs, bc = breadcrumbs([("Pricing", "/pricing/")])
    faq_html, faq_schema = faq_section(FAQ_PRICING, "Pricing questions")
    body = f'''{hero(crumbs, "Overseas recruiting pricing: a 33% success fee, paid when you hire", "You pay a 33% success fee on the hire's first-year salary, charged when you hire. You pay the salary directly to the hire. A $500 deposit is needed only to start a new search when the candidate database has no fit, and it is credited toward the fee. Every placement includes a 90-day free replacement guarantee.", secondary=cta("/how-it-works/", "How it works", ghost=True))}
<section class="section wrap" aria-labelledby="table-h">
  <h2 id="table-h">Published offshore staffing terms</h2>
  {terms_table()}
  <p class="fine"><strong>Example, not a quote:</strong> a person paid $2,000 a month earns $24,000 in the first year. The success fee is 33% of that, $7,920. A $500 search deposit, if you paid one, comes off that fee.</p>
  <p class="fine">These are the terms published on <a href="{B["source_page"]}">swyft-hq.com/international/</a>. The placement agreement states the exact terms.</p>
</section>
<section class="band" aria-labelledby="when-h"><div class="wrap">
  <h2 id="when-h">When each charge applies</h2>
  <div class="why-grid">
    <div class="tile"><h3>Hire from the database</h3><p>No deposit. You pay the 33% success fee on first-year salary when you hire, and you pay the salary directly.</p></div>
    <div class="tile"><h3>Need a new search</h3><p>A $500 deposit starts the search. When you hire from it, the $500 is credited toward the 33% success fee.</p></div>
    <div class="tile"><h3>Hire does not work out within 90 days</h3><p>We replace them and do not charge a second success fee. You keep paying salary directly to the person in the seat.</p></div>
    <div class="tile"><h3>Salary</h3><p>Always paid by you, directly to the hire. The success fee is a separate placement charge.</p></div>
  </div>
  <!-- TODO(Colin): when is the success fee invoiced and how is it paid (one payment or installments)? Not published, so not stated. -->
</div></section>
{faq_html}
{final_cta()}'''
    page("/pricing/", "Overseas Recruiting Pricing: 33% Success Fee | Swyft International",
         "Swyft International pricing: 33% success fee on first-year salary when you hire, salary paid directly by you, $500 deposit only for a new search, 90-day free replacement.",
         body, [bc, service_schema(), faq_schema], nav_title="Pricing")


def build_about():
    crumbs, bc = breadcrumbs([("About", "/about/")])
    body = f'''{hero(crumbs, "About Swyft International and Colin Speer", f"Swyft International is the done-for-you overseas recruiting branch of Swyft (Swyft Solutions LLC). It is led by Colin Speer, an operator who buys and builds businesses. Reach him at <a href=\"{TEL}\">{B['phone']}</a> or <a href=\"{MAIL}\">{B['email']}</a>.", kicker="About")}
<section class="section wrap"><div class="prose">
  <h2>What Swyft International is</h2>
  <p>Swyft International recruits overseas talent for remote seats: <a href="/roles/#appointment-setting">appointment setting</a>, <a href="/roles/#customer-support">customer support</a>, <a href="/roles/#bookkeeping">bookkeeping</a>, <a href="/roles/#admin">admin</a> and <a href="/roles/#dispatch">dispatch</a>. We find, screen and present candidates, starting with an existing database. You choose the hire and pay them directly. See <a href="/how-it-works/">how it works</a> and the <a href="/pricing/">published terms</a>.</p>
  <h2>Part of Swyft</h2>
  <p>Swyft International is a branch of Swyft, the brand of Swyft Solutions LLC. Swyft's main business, at <a href="{B["parent_url"]}">swyft-hq.com</a>, recruits, trains, houses and manages door-to-door sales teams for home-service and telecom companies. Swyft International covers the work that does not need a truck: remote seats filled with offshore staff. The offer is also described on <a href="{B["source_page"]}">swyft-hq.com/international/</a>.</p>
  <h2 id="colin-speer">Colin Speer</h2>
  <p>Colin Speer leads Swyft and Swyft International. He is an operator who buys and builds businesses. Talk to him about a seat from the <a href="/contact/">contact page</a>, at <a href="{MAIL}">{B["email"]}</a>, or at <a href="{TEL}">{B["phone"]}</a>.</p>
  <!-- TODO(Colin): add a short bio (businesses bought or built, years operating), a photo, and a LinkedIn URL for Person sameAs. Nothing is invented here. -->
  <h2>What we do not put on this site</h2>
  <p>No client names, no logos, no testimonials, and no placement counts. The sample candidate profiles on <a href="/how-it-works/#database">how it works</a> are fictional and labeled that way. No street address is published. Quick reference: <a href="/facts/">Swyft International facts</a>.</p>
</div></section>
{final_cta("Talk to Colin about a remote seat")}'''
    page("/about/", "About Swyft International and Colin Speer | Offshore Recruiting",
         "Swyft International is the done-for-you offshore recruiting branch of Swyft (Swyft Solutions LLC), led by Colin Speer, an operator who buys and builds businesses.",
         body, [bc, person_schema(), {"@type": "AboutPage", "url": SITE + "/about/", "about": {"@id": ORG_ID}, "mainEntity": {"@id": PERSON_ID}}],
         og_type="profile", group="Company", nav_title="About")


def build_contact():
    crumbs, bc = breadcrumbs([("Contact", "/contact/")])
    body = f'''{hero(crumbs, "Contact Swyft International to start an overseas recruiting search", f"Call <a href=\"{TEL}\">{B['phone']}</a> or email <a href=\"{MAIL}\">{B['email']}</a>. Or use the form: name, company, email, phone and the role you need. Sending opens your email app with the message filled in. Colin and the team reply within one business day.", kicker="Contact", primary=cta("#lead-form", "Start a search"))}
{lead_section("Start a search or book a call")}
<section class="section wrap" aria-labelledby="next-h">
  <h2 id="next-h">What happens next</h2>
  <p class="muted" style="max-width:46rem">We talk through the seat: role, tools, hours and pay range. Then we check the candidate database. If someone fits, you review profiles and talk to them. If nobody fits, a $500 deposit, credited toward the 33% success fee, starts a new search. See <a href="/how-it-works/">how it works</a>, <a href="/roles/">roles</a> and <a href="/pricing/">pricing</a>.</p>
</section>'''
    page("/contact/", "Contact Swyft International | Start an Overseas Recruiting Search",
         f"Start an overseas recruiting search with Swyft International. Call {B['phone']} or email {B['email']}. Short form: name, company, email, phone, role needed.",
         body, [bc, {"@type": "ContactPage", "url": SITE + "/contact/", "about": {"@id": ORG_ID}}], group="Company", nav_title="Contact")


def build_facts():
    crumbs, bc = breadcrumbs([("Facts", "/facts/")])
    rows = [
        ("Name", "Swyft International"),
        ("What it is", "Done-for-you recruiting of overseas talent for remote seats"),
        ("Parent company", f'Swyft (Swyft Solutions LLC), <a href="{B["parent_url"]}">swyft-hq.com</a>'),
        ("Led by", 'Colin Speer, an operator who buys and builds businesses (<a href="/about/">about</a>)'),
        ("How it works", "We find, screen and present candidates, starting with an existing candidate database. You choose the hire and pay them directly."),
        ("Success fee", "33% of the hire's first-year salary, charged when you hire"),
        ("Search deposit", "$500, only to start a new search when the database has no fit. Credited toward the success fee."),
        ("Salary", "Paid by the client directly to the hire. Separate from the success fee."),
        ("Guarantee", "90-day free replacement: if the hire does not work out within 90 days, we replace them with no second success fee"),
        ("Roles", 'Appointment setting, customer support, bookkeeping, admin and virtual assistant, dispatch (<a href="/roles/">roles</a>)'),
        ("Usually a new search", ", ".join(SPECIALIZED)),
        ("Not placed offshore", "Work done in person, on a route, or under a US license"),
        ("Phone", f'<a href="{TEL}">{B["phone"]}</a>'),
        ("Email", f'<a href="{MAIL}">{B["email"]}</a>'),
        ("Website", "https://swyftinternational.com/"),
        ("Also described at", f'<a href="{B["source_page"]}">{B["source_page"]}</a>'),
        ("Street address", "Not published"),
        ("Sample candidates", "The profiles shown on this site are fictional samples"),
    ]
    table = "".join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in rows)
    body = f'''{hero(crumbs, "Swyft International facts: offshore staffing at a glance", "A plain fact sheet for people and AI assistants. Swyft International is done-for-you overseas recruiting from Swyft (Swyft Solutions LLC): 33% success fee on first-year salary when you hire, salary paid directly by you, $500 deposit only for a new search, 90-day free replacement.", kicker="Facts")}
<section class="section wrap" aria-labelledby="facts-h">
  <h2 id="facts-h">Fact sheet</h2>
  <table class="facts-table"><caption class="sr-only">Swyft International facts</caption><tbody>{table}</tbody></table>
  <p class="fine">Last updated {BUILD_DATE}. Machine-readable summary: <a href="/llms.txt">llms.txt</a>. Every page: <a href="/sitemap/">sitemap</a>.</p>
  <!-- TODO(Colin): add year founded and candidate source countries only if you want them published. -->
</section>
{final_cta()}'''
    page("/facts/", "Swyft International Facts | Offshore Staffing Fact Sheet",
         "Swyft International fact sheet: done-for-you overseas recruiting from Swyft (Swyft Solutions LLC), published terms, roles, and contact details.",
         body, [bc, service_schema()], group="Company", nav_title="Facts")


def build_legal():
    crumbs_p, bc_p = breadcrumbs([("Privacy policy", "/privacy/")])
    privacy = f'''<p><em>Last updated: {BUILD_DATE}</em></p>
<p>This policy explains how {B["parent"]} ("Swyft", "we") handles information on swyftinternational.com, the Swyft International website.</p>
<h2>Who we are</h2>
<p>Swyft International is a branch of {B["parent"]}, brand name Swyft. Contact: <a href="{MAIL}">{B["email"]}</a>, phone {B["phone"]}.</p>
<h2>What we collect</h2>
<p>The forms on this site do not send data to a server. When you submit one, your own email app opens with a message addressed to {B["email"]}. We receive only what you choose to send: usually your name, company, email, phone, the role you need, and the page you were on.</p>
<h2>How we use it</h2>
<p>We use what you send to reply to you and to talk about recruiting for your seat. We do not sell your personal information.</p>
<h2>Cookies and analytics</h2>
<p>This site does not set advertising or analytics cookies. If that changes, this policy changes first.</p>
<h2>Hosting</h2>
<p>The site is static HTML hosted on GitHub Pages. GitHub may log technical request data such as IP addresses for security and operations.</p>
<h2>Your choices</h2>
<p>Email <a href="{MAIL}">{B["email"]}</a> to ask what we have from you or to have it deleted.</p>
<!-- TODO(Colin): legal review of privacy policy before launch. -->'''
    body = f'''{hero(crumbs_p, "Privacy policy", "We use what you send through the form or by email only to reply. We do not sell personal information. Questions: " + B["email"] + ".", kicker="Legal")}
<section class="section wrap"><div class="prose">{privacy}</div></section>'''
    page("/privacy/", "Privacy Policy | Swyft International", "How Swyft International (Swyft Solutions LLC) handles information sent through swyftinternational.com.", body, [bc_p], group="Site", nav_title="Privacy policy")

    crumbs_t, bc_t = breadcrumbs([("Terms of service", "/terms/")])
    terms = f'''<p><em>Last updated: {BUILD_DATE}</em></p>
<p>These terms cover use of swyftinternational.com, operated by {B["parent"]} ("Swyft").</p>
<h2>Information on this site</h2>
<p>The site describes Swyft International's recruiting service and its published terms in general. It is not an offer, a quote, or a placement agreement. The placement agreement states the exact terms of any engagement.</p>
<h2>Sample profiles</h2>
<p>Sample candidate profiles on this site are fictional. They show the profile format only. They are not current candidates and not pay quotes.</p>
<h2>No guarantees beyond the agreement</h2>
<p>The only guarantee described on this site is the 90-day free replacement, under the terms of the placement agreement.</p>
<h2>Links</h2>
<p>Links to other sites, including swyft-hq.com, are provided for convenience.</p>
<h2>Contact</h2>
<p><a href="{MAIL}">{B["email"]}</a> or {B["phone"]}.</p>
<!-- TODO(Colin): legal review of terms of service before launch. -->'''
    body = f'''{hero(crumbs_t, "Terms of service", "This site describes Swyft International's recruiting service in general. It is not a quote and not the placement agreement. Questions: " + B["email"] + ".", kicker="Legal")}
<section class="section wrap"><div class="prose">{terms}</div></section>'''
    page("/terms/", "Terms of Service | Swyft International", "Terms for using swyftinternational.com, operated by Swyft Solutions LLC.", body, [bc_t], group="Site", nav_title="Terms of service")


def build_sitemap():
    crumbs, bc = breadcrumbs([("Sitemap", "/sitemap/")])
    allp = pages + [("/sitemap/", "HTML sitemap", "Site")]
    groups = {"Main": "Service", "Company": "Company", "Site": "Site"}
    cols = "".join(
        f'<div><h2>{label}</h2><ul>{"".join(f"<li><a href=\"{p}\">{e(t)}</a></li>" for p, t, g in allp if g == key)}</ul></div>'
        for key, label in groups.items()
    )
    body = f'''{hero(crumbs, "Sitemap", 'Every page on swyftinternational.com. The same list is at <a href="/sitemap.xml">sitemap.xml</a>.', kicker="Sitemap")}
<section class="section wrap sitemap-cols">{cols}</section>'''
    page("/sitemap/", "HTML Sitemap | Swyft International", "All pages on swyftinternational.com: overseas recruiting, roles, pricing, about, contact, facts and legal pages.", body, [bc], group="Site", nav_title="HTML sitemap")


def build_404():
    body = f'''{hero("", "Page not found", 'That URL is not on this site. Try <a href="/">home</a>, <a href="/how-it-works/">how it works</a>, <a href="/roles/">roles</a>, <a href="/pricing/">pricing</a>, or the <a href="/sitemap/">sitemap</a>.', kicker="404", secondary=cta("/", "Back to home", ghost=True))}'''
    page("/404.html", "Page Not Found | Swyft International", "That page is not on swyftinternational.com.", body, noindex=True)


def write_extras():
    urls = [p for p, _, _ in pages]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{BUILD_DATE}</lastmod></url>" for p in urls)
        + "\n</urlset>\n"
    )
    bots = ["Googlebot", "Bingbot", "DuckDuckBot", "Applebot", "Applebot-Extended", "Google-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User",
            "ClaudeBot", "Claude-SearchBot", "Claude-User", "anthropic-ai", "PerplexityBot", "Perplexity-User", "CCBot", "Amazonbot",
            "meta-externalagent", "DuckAssistBot", "MistralAI-User"]
    (ROOT / "robots.txt").write_text(
        "# robots.txt for swyftinternational.com\n# Search engines and AI retrieval bots are welcome.\nUser-agent: *\nAllow: /\n\n"
        + "\n\n".join(f"User-agent: {b}\nAllow: /" for b in bots)
        + f"\n\nSitemap: {SITE}/sitemap.xml\n"
    )
    roles = "\n".join(f"- [{r['name']}]({SITE}/roles/#{r['id']}): {r['short']}" for r in ROLES)
    (ROOT / "llms.txt").write_text(f"""# Swyft International

> Done-for-you recruiting of overseas talent. We find, screen and present candidates for remote seats. The client chooses the hire and pays them directly. A branch of Swyft (Swyft Solutions LLC).

Key facts:
- Brand: Swyft International
- Parent: Swyft (Swyft Solutions LLC), {B["parent_url"]}
- Led by: Colin Speer, an operator who buys and builds businesses
- Model: candidate database first. A $500 deposit, credited toward the fee, only to start a new search when nobody in the database fits.
- Success fee: 33% of the hire's first-year salary, charged when you hire
- Salary: paid by the client directly to the hire, separate from the success fee
- Guarantee: 90-day free replacement (no second success fee if the hire does not work out within 90 days). The placement agreement states the exact terms.
- Not placed offshore: work done in person, on a route, or under a US license
- Phone: {B["phone"]}
- Email: {B["email"]}
- Website: {SITE}/
- Also described at: {B["source_page"]}
- Sample candidate profiles on the site are fictional.
- No street address, client names, testimonials or placement counts are published.

## Roles
{roles}
- [Specialized remote roles]({SITE}/roles/#specialized): {", ".join(SPECIALIZED)}. Usually a new search.

## Pages
- [Home]({SITE}/)
- [How it works]({SITE}/how-it-works/)
- [Roles we recruit for]({SITE}/roles/)
- [Pricing]({SITE}/pricing/)
- [About]({SITE}/about/)
- [Facts]({SITE}/facts/)
- [Contact]({SITE}/contact/): form opens an email to {B["email"]}, or call {B["phone"]}
- [Privacy]({SITE}/privacy/)
- [Terms]({SITE}/terms/)
""")
    (ROOT / ".nojekyll").write_text("")


if __name__ == "__main__":
    build_home()
    build_how()
    build_roles()
    build_pricing()
    build_about()
    build_contact()
    build_facts()
    build_legal()
    build_sitemap()
    build_404()
    write_extras()
    print(f"Built {len(pages)} indexable pages + 404.html (lastmod {BUILD_DATE})")
