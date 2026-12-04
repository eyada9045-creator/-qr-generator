#!/usr/bin/env python3
"""Builds the 20 standalone generator pages in English and Arabic.

Content lives in .tools/generator_data/g*.py, one GEN list per module:

  id     tool id used by js/app.js ("wifi", "menu", ...)
  slug   {"en": "...", "ar": "..."} page slugs
  guide  {"en": "guide-slug", "ar": "guide-slug"}
  related  three sibling tool ids for the "other generators" list
  en/ar  {title, desc, h1, lede, paras, bullets, steps, faq, labels}

Each module also carries a LABELS dict with the small interface strings
(buttons, breadcrumb, headings) for its language. Pages are written to
easyqr/<slug>.html and easyqr/ar/<slug>.html; the workspace and reader markup
is lifted from easyqr/index.html so the widget stays identical to the home page.

The sitemap is written last, with hreflang alternates and a lastmod taken from
the last git commit that touched each source page (today's date if unknown).

Run: python3 .tools/build_generators.py
"""
import datetime
import html
import importlib.util
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "easyqr"
DATA = ROOT / ".tools" / "generator_data"
sys.path.insert(0, str(ROOT))
from build_site import SITE_ORIGIN as BASE  # the site URL is defined once, there
TODAY = datetime.date.today().isoformat()

ICON = ("<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' "
        "viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%230f766e'/%3E%3Cg "
        "fill='%23fff'%3E%3Crect x='6' y='6' width='8' height='8' rx='1.5'/%3E%3Crect x='18' "
        "y='6' width='8' height='8' rx='1.5'/%3E%3Crect x='6' y='18' width='8' height='8' "
        "rx='1.5'/%3E%3Crect x='18' y='18' width='4' height='4' rx='1'/%3E%3Crect x='24' y='24' "
        "width='2' height='2' rx='.5'/%3E%3C/g%3E%3C/svg%3E\">")

BRAND = """    <a class="brand" href="{home}" aria-label="{home_aria}">
      <svg class="brand-mark" viewBox="0 0 32 32" aria-hidden="true" focusable="false">
        <rect width="32" height="32" rx="8" fill="#0f766e"/>
        <g fill="#fff"><rect x="6" y="6" width="8" height="8" rx="1.5"/><rect x="18" y="6" width="8" height="8" rx="1.5"/><rect x="6" y="18" width="8" height="8" rx="1.5"/><rect x="18" y="18" width="4" height="4" rx="1"/><rect x="24" y="24" width="2" height="2" rx=".5"/></g>
      </svg>
      <span class="brand-text">QR <span>Generator</span></span>
    </a>"""

SITE = {
    "en": {
        "lang": "en", "dir": "ltr", "home": "/", "home_aria": "QR Generator home",
        "guides": "/guides/", "nav": [("All generators", "/#generators"), ("Guides", "/guides/"),
                                      ("About", "/about"), ("Privacy", "/privacy")],
        "skip": "Skip to content", "menu": "Menu", "main": "Main", "footer_nav": "Footer",
        "other": "العربية", "other_lang": "ar", "other_aria": "Read this page in Arabic",
        "crumb_home": "QR Generator", "crumb_here": "Generators", "faq": "Frequently asked questions",
        "steps": "How to make it", "more": "More generators", "guide_label": "Related guide",
        "footer": "Free bilingual QR codes, made in your browser.", "cookie": "Cookie settings",
        "privacy": "Privacy", "about": "About", "guides_label": "Guides",
        "terms": "Terms of Service",
        "guide_cta": "Read the matching guide", "all_cta": "Browse all 20 generators",
    },
    "ar": {
        "lang": "ar", "dir": "rtl", "home": "/ar/", "home_aria": "الصفحة الرئيسية لمولّد باركود QR",
        "guides": "/ar/guides/", "nav": [("كل المولدات", "/ar/#generators"), ("الأدلة", "/ar/guides/"),
                                         ("من نحن", "/ar/about"), ("الخصوصية", "/ar/privacy")],
        "skip": "انتقل إلى المحتوى", "menu": "القائمة", "main": "التنقل الرئيسي", "footer_nav": "تذييل",
        "other": "English", "other_lang": "en", "other_aria": "Read this page in English",
        "crumb_home": "مولد باركود QR", "crumb_here": "المولدات", "faq": "أسئلة شائعة",
        "steps": "كيف تنشئه", "more": "مولدات أخرى", "guide_label": "الدليل المرتبط",
        "footer": "باركود QR مجاني بالعربية والإنجليزية، يُنشأ في متصفحك.", "cookie": "إعدادات ملفات تعريف الارتباط",
        "privacy": "الخصوصية", "about": "من نحن", "guides_label": "الأدلة",
        "terms": "شروط الخدمة",
        "guide_cta": "اقرأ الدليل المرتبط", "all_cta": "استعرض كل المولدات العشرين",
    },
}

TOOL_NAMES = {
    "url": ("URL link", "رابط"), "text": ("text", "نص"), "email": ("email", "بريد إلكتروني"),
    "phone": ("phone", "هاتف"), "sms": ("SMS", "رسالة نصية"), "whatsapp": ("WhatsApp", "واتساب"),
    "wifi": ("WiFi", "واي فاي"), "vcard": ("contact card", "بطاقة تواصل"), "location": ("location", "موقع"),
    "event": ("event", "فعالية"), "menu": ("restaurant menu", "قائمة مطعم"), "coupon": ("coupon", "كوبون خصم"),
    "social": ("social profile", "حساب تواصل"), "telegram": ("Telegram", "تليجرام"),
    "review": ("Google review", "تقييم Google"), "video": ("video", "فيديو"), "app": ("app download", "تطبيق"),
    "bitcoin": ("Bitcoin", "بيتكوين"), "paypal": ("PayPal", "باي بال"), "document": ("PDF file", "ملف PDF"),
}


def load_gen():
    items = []
    for path in sorted(DATA.glob("g*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for entry in module.GEN:
            items.append(entry)
    ids = [i["id"] for i in items]
    if len(ids) != len(set(ids)):
        sys.exit("duplicate generator id")
    return items


def slice_home():
    """Lift the workspace and reader sections out of the home page, so the
    generator widget on every page is exactly the one the home page ships."""
    text = (SRC / "index.html").read_text(encoding="utf-8")
    start = text.index('<section class="wrap section workspace"')
    reader_start = text.index('<section class="wrap section" id="reader"')
    ws_end = text.index("</section>", reader_start)
    workspace = text[start:text.index('<section class="wrap section" id="reader"')].rstrip()
    reader = text[reader_start:ws_end + len("</section>")]
    reader = reader.replace('<section class="wrap section" id="reader"',
                            '<section class="wrap section" id="reader" hidden aria-hidden="true"', 1)
    return workspace, reader


def text_of(markup):
    plain = re.sub(r"<[^>]+>", " ", markup)
    plain = html.unescape(plain)
    return re.sub(r"\s+", " ", plain).strip()


def words(part):
    chunks = [part["h1"], part["lede"]] + part["paras"] + part["bullets"]
    chunks += [t + " " + p for t, p in part["steps"]]
    chunks += [q + " " + a for q, a in part["faq"]]
    return len(text_of(" ".join(chunks)).split())


def esc(value):
    return html.escape(value, quote=True)


def head(lang, part, slugs, guide):
    s = SITE[lang]
    other = SITE["ar" if lang == "en" else "en"]
    canonical = f"{BASE}/ar/{slugs['ar']}" if lang == "ar" else f"{BASE}/{slugs['en']}"
    en_url = f"{BASE}/{slugs['en']}"
    ar_url = f"{BASE}/ar/{slugs['ar']}"
    desc = part["desc"]
    faq_ld = {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in part["faq"]
        ],
    }
    app_ld = {
        "@type": "WebApplication",
        "name": part["h1"],
        "url": canonical,
        "applicationCategory": "UtilitiesApplication",
        "operatingSystem": "Any",
        "browserRequirements": "Requires JavaScript",
        "isAccessibleForFree": True,
        "inLanguage": s["lang"],
        "description": desc,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "featureList": part["bullets"],
    }
    crumb_ld = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": s["crumb_home"], "item": f"{BASE}{s['home']}"},
            {"@type": "ListItem", "position": 2, "name": s["crumb_here"], "item": f"{BASE}{s['home']}#generators"},
            {"@type": "ListItem", "position": 3, "name": part["h1"], "item": canonical},
        ],
    }
    ld = {"@context": "https://schema.org", "@graph": [app_ld, crumb_ld, faq_ld]}
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(part['title'])}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0f766e">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="ar" href="{ar_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="QR Generator">
<meta property="og:title" content="{esc(part['title'])}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/img/og-cover.png">
<meta property="og:image:alt" content="{esc(part['h1'])}">
<meta property="og:locale" content="{'ar_AE' if lang == 'ar' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if lang == 'ar' else 'ar_AE'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(part['title'])}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{BASE}/img/og-cover.png">
{ICON}
<link rel="stylesheet" href="/css/styles.css?v=9">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}</script>"""


def header(lang, slugs):
    s = SITE[lang]
    links = "\n".join(f'      <a href="{href}">{label}</a>' for label, href in s["nav"])
    other_slug = slugs["ar" if lang == "en" else "en"]
    other_href = (f"/ar/{other_slug}" if lang == "en" else f"/{other_slug}")
    return f"""<header class="site-header">
  <div class="wrap header-inner">
{BRAND.format(home=s['home'], home_aria=s['home_aria'])}
    <button class="nav-toggle" id="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="{s['menu']}">
      <span class="nav-toggle-bars" aria-hidden="true"></span>
    </button>
    <nav class="site-nav" id="site-nav" aria-label="{s['main']}">
{links}
    </nav>
    <a class="lang-btn" id="lang-toggle" href="{other_href}" hreflang="{s['other_lang']}" lang="{s['other_lang']}" aria-label="{s['other_aria']}">
      <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 3 2.5 15 0 18M12 3c-2.5 3-2.5 15 0 18"/></svg>
      <span>{s['other']}</span>
    </a>
  </div>
</header>"""


def footer(lang):
    s = SITE[lang]
    links = "\n".join(f'      <a href="{href}">{label}</a>' for label, href in s["nav"])
    links += f'\n      <a href="{"/ar/terms" if lang == "ar" else "/terms"}">{s["terms"]}</a>'
    links += f'\n      <a href="{s["home"]}privacy#cookies" data-cookie-settings>{s["cookie"]}</a>'
    return f"""<footer class="site-footer">
  <div class="wrap footer-inner">
    <p><strong>QR Generator</strong> &middot; {s['footer']}</p>
    <nav class="footer-nav" aria-label="{s['footer_nav']}">
{links}
    </nav>
  </div>
</footer>"""


def page(lang, entry, slugs, guide, workspace, reader, siblings):
    s = SITE[lang]
    labels = s
    part = entry[lang]
    gen = entry["id"]
    guide_slug = guide["en"] if lang == "en" else guide["ar"]
    guide_href = f"/guides/{guide_slug}" if lang == "en" else f"/ar/guides/{guide_slug}"
    other = "ar" if lang == "en" else "en"
    alt_href = f"/ar/{slugs['ar']}" if lang == "en" else f"/{slugs['en']}"
    bullets = "\n".join(f"      <li>{b}</li>" for b in part["bullets"])
    paras = "\n    ".join(f"<p>{p}</p>" for p in part["paras"])
    steps = "\n".join(
        f'      <li><strong>{t}</strong> {p}</li>' for t, p in part["steps"]
    )
    faq = "\n".join(
        f"      <details><summary>{q}</summary><p>{a}</p></details>" for q, a in part["faq"]
    )
    more = "\n".join(
        f'      <li><a href="{sib["href"]}">{sib["name"]}</a> &mdash; {sib["h1"]}</li>'
        for sib in siblings
    )
    crumb_here = f'{s["home"]}#generators'
    return f"""<!DOCTYPE html>
<html lang="{s['lang']}" dir="{s['dir']}">
<head>
{head(lang, part, slugs, guide)}
</head>
<body id="top" data-tool-page="{gen}" data-page-title="1" data-alt-href="{alt_href}">
<a class="skip-link" href="#main">{s['skip']}</a>

{header(lang, slugs)}

<main id="main">
  <div class="wrap section">
    <p class="guide-crumb"><a href="{s['home']}">{s['crumb_home']}</a> / <a href="{crumb_here}">{s['crumb_here']}</a></p>
    <h1>{part['h1']}</h1>
    <p class="guide-lede">{part['lede']}</p>
  </div>

  <div class="tool-grid" id="tool-grid" hidden></div>
{workspace}

  <section class="wrap section" id="about-tool">
    <h2>{part['h2']}</h2>
    {paras}
    <ul class="guide-list">
{bullets}
    </ul>
    <h2 id="steps">{s['steps']}</h2>
    <ol class="guide-list">
{steps}
    </ol>
  </section>

  <section class="wrap section faq" id="faq">
    <h2>{s['faq']}</h2>
{faq}
  </section>

  <section class="wrap section" id="more">
    <h2>{s['more']}</h2>
    <ul class="guide-list">
{more}
    </ul>
    <p><a href="{guide_href}"><strong>{labels['guide_cta']}</strong></a></p>
    <p><a class="btn btn-primary" href="{s['home']}#generators">{labels['all_cta']}</a></p>
  </section>
{reader}
</main>

{footer(lang)}

<script src="/js/qrcodegen.js"></script>
<script src="/js/qr-core.js"></script>
<script src="/js/app.js?v=14"></script>
<script src="/js/cookie.js"></script>
</body>
</html>
"""


def git_date(path):
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(path)],
                             cwd=ROOT, capture_output=True, text=True)
        value = out.stdout.strip()
        return value or TODAY
    except Exception:  # noqa: BLE001
        return TODAY


def sitemap(entries):
    """entries: list of (path, priority, source_path). Alternates are written for
    every page that has a language pair."""
    rows = []
    for path, en, ar in entries:
        if en is None:
            continue
        loc = f"{BASE}{path}"
        rel = path.strip("/")
        if not rel:
            source = SRC / "index.html"
        elif path.endswith("/"):
            source = SRC / rel / "index.html"
        else:
            source = SRC / f"{rel}.html"
        lastmod = git_date(source) if source.exists() else TODAY
        alts = ""
        if ar is not None:
            alts = (f'\n    <xhtml:link rel="alternate" hreflang="en" href="{BASE}{en}"/>'
                    f'\n    <xhtml:link rel="alternate" hreflang="ar" href="{BASE}{ar}"/>'
                    f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{en}"/>')
        priority = "1.0" if path == "/" else ("0.9" if path.endswith(("/ar/", "/guides/")) else "0.8")
        rows.append(
            f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{lastmod}</lastmod>"
            f"\n    <changefreq>monthly</changefreq>\n    <priority>{priority}</priority>{alts}\n  </url>"
        )
    (SRC / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(rows) + "\n</urlset>\n",
        encoding="utf-8",
    )
    return len(rows)


def main():
    items = load_gen()
    if len(items) != 20:
        sys.exit(f"expected 20 generators, found {len(items)}")
    workspace, reader = slice_home()

    by_id = {i["id"]: i for i in items}
    report, problems = [], []
    for entry in items:
        for lang in ("en", "ar"):
            part = entry[lang]
            siblings = []
            for rel in entry["related"]:
                sib = by_id[rel]
                siblings.append({
                    "href": ("" if lang == "en" else "/ar/") + sib["slug"][lang],
                    "name": TOOL_NAMES[rel][0 if lang == "en" else 1],
                    "h1": sib[lang]["h1"],
                })
            markup = page(lang, entry, entry["slug"], entry["guide"], workspace, reader, siblings)
            folder = SRC if lang == "en" else SRC / "ar"
            (folder / f"{entry['slug'][lang]}.html").write_text(markup, encoding="utf-8")
            count = words(part)
            report.append((entry["id"], lang, len(part["title"]), len(part["desc"]), count))
            if not 200 <= count <= 400:
                problems.append(f"{entry['id']} {lang}: {count} words (need 200-400)")
            title_floor = 45 if lang == "en" else 40
            if not title_floor <= len(part["title"]) <= 65:
                problems.append(f"{entry['id']} {lang}: title {len(part['title'])} chars")
            if not 130 <= len(part["desc"]) <= 158:
                problems.append(f"{entry['id']} {lang}: description {len(part['desc'])} chars")

    titles = {}
    for entry in items:
        for lang in ("en", "ar"):
            titles.setdefault(entry[lang]["title"], []).append(f"{entry['id']}/{lang}")
    for title, owners in titles.items():
        if len(owners) > 1:
            problems.append(f"duplicate title {title!r}: {owners}")

    entries = [("/", "/", "/ar/"), ("/ar/", "/", "/ar/"),
               ("/guides/", "/guides/", "/ar/guides/"), ("/ar/guides/", "/guides/", "/ar/guides/"),
               ("/about", "/about", "/ar/about"), ("/ar/about", "/about", "/ar/about"),
               ("/contact", "/contact", "/ar/contact"), ("/ar/contact", "/contact", "/ar/contact"),
               ("/privacy", "/privacy", "/ar/privacy"), ("/ar/privacy", "/privacy", "/ar/privacy"),
               ("/terms", "/terms", "/ar/terms"), ("/ar/terms", "/terms", "/ar/terms")]
    for entry in items:
        entries.append((f"/{entry['slug']['en']}", f"/{entry['slug']['en']}", f"/ar/{entry['slug']['ar']}"))
        entries.append((f"/ar/{entry['slug']['ar']}", f"/{entry['slug']['en']}", f"/ar/{entry['slug']['ar']}"))

    # Every guide gets a sitemap entry, not only the ones a generator links to.
    guide_slugs = set()
    for path in sorted((ROOT / ".tools" / "guide_data").glob("g*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        guide_slugs.update(guide["slug"] for guide in module.GUIDES)
    for entry in items:
        guide_slugs.update((entry["guide"]["en"], entry["guide"]["ar"]))
    guide_slugs = sorted(guide_slugs)
    for slug in guide_slugs:
        entries.append((f"/guides/{slug}", f"/guides/{slug}", f"/ar/guides/{slug}"))
        entries.append((f"/ar/guides/{slug}", f"/guides/{slug}", f"/ar/guides/{slug}"))

    total = sitemap(entries)

    print(f"wrote {len(report)} generator pages, {total} sitemap urls")
    for gid, lang, title_len, desc_len, count in report:
        print(f"  {gid:9} {lang}  title {title_len:2d}  desc {desc_len:3d}  {count:3d} words")
    if problems:
        print("\nPROBLEMS:")
        for line in problems:
            print("  " + line)
        sys.exit(1)


if __name__ == "__main__":
    main()
