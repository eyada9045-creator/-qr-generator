#!/usr/bin/env python3
"""Builds the bilingual guides section of the QR Generator site.

Source of truth for the writing is .tools/guide_data/*.py. Each module exports
GUIDES, a list of dicts:

  slug        URL slug, shared by both languages
  gen         generator id on the home page (#gen-<id>), or None
  cat_en/ar   small category label used on the index cards
  card_en/ar  one-line summary for the index and the "read next" box
  cta_en/ar   button label pointing at the matching generator
  read        reading time in minutes
  qr          {text, text_ar, alt_en, alt_ar, cap_en, cap_ar}: the sample code
              printed near the top of the article, made by this site's engine
  images      optional extra images to render (same job format as make_qr.js)
  en / ar     {title, desc, lede, body, faq:[(question, answer), ...]}

Every English guide title and one FAQ answer carry the long-tail phrase that
people actually search for ("wifi qr code for guests", "qr code size for
print"), written as normal sentences rather than repeated keywords.

It writes easyqr/guides/<slug>.html, easyqr/ar/guides/<slug>.html, both index
pages, the sample QR images under easyqr/img/guides/ and the sitemap.

Run: python3 .tools/build_guides.py
"""
import importlib.util
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "easyqr"
DATA = ROOT / ".tools" / "guide_data"
sys.path.insert(0, str(ROOT))
from build_site import SITE_ORIGIN as BASE  # the site URL is defined once, there
PUBLISHED = "2026-11-25"
DATE_EN = "25 November 2026"
DATE_AR = "25 نوفمبر 2026"
COUNT = 15  # articles written by this script
TOTAL = 18  # articles linked from the indexes, counting the three later tools

# Guides whose pages are written by the newer tool builders (bulk QR, framed QR,
# printable card). They are listed on both indexes, numbered after the rest.
NEW_GUIDES = [
    {
        "slug": "bulk-qr-codes", "read": 3,
        "cat_en": "Bulk work", "cat_ar": "الدفعات",
        "card_en": "Print a sheet of codes from one list, and keep file names matched to rows.",
        "card_ar": "اطبع ورقة كاملة من الرموز من قائمة واحدة، وأبقِ أسماء الملفات مطابقة للصفوف.",
        "en": {"title": "Bulk QR codes: many codes, one sheet"},
        "ar": {"title": "باركود QR بالجملة: رموز كثيرة في ورقة واحدة"},
    },
    {
        "slug": "framed-qr-code", "read": 3,
        "cat_en": "Design", "cat_ar": "التصميم",
        "card_en": "Add a border or caption without eating the quiet zone the scanner needs.",
        "card_ar": "أضف إطارًا أو عبارة دون أن تلتهم منطقة الهدوء التي يحتاجها الماسح.",
        "en": {"title": "How to frame a QR code without breaking it"},
        "ar": {"title": "كيف تضيف إطارًا إلى رمز QR دون أن يتعطل"},
    },
    {
        "slug": "printable-qr-card", "read": 3,
        "cat_en": "Printing", "cat_ar": "الطباعة",
        "card_en": "Choose the paper, size and fold that survive a table and a pocket.",
        "card_ar": "اختر الورق والمقاس والثني الذي يصمد على الطاولة وفي الجيب.",
        "en": {"title": "Printable QR cards: paper, size and folding"},
        "ar": {"title": "بطاقات QR للطباعة: الورق والمقاس والثني"},
    },
]

ICON = ("<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' "
        "viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%230d9488'/%3E%3Cg "
        "fill='%23fff'%3E%3Crect x='6' y='6' width='8' height='8' rx='1.5'/%3E%3Crect x='18' "
        "y='6' width='8' height='8' rx='1.5'/%3E%3Crect x='6' y='18' width='8' height='8' "
        "rx='1.5'/%3E%3Crect x='18' y='18' width='4' height='4' rx='1'/%3E%3Crect x='24' y='24' "
        "width='2' height='2' rx='.5'/%3E%3C/g%3E%3C/svg%3E\">")

BRAND = """    <a class="brand" href="/" aria-label="{home}">
      <svg class="brand-mark" viewBox="0 0 32 32" aria-hidden="true" focusable="false">
        <rect width="32" height="32" rx="8" fill="#0d9488"/>
        <g fill="#fff"><rect x="6" y="6" width="8" height="8" rx="1.5"/><rect x="18" y="6" width="8" height="8" rx="1.5"/><rect x="6" y="18" width="8" height="8" rx="1.5"/><rect x="18" y="18" width="4" height="4" rx="1"/><rect x="24" y="24" width="2" height="2" rx=".5"/></g>
      </svg>
      <span class="brand-text">QR <span>Generator</span></span>
    </a>"""

NAV = {
    "en": [("Generators", "/#generators"), ("Guides", "/guides/"),
           ("About", "/about"), ("Contact", "/contact"), ("Privacy", "/privacy")],
    "ar": [("المولّدات", "/ar/#generators"), ("الأدلة", "/ar/guides/"),
           ("من نحن", "/ar/about"), ("اتصل بنا", "/ar/contact"), ("الخصوصية", "/ar/privacy")],
}

SITE = {
    "en": {
        "lang": "en", "dir": "ltr", "suffix": "QR Generator",
        "skip": "Skip to content", "menu": "Menu", "main": "Main",
        "home": "QR Generator home", "footer": "Free bilingual QR codes, made in your browser.",
        "footer_nav": "Footer", "cookie": "Cookie settings", "privacy": "Privacy",
        "terms": "Terms of Service",
        "other": "/ar/guides/{slug}", "other_label": "العربية", "other_lang": "ar",
        "other_aria": "Read this page in Arabic", "guides": "/guides/",
        "toc": "On this page", "faq": "Frequently asked questions",
        "by": "By the", "team": "QR Generator team", "published": "Published",
        "of": "of", "guide": "Guide", "read": "min read",
        "next": "Read next", "all": "All guides", "scan": "Scan a code to test it",
        "gen_fallback": ("Open the generators", "افتح المولّدات"),
    },
    "ar": {
        "lang": "ar", "dir": "rtl", "suffix": "مولّد رموز QR",
        "skip": "انتقل إلى المحتوى", "menu": "القائمة", "main": "التنقل الرئيسي",
        "home": "الصفحة الرئيسية لمولّد رموز QR",
        "footer": "رموز QR ثنائية اللغة، تُنشأ في متصفحك.",
        "footer_nav": "تذييل", "cookie": "إعدادات ملفات تعريف الارتباط", "privacy": "الخصوصية",
        "terms": "شروط الخدمة",
        "other": "/guides/{slug}", "other_label": "English", "other_lang": "en",
        "other_aria": "اقرأ هذه الصفحة بالإنجليزية", "guides": "/ar/guides/",
        "toc": "في هذه الصفحة", "faq": "أسئلة شائعة",
        "by": "بقلم", "team": "فريق QR Generator", "published": "نُشر في",
        "of": "من", "guide": "الدليل", "read": "دقائق قراءة",
        "next": "اقرأ بعدها", "all": "كل الأدلة", "scan": "امسح رمزًا لتجربته",
        "gen_fallback": ("Open the generators", "افتح المولّدات"),
    },
}


def load_guides():
    guides = []
    for path in sorted(DATA.glob("g*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        guides.extend(module.GUIDES)
    slugs = [g["slug"] for g in guides]
    if len(slugs) != len(set(slugs)):
        sys.exit("duplicate guide slug")
    return guides


def text_of(html):
    plain = re.sub(r"<[^>]+>", " ", html)
    plain = (plain.replace("&mdash;", " ").replace("&ndash;", " ").replace("&amp;", "&")
                  .replace("&nbsp;", " ").replace("&middot;", " "))
    return re.sub(r"\s+", " ", plain).strip()


def words(guide, lang):
    part = guide[lang]
    chunks = [part["lede"], part["body"]]
    for q, a in part["faq"]:
        chunks.extend([q, a])
    return len(text_of(" ".join(chunks)).split())


# Generator id -> its own page slug, so a guide can link straight at the tool.
GEN_PAGE = {
    "url": {"en": "url-qr-code-generator", "ar": "url-qr-code"},
    "text": {"en": "text-qr-code-generator", "ar": "text-qr-code"},
    "email": {"en": "email-qr-code-generator", "ar": "email-qr-code"},
    "phone": {"en": "phone-qr-code-generator", "ar": "phone-qr-code"},
    "sms": {"en": "sms-qr-code-generator", "ar": "sms-qr-code"},
    "whatsapp": {"en": "whatsapp-qr-code-generator", "ar": "whatsapp-qr-code"},
    "wifi": {"en": "wifi-qr-code-generator", "ar": "wifi-qr-code"},
    "vcard": {"en": "vcard-qr-code-generator", "ar": "vcard-qr-code"},
    "location": {"en": "google-maps-qr-code-generator", "ar": "google-maps-qr-code"},
    "event": {"en": "event-qr-code-generator", "ar": "event-qr-code"},
    "menu": {"en": "menu-qr-code-generator", "ar": "menu-qr-code"},
    "coupon": {"en": "coupon-qr-code-generator", "ar": "coupon-qr-code"},
    "social": {"en": "social-profile-qr-code-generator", "ar": "social-profile-qr-code"},
    "telegram": {"en": "telegram-qr-code-generator", "ar": "telegram-qr-code"},
    "review": {"en": "google-review-qr-code-generator", "ar": "google-review-qr-code"},
    "video": {"en": "video-qr-code-generator", "ar": "video-qr-code"},
    "app": {"en": "app-download-qr-code-generator", "ar": "app-download-qr-code"},
    "bitcoin": {"en": "bitcoin-qr-code-generator", "ar": "bitcoin-qr-code"},
    "paypal": {"en": "paypal-qr-code-generator", "ar": "paypal-qr-code"},
    "document": {"en": "pdf-file-qr-code-generator", "ar": "pdf-file-qr-code"},
}

# HowTo steps for the three guides that are genuinely step-by-step recipes.
HOWTO = {
    "wifi-qr-code-guests": {
        "en": [
            ("Find the exact network name", "Open the router settings and copy the SSID character by character, including capitals and spaces."),
            ("Choose the security type", "Most modern networks are WPA/WPA2/WPA3. Pick WEP only for old hardware, and No password for an open guest network."),
            ("Generate the code", "Type the network name and password into the WiFi generator and check the preview."),
            ("Print, test and place it", "Scan the printed card with two phones, then put it where guests already look: the table, the till or the door."),
        ],
        "ar": [
            ("احصل على اسم الشبكة بدقة", "افتح إعدادات الراوتر وانسخ اسم الشبكة حرفًا بحرف، بما فيه الأحرف الكبيرة والمسافات."),
            ("اختر نوع الحماية", "معظم الشبكات الحديثة WPA/WPA2/WPA3. اختر WEP للأجهزة القديمة فقط، وبدون كلمة مرور لشبكة ضيوف مفتوحة."),
            ("أنشئ الباركود", "أدخل اسم الشبكة وكلمة المرور في مولد الواي فاي ثم راجع المعاينة."),
            ("اطبع وجرّب وضع الكود", "امسح البطاقة المطبوعة بهاتفين، ثم ضعها حيث ينظر الضيوف: الطاولة أو الصندوق أو الباب."),
        ],
    },
    "whatsapp-qr-code": {
        "en": [
            ("Write your number in international form", "Digits only, starting with the country code, for example 971501234567."),
            ("Add an optional message", "A short greeting such as Hi! I would like to book a table saves the customer a step."),
            ("Generate and test the code", "Scan it yourself and confirm the chat opens with your number and the message ready to send."),
        ],
        "ar": [
            ("اكتب رقمك بالصيغة الدولية", "أرقام فقط تبدأ برمز الدولة، مثل 971501234567."),
            ("أضف رسالة اختيارية", "تحية قصيرة مثل «مرحبًا! أود حجز طاولة» توفر على العميل خطوة."),
            ("أنشئ الباركود وجرّبه", "امسحه بنفسك وتأكد من فتح المحادثة برقمك والرسالة جاهزة للإرسال."),
        ],
    },
    "restaurant-menu-qr-code": {
        "en": [
            ("Decide between a link and plain text", "A hosted PDF or web menu can be updated later; a text menu lives forever inside the code but cannot be edited."),
            ("Make or upload the menu", "Put the menu online first, then copy its public address. Check that it opens without a login."),
            ("Generate the code", "Paste the address into the menu generator, or type the dishes and prices for a text menu."),
            ("Print for the table and test it", "Print at least 3 cm wide on matte stock, then scan it from where a guest would sit."),
        ],
        "ar": [
            ("اختر بين الرابط والنص", "قائمة PDF أو صفحة ويب يمكن تحديثها لاحقًا، أما قائمة النص فتعيش داخل الكود ولا يمكن تعديلها."),
            ("جهّز القائمة", "انشر القائمة أولًا ثم انسخ رابطها العام، وتأكد من فتحها دون تسجيل دخول."),
            ("أنشئ الباركود", "الصق الرابط في مولد القائمة، أو اكتب الأطباق والأسعار لقائمة نصية."),
            ("اطبع للطاولة وجرّب", "اطبع بعرض 3 سم على الأقل على ورق مطفي، ثم امسحه من مكان جلوس الضيف."),
        ],
    },
}


def generator_page(gen, lang):
    slug = GEN_PAGE.get(gen, {}).get(lang)
    if not slug:
        return None
    return f"/{slug}" if lang == "en" else f"/ar/{slug}"


def rewrite_tool_links(html, lang):
    """Guides used to point at the home page with #gen-<id>. Every tool now has
    its own page, so those links are rewritten at build time, and the old
    ?lang=ar forms disappear with them."""
    def swap(match):
        gen = match.group(1)
        href = generator_page(gen, lang) or ("/#generators" if lang == "en" else "/ar/#generators")
        return f'href="{href}"'

    html = re.sub(r'href="/(?:\?lang=ar)?#gen-([a-z]+)"', swap, html)
    html = re.sub(r'href="/?\?lang=ar#([a-z-]+)"',
                  lambda m: f'href="/ar/#{m.group(1)}"', html)
    html = re.sub(r'href="\?lang=ar#([a-z-]+)"',
                  lambda m: f'href="/ar/#{m.group(1)}"', html)
    html = re.sub(r'href="/?\?lang=ar"', 'href="/ar/"', html)
    return html


def structured_data(lang, guide):
    """Article plus breadcrumbs, and HowTo for the recipe-style guides."""
    s = SITE[lang]
    slug = guide["slug"]
    canonical = f"{BASE}/guides/{slug}" if lang == "en" else f"{BASE}/ar/guides/{slug}"
    index_url = f"{BASE}/guides/" if lang == "en" else f"{BASE}/ar/guides/"
    part = guide[lang]
    graph = [
        {
            "@type": "Article",
            "headline": part["title"],
            "description": part["desc"],
            "inLanguage": s["lang"],
            "datePublished": PUBLISHED,
            "dateModified": PUBLISHED,
            "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
            "image": f"{BASE}/img/og-cover.png",
            "author": {"@type": "Organization", "name": "QR Generator", "url": f"{BASE}/about"},
            "publisher": {"@type": "Organization", "name": "QR Generator",
                          "logo": {"@type": "ImageObject", "url": f"{BASE}/img/og-cover.png"}},
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "QR Generator", "item": f"{BASE}{s['guides'].rsplit('/guides/', 1)[0]}/"},
                {"@type": "ListItem", "position": 2, "name": "Guides" if lang == "en" else "الأدلة", "item": index_url},
                {"@type": "ListItem", "position": 3, "name": part["title"], "item": canonical},
            ],
        },
    ]
    steps = HOWTO.get(slug, {}).get(lang)
    if steps:
        graph.append({
            "@type": "HowTo",
            "name": part["title"],
            "description": part["desc"],
            "inLanguage": s["lang"],
            "totalTime": "PT10M",
            "step": [{"@type": "HowToStep", "position": i + 1, "name": name, "text": text}
                     for i, (name, text) in enumerate(steps)],
        })
    return ('<script type="application/ld+json">' +
            json.dumps({"@context": "https://schema.org", "@graph": graph},
                       ensure_ascii=False, separators=(",", ":")) +
            "</script>")


def head(lang, title, desc, slug, structured=""):
    s = SITE[lang]
    canonical = f"{BASE}/guides/{slug}" if lang == "en" else f"{BASE}/ar/guides/{slug}"
    en_url = f"{BASE}/guides/{slug}"
    ar_url = f"{BASE}/ar/guides/{slug}"
    # The brand suffix is dropped when it would push the title past the 65
    # characters search results show in full.
    full = f"{title} - {s['suffix']}"
    title_tag = full if len(full) <= 65 else title
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_tag}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0f766e">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="ar" href="{ar_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="QR Generator">
<meta property="og:title" content="{title_tag}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/img/og-cover.png">
<meta property="og:image:alt" content="{title}">
<meta property="og:locale" content="{'ar_AE' if lang == 'ar' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if lang == 'ar' else 'ar_AE'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title_tag}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/img/og-cover.png">
<meta name="robots" content="index, follow">
{ICON}
<link rel="stylesheet" href="/css/styles.css?v=9">
{structured}"""


def header(lang, slug):
    s = SITE[lang]
    links = []
    for label, href in NAV[lang]:
        current = ' aria-current="page"' if href == s["guides"] else ""
        links.append(f'      <a href="{href}"{current}>{label}</a>')
    other = s["other"].format(slug=slug)
    return f"""<header class="site-header">
  <div class="wrap header-inner">
{BRAND.format(home=s['home'])}
    <button class="nav-toggle" id="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="{s['menu']}">
      <span class="nav-toggle-bars" aria-hidden="true"></span>
    </button>
    <nav class="site-nav" id="site-nav" aria-label="{s['main']}">
{chr(10).join(links)}
    </nav>
    <a class="lang-btn" href="{other}" hreflang="{s['other_lang']}" lang="{s['other_lang']}" data-lang-choice="{s['other_lang']}" aria-label="{s['other_aria']}">
      <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 3 2.5 15 0 18M12 3c-2.5 3-2.5 15 0 18"/></svg>
      <span>{s['other_label']}</span>
    </a>
  </div>
</header>"""


def footer(lang):
    s = SITE[lang]
    links = []
    for label, href in NAV[lang]:
        links.append(f'      <a href="{href}">{label}</a>')
    terms_href = "/ar/terms" if lang == "ar" else "/terms"
    links.append(f'      <a href="{terms_href}">{s["terms"]}</a>')
    links.append(f'      <a href="{"/ar/privacy" if lang == "ar" else "/privacy"}#cookies" data-cookie-settings>{s["cookie"]}</a>')
    return f"""<footer class="site-footer">
  <div class="wrap footer-inner">
    <p><strong>QR Generator</strong> &middot; {s['footer']}</p>
    <nav class="footer-nav" aria-label="{s['footer_nav']}">
{chr(10).join(links)}
    </nav>
  </div>
</footer>"""


def page(lang, title, desc, slug, body, extra_class="legal-page", structured=""):
    s = SITE[lang]
    html = f"""<!DOCTYPE html>
<html lang="{s['lang']}" dir="{s['dir']}">
<head>
{head(lang, title, desc, slug, structured)}
</head>
<body id="top">
<a class="skip-link" href="#main">{s['skip']}</a>

{header(lang, slug)}

<main id="main" class="wrap {extra_class}">
{body}
</main>

{footer(lang)}

<script src="/js/cookie.js"></script>
<script src="/js/article.js"></script>
</body>
</html>
"""
    return rewrite_tool_links(html, lang)


def toc(body, lang):
    items = re.findall(r'<h2 id="([^"]+)">(.+?)</h2>', body)
    rows = "\n".join(
        f'        <li><a href="#{anchor}">{text_of(text)}</a></li>' for anchor, text in items
    )
    return f"""    <nav class="guide-toc" aria-label="{SITE[lang]['toc']}">
      <p>{SITE[lang]['toc']}</p>
      <ol>
{rows}
      </ol>
    </nav>"""


def article(guide, lang, index, guides):
    s = SITE[lang]
    part = guide[lang]
    number = index + 1
    byline = (
        f'    <p class="guide-byline">'
        f'<span>{s["by"]} <a href="{"/ar/about" if lang == "ar" else "/about"}">{s["team"]}</a></span>'
        f'<span>{s["published"]} <time datetime="{PUBLISHED}">{DATE_EN if lang == "en" else DATE_AR}</time></span>'
        f'<span>{s["guide"]} {number} {s["of"]} {TOTAL}</span>'
        f'<span>{guide["read"]} {s["read"]}</span></p>'
    )
    qr = guide["qr"]
    caption = qr[f"cap_{lang}"]
    alt = qr[f"alt_{lang}"]
    figure = (
        f'    <figure class="guide-figure">\n'
        f'      <img src="/img/guides/{guide["slug"]}{"" if lang == "en" else "-ar"}.svg" '
        f'alt="{alt}" width="600" height="600" loading="lazy">\n'
        f'      <figcaption>{caption}</figcaption>\n'
        f'    </figure>'
    )

    faq = [f'    <h2 id="faq">{s["faq"]}</h2>']
    for question, answer in part["faq"]:
        faq.append(f'    <h3 class="guide-q">{question}</h3>')
        faq.append(f'    <p>{answer}</p>')

    gen = guide.get("gen")
    page_slug = GEN_PAGE.get(gen, {}).get(lang) if gen else None
    if page_slug:
        cta_href = f"/{page_slug}" if lang == "en" else f"/ar/{page_slug}"
    else:
        cta_href = "/#generators" if lang == "en" else "/ar/#generators"
    cta_label = guide.get(f"cta_{lang}") or s["gen_fallback"][0 if lang == "en" else 1]
    reader = "/#reader" if lang == "en" else "/ar/#reader"

    nxt = guides[(index + 1) % len(guides)]
    next_href = f"/guides/{nxt['slug']}" if lang == "en" else f"/ar/guides/{nxt['slug']}"
    next_text = nxt[f"card_{lang}"]
    next_title = nxt[lang]["title"]

    part = dict(part)
    part["body"] = rewrite_tool_links(part["body"], lang)

    body = f"""  <article class="legal-card guide-page">
    <p class="guide-crumb"><a href="/">QR Generator</a> / <a href="{s['guides']}">{'Guides' if lang == 'en' else 'الأدلة'}</a></p>
    <h1>{part['title']}</h1>
{byline}
    <p class="guide-lede">{part['lede']}</p>
    <p class="guide-inline-cta"><a href="{cta_href}">{cta_label}</a></p>
{figure}

{toc(part['body'], lang)}

{part['body'].strip()}

{chr(10).join(faq)}

    <div class="guide-cta">
      <a class="btn btn-primary" href="{cta_href}">{cta_label}</a>
      <a class="btn btn-ghost" href="{reader}">{s['scan']}</a>
    </div>

    <div class="guide-next">
      <p><strong>{s['next']}:</strong> <a href="{next_href}">{next_title}</a> &mdash; {next_text}</p>
    </div>
  </article>"""
    return page(lang, part["title"], part["desc"], guide["slug"], body,
                structured=structured_data(lang, guide))


def index_page(lang, guides):
    s = SITE[lang]
    guides = guides + NEW_GUIDES
    if lang == "en":
        title = "QR code guides: 18 practical how-to articles"
        desc = ("Eighteen step-by-step QR code guides: links, WiFi, menus, WhatsApp, contact "
                "cards, maps, events, files, payments, scanning, print sizes, batching and safety.")
        lede = ("Eighteen guides for people who need a code to work in the real world: on a table, "
                "on a wall, on a business card or a delivery van. Each one is a complete "
                "walk-through with a sample code, the mistakes that actually happen, and a link "
                "to the generator that makes it.")
        start = """    <h2 id="start">Where to start</h2>
    <p>If you have never made a code, read <a href="/guides/website-link-qr-code">the link guide</a> first. It takes ten minutes, and the habits it teaches &mdash; keep the text short, test on two phones, leave a white margin &mdash; apply to every other code on this list.</p>
    <p>If you already know what you want to put in a code, go straight to the matching guide, make the code, then check it with the <a href="/#reader">reader</a>. Every guide ends with the generator it belongs to, so you never have to hunt for it.</p>
    <p>Printing something? Read <a href="/guides/printed-qr-code-size-contrast-quiet-zone">size, contrast and quiet zone</a> before you send anything to a printer. It is the guide that saves the most reprints.</p>"""
        all_label = "Read the Arabic guides"
        all_href = "/ar/guides/"
    else:
        title = "أدلة رموز QR: ثمانية عشر دليلًا عمليًا"
        desc = ("ثمانية عشر دليلًا عمليًا لرموز QR: الروابط والواي فاي وقوائم المطاعم وواتساب "
                "وبطاقات التواصل والخرائط والفعاليات والملفات والمدفوعات والمسح والأحجام والدفعات.")
        lede = ("ثمانية عشر دليلًا لمن يحتاج أن يعمل الرمز في الواقع: على طاولة أو حائط أو بطاقة عمل "
                "أو سيارة توصيل. كل دليل شرح كامل مع رمز نموذجي، والأخطاء التي تحدث فعلًا، ورابط "
                "إلى المولّد الذي ينشئه.")
        start = """    <h2 id="start">من أين تبدأ</h2>
    <p>إذا لم تصنع رمزًا من قبل، فاقرأ <a href="/ar/guides/website-link-qr-code">دليل الروابط</a> أولًا. يستغرق عشر دقائق، والعادات التي يعلّمها &mdash; نص قصير، وتجربة على هاتفين، وهامش أبيض &mdash; تنطبق على كل رمز في هذه القائمة.</p>
    <p>وإذا كنت تعرف ما تريد وضعه في الرمز، فانتقل مباشرة إلى الدليل المناسب، ثم أنشئ الرمز وتحقق منه بـ<a href="/?lang=ar#reader">القارئ</a>. كل دليل ينتهي بالمولّد الخاص به، فلن تحتاج إلى البحث عنه.</p>
    <p>وإذا كنت ستطبع شيئًا، فاقرأ <a href="/ar/guides/printed-qr-code-size-contrast-quiet-zone">الحجم والتباين والهامش</a> قبل أن ترسل الملف إلى المطبعة. إنه الدليل الذي يوفر أكبر عدد من إعادات الطباعة.</p>"""
        all_label = "اقرأ الأدلة بالإنجليزية"
        all_href = "/guides/"

    cards = []
    for i, guide in enumerate(guides):
        href = f"/guides/{guide['slug']}" if lang == "en" else f"/ar/guides/{guide['slug']}"
        meta = (f'Guide {i+1} {s["of"]} {TOTAL} &middot; {guide["read"]} {s["read"]}'
                if lang == "en" else
                f'{s["guide"]} {i+1} {s["of"]} {TOTAL} &middot; {guide["read"]} {s["read"]}')
        cards.append(
            f'      <a class="guide-card" href="{href}">\n'
            f'        <span class="guide-tag">{guide[f"cat_{lang}"]}</span>\n'
            f'        <h3>{guide[lang]["title"]}</h3>\n'
            f'        <p>{guide[f"card_{lang}"]}</p>\n'
            f'        <p class="guide-index-meta">{meta}</p>\n'
            f'      </a>'
        )

    core = (f'    <h1>{title}</h1>\n'
            f'    <p class="guide-lede">{lede}</p>\n\n'
            f'    <div class="guide-grid">\n{chr(10).join(cards)}\n    </div>\n\n'
            f'{start}\n\n'
            f'    <div class="guide-cta">\n'
            f'      <a class="btn btn-primary" href="{"/#generators" if lang == "en" else "/ar/#generators"}">'
            f'{"Open the generators" if lang == "en" else "افتح المولّدات"}</a>\n'
            f'      <a class="btn btn-ghost" href="{all_href}">{all_label}</a>\n'
            f'    </div>')
    index_url = f"{BASE}/guides/" if lang == "en" else f"{BASE}/ar/guides/"
    home_url = f"{BASE}{s['guides'].rsplit('/guides/', 1)[0]}/"
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "QR Generator", "item": home_url},
        {"@type": "ListItem", "position": 2, "name": "Guides" if lang == "en" else "الأدلة",
         "item": index_url},
    ]}
    structured = ('<script type="application/ld+json">' +
                  json.dumps(ld, ensure_ascii=False, separators=(",", ":")) + "</script>")
    body = f'  <article class="legal-card guide-page">\n{core}\n  </article>'
    return page(lang, title, desc, "", body, structured=structured)


def write_asset_jobs(guides):
    jobs = []
    for guide in guides:
        qr = guide["qr"]
        jobs.append({
            "out": f'easyqr/img/guides/{guide["slug"]}.svg', "text": qr["text"], "px": 600,
            "fg": "#111827", "bg": "#ffffff",
        })
        jobs.append({
            "out": f'easyqr/img/guides/{guide["slug"]}-ar.svg',
            "text": qr.get("text_ar", qr["text"]), "px": 600,
            "fg": "#111827", "bg": "#ffffff",
        })
        for extra in guide.get("images", []):
            jobs.append(extra)
    path = ROOT / ".tools" / "qr-jobs.json"
    path.write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf-8")
    proc = subprocess.run(["node", str(ROOT / ".tools" / "make_qr.js"), str(path)],
                          capture_output=True, text=True)
    if proc.returncode != 0:
        sys.exit("make_qr.js failed:\n" + proc.stderr)
    print(proc.stdout.strip().splitlines()[-1])


def write_sitemap(guides):
    urls = []
    for loc, priority in [("/", "1.0"), ("/about", "0.5"), ("/contact", "0.5"),
                          ("/privacy", "0.5"), ("/terms", "0.5"), ("/ar/terms", "0.5"),
                          ("/guides/", "0.9"), ("/ar/guides/", "0.9")]:
        urls.append((loc, priority))
    for guide in guides:
        urls.append((f"/guides/{guide['slug']}", "0.8"))
        urls.append((f"/ar/guides/{guide['slug']}", "0.8"))
    items = "\n".join(
        f"  <url>\n    <loc>{BASE}{loc}</loc>\n    <lastmod>{PUBLISHED}</lastmod>\n"
        f"    <changefreq>monthly</changefreq>\n    <priority>{priority}</priority>\n  </url>"
        for loc, priority in urls
    )
    (SRC / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{items}\n</urlset>\n",
        encoding="utf-8",
    )
    return len(urls)


def main():
    guides = load_guides()
    if len(guides) != COUNT:
        sys.exit(f"expected {COUNT} guides, found {len(guides)}")

    write_asset_jobs(guides)

    (SRC / "guides").mkdir(parents=True, exist_ok=True)
    (SRC / "ar" / "guides").mkdir(parents=True, exist_ok=True)

    report = []
    bad = []
    for index, guide in enumerate(guides):
        for lang in ("en", "ar"):
            html = article(guide, lang, index, guides)
            folder = SRC / "guides" if lang == "en" else SRC / "ar" / "guides"
            (folder / f"{guide['slug']}.html").write_text(html, encoding="utf-8")
            count = words(guide, lang)
            report.append((guide["slug"], lang, count))
            if not 700 <= count <= 1060:
                bad.append((guide["slug"], lang, count))

    (SRC / "guides" / "index.html").write_text(index_page("en", guides), encoding="utf-8")
    (SRC / "ar" / "guides" / "index.html").write_text(index_page("ar", guides), encoding="utf-8")

    # The sitemap is written by .tools/build_generators.py, which knows about the
    # generator pages too; run it after this script.
    print(f"wrote {len(report)} guide pages and 2 indexes")
    width = max(len(s) for s, _, _ in report)
    for slug, lang, count in report:
        print(f"  {slug.ljust(width)}  {lang}  {count:4d} words")
    if bad:
        print("\nOUT OF RANGE (700-1060):")
        for slug, lang, count in bad:
            print(f"  {slug} {lang}: {count}")
        sys.exit(1)


if __name__ == "__main__":
    main()
