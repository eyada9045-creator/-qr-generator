#!/usr/bin/env python3
"""Builds the client-side tool pages that are not one of the 20 generators.

Each tool reuses the shared page shell (head, header, footer, cookie banner) by
reading a page the generator/guide builders already produced, then swaps only
the <main> content, the head metadata and the scripts. That keeps navigation,
design tokens and the consent logic identical to the rest of the site, with no
duplicated markup to drift.

Run after the other builders and before build_site.py (which rewrites origins
and hashes):
    python3 .tools/build_guides.py
    python3 .tools/build_generators.py
    python3 tools/build_new_tools.py
    python3 build_site.py
"""
import datetime
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "easyqr"
sys.path.insert(0, str(ROOT))
from build_site import SITE_ORIGIN as BASE  # the site URL lives in one place

TODAY = datetime.date.today().isoformat()

GENERATOR_TEMPLATE = {"en": "text-qr-code-generator.html", "ar": "ar/text-qr-code.html"}
GUIDE_TEMPLATE = {"en": "guides/website-link-qr-code.html", "ar": "ar/guides/website-link-qr-code.html"}
TEMPLATE_SLUGS = {"en": ("/text-qr-code-generator", "/ar/text-qr-code"),
                  "ar": ("/text-qr-code-generator", "/ar/text-qr-code")}

# ---------------------------------------------------------------- page shell

def shell(lang, kind, slugs, title, desc, main, extra_head="", scripts=""):
    """Return a finished page built on top of an existing one of the same kind."""
    template = SRC / (GENERATOR_TEMPLATE[lang] if kind == "tool" else GUIDE_TEMPLATE[lang])
    doc = template.read_text(encoding="utf-8")

    head, rest = doc.split("<main", 1)
    old_en, old_ar = TEMPLATE_SLUGS[lang]
    # Every self-reference in the head, header and body attributes follows the
    # template's own slugs, so swapping these two strings retargets them all.
    head = head.replace(old_en, slugs["en"]).replace(old_ar, slugs["ar"])
    if "<footer class=\"site-footer\">" in rest:
        tail = "<footer class=\"site-footer\">" + rest.split("<footer class=\"site-footer\">", 1)[1]
    else:
        raise SystemExit(f"{template.name} has no site footer")

    head = re.sub(r"<title>.*?</title>", "<title>" + html.escape(title) + "</title>", head, count=1, flags=re.S)
    for meta, value in (("name", "description"), ("property", "og:title"), ("property", "og:description"),
                        ("name", "twitter:title"), ("name", "twitter:description")):
        pattern = (r'<meta %s="%s" content="[^"]*">' % (meta, value))
        head = re.sub(pattern, '<meta %s="%s" content="%s">' % (meta, value, html.escape(desc, quote=True)), head, count=1)
    head = re.sub(r'<link rel="canonical" href="[^"]*">',
                  '<link rel="canonical" href="%s%s">' % (BASE, slugs["en"] if lang == "en" else slugs["ar"]), head, count=1)
    for code, slug in (("en", slugs["en"]), ("ar", slugs["ar"]), ("x-default", slugs["en"])):
        head = re.sub(r'<link rel="alternate" hreflang="%s" href="[^"]*">' % re.escape(code),
                      '<link rel="alternate" hreflang="%s" href="%s%s">' % (code, BASE, slug), head, count=1)
    for prop in ("og:url",):
        head = re.sub(r'<meta property="og:url" content="[^"]*">',
                      '<meta property="og:url" content="%s%s">' % (BASE, slugs["en"] if lang == "en" else slugs["ar"]), head, count=1)
    head = re.sub(r'<meta property="og:title" content="[^"]*">',
                  '<meta property="og:title" content="%s">' % html.escape(title, quote=True), head, count=1)

    # One structured-data block per page: the tool itself plus the breadcrumb.
    here = BASE + (slugs["en"] if lang == "en" else slugs["ar"])
    crumbs = [("QR Generator", BASE + ("/" if lang == "en" else "/ar/")),
              ("Generators", BASE + ("/#generators" if lang == "en" else "/ar/#generators")),
              (title.split(" - ")[0], here)]
    crumb_json = ",".join(
        '{"@type":"ListItem","position":%d,"name":%s,"item":%s}'
        % (i + 1, '"' + html.escape(name, quote=True) + '"', '"' + url + '"')
        for i, (name, url) in enumerate(crumbs))
    data = ('{"@context":"https://schema.org","@graph":['
            '{"@type":"WebApplication","name":"%s","url":"%s","applicationCategory":"UtilitiesApplication",'
            '"operatingSystem":"Any","browserRequirements":"Requires JavaScript","isAccessibleForFree":true,'
            '"inLanguage":"%s","description":"%s","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"}},'
            '{"@type":"BreadcrumbList","itemListElement":[%s]}]}'
            % (html.escape(title.split(" - ")[0], quote=True), here, lang,
               html.escape(desc, quote=True), crumb_json))
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  '<script type="application/ld+json">' + data + "</script>", head, count=1, flags=re.S)
    if kind == "tool":
        extra_head = ('<link rel="stylesheet" href="/css/tools.css">' + extra_head)
    if extra_head:
        head = head.replace("</head>", extra_head + "\n</head>")

    # The generic panel script would look for a workspace this page does not
    # have, so it is removed and the tool's own script is added instead.
    tail = re.sub(r'\s*<script src="/js/app\.js[^"]*"></script>', "", tail)
    if scripts:
        tail = tail.replace("</body>", scripts + "\n</body>")
    body_open = re.search(r'<body[^>]*>', head)
    if body_open:
        tag = body_open.group(0)
        new_tag = re.sub(r'data-tool-page="[^"]*"', 'data-tool-page="%s"' % kind, tag)
        head = head.replace(tag, new_tag, 1)
    return head + "<main" + main + tail


# ---------------------------------------------------------------- content

BULK = {
    "en": {
        "slugs": {"en": "/bulk-qr-code-generator", "ar": "/ar/bulk-qr-code"},
        "title": "Bulk QR Code Generator - 100 Codes, One ZIP, Free",
        "desc": ("Paste up to 100 links or lines of text and download every QR code as PNG files in one ZIP. "
                 "Free, no signup and no watermark; everything is drawn in your browser."),
        "h1": "Bulk QR code generator",
        "lede": ("One link or line of text per line, up to 100 lines. Check the preview, then download every code "
                 "as a PNG at 600 x 600 px in a single ZIP file."),
        "crumb": [("QR Generator", "/"), ("Generators", "/#generators")],
        "head": "Your list",
        "sub": "One item per line. Blank lines are ignored.",
        "label": "Links or text, one per line",
        "ph": "https://example.com/menu\nhttps://example.com/booking\nTable 12 - scan for the menu\nhttps://example.com/offer",
        "preview": "Preview of the first three",
        "note": ("Codes are drawn in your browser at 600 x 600 px, black on white, at the highest error-correction "
                 "level that still fits the text. The ZIP also contains a codes.txt sheet that pairs every file "
                 "with its line, so you can match a code to a row in your spreadsheet."),
        "download": "Download ZIP of PNGs",
        "steps": [
            "Paste your list into the box, one link or line of text per line. Up to 100 lines.",
            "Look at the first three codes. If they are crisp at phone size, the rest of the list will be too.",
            "Press Download ZIP. Your browser packs the PNG files and saves one archive; nothing is uploaded.",
        ],
        "steps_title": "Three steps",
        "links_title": "Prefer one code at a time?",
        "links": [("Single link or text code", "/text-qr-code-generator"),
                  ("One-at-a-time link generator", "/url-qr-code-generator"),
                  ("Bulk guide: how many codes per sheet", "/guides/bulk-qr-codes")],
        "guide": ("Bulk QR codes: one sheet, many codes", "/guides/bulk-qr-codes"),
        "script": '<script src="/js/bulk.js"></script>',
        "limit": "Limit: 100 items per ZIP.",
    },
    "ar": {
        "slugs": {"en": "/bulk-qr-code-generator", "ar": "/ar/bulk-qr-code"},
        "title": "مولد باركود QR بالجملة - 100 رمز في ملف ZIP مجانًا",
        "desc": ("الصق حتى 100 رابط أو سطر نصي ونزّل كل الرموز كصور PNG داخل ملف ZIP واحد. مجاني، بلا تسجيل "
                 "وبلا علامة مائية، وكل شيء يُرسم داخل متصفحك."),
        "h1": "مولد باركود QR بالجملة",
        "lede": ("رابط أو سطر نصي واحد في كل سطر، حتى 100 سطر. راجع المعاينة ثم نزّل كل الرموز كصور PNG "
                 "بمقاس 600 × 600 بكسل في ملف ZIP واحد."),
        "crumb": [("مولد باركود QR", "/ar/"), ("المولدات", "/ar/#generators")],
        "head": "قائمتك",
        "sub": "عنصر واحد في كل سطر. تُتجاهل الأسطر الفارغة.",
        "label": "روابط أو نصوص، سطر لكل عنصر",
        "ph": "https://example.com/menu\nhttps://example.com/booking\nطاولة 12 - امسح لعرض القائمة\nhttps://example.com/offer",
        "preview": "معاينة أول ثلاثة رموز",
        "note": ("تُرسم الرموز في متصفحك بمقاس 600 × 600 بكسل، أسود على أبيض، وبأعلى مستوى تصحيح أخطاء "
                 "يتسع للنص. ويحتوي الملف المضغوط أيضًا على ورقة codes.txt تربط كل ملف بالسطر الخاص به."),
        "download": "تنزيل ملف ZIP للصور",
        "steps": [
            "الصق قائمتك في المربع، رابط أو سطر نصي واحد في كل سطر، حتى 100 سطر.",
            "راجع أول ثلاثة رموز. إن كانت واضحة بحجم الهاتف فسيكون باقي القائمة كذلك.",
            "اضغط تنزيل ZIP. يجمع متصفحك صور PNG ويحفظها في ملف واحد، ولا يُرفع أي شيء.",
        ],
        "steps_title": "ثلاث خطوات",
        "links_title": "تفضّل رمزًا واحدًا في كل مرة؟",
        "links": [("رمز نصي واحد", "/ar/text-qr-code"),
                  ("مولد الروابط واحدًا تلو الآخر", "/ar/url-qr-code"),
                  ("دليل الجملة: كم رمزًا في الورقة", "/ar/guides/bulk-qr-codes")],
        "guide": ("باركود QR بالجملة: ورقة واحدة ورموز كثيرة", "/ar/guides/bulk-qr-codes"),
        "script": '<script src="/js/bulk.js"></script>',
        "limit": "الحد: 100 عنصر لكل ملف ZIP.",
    },
}

GUIDE = {
    "en": {
        "slugs": {"en": "/guides/bulk-qr-codes", "ar": "/ar/guides/bulk-qr-codes"},
        "title": "Bulk QR Codes: Many Codes, One Sheet - QR Generator",
        "desc": ("How to make a list of QR codes at once, how many fit on an A4 sheet at a readable size, and how "
                 "to check a whole batch without scanning all of them."),
        "h1": "Bulk QR codes: many codes, one sheet",
        "lede": ("A batch of QR codes only fails in two places: codes too small to scan, and files named in a way "
                 "nobody can match to a row. Both are avoided before printing."),
    },
    "ar": {
        "slugs": {"en": "/guides/bulk-qr-codes", "ar": "/ar/guides/bulk-qr-codes"},
        "title": "باركود QR بالجملة: رموز كثيرة في ورقة واحدة",
        "desc": ("كيف تصنع قائمة رموز QR دفعة واحدة، وكم رمزًا يتسع في ورقة A4 بمقاس مقروء، وكيف تتحقق من "
                 "الدفعة كلها دون مسح كل رمز."),
        "h1": "باركود QR بالجملة: رموز كثيرة في ورقة واحدة",
        "lede": ("الدفعة الكبيرة من رموز QR تفشل في مكانين فقط: رموز أصغر من أن تُمسح، وملفات بأسماء لا "
                 "يمكن مطابقتها بصف في الجدول. كلاهما يُتجنّب قبل الطباعة."),
    },
}


def bulk_main(c):
    links = "".join('<li><a href="%s">%s</a></li>' % (href, html.escape(text)) for text, href in c["links"])
    steps = "".join("<li>%s</li>" % html.escape(step) for step in c["steps"])
    crumbs = " / ".join('<a href="%s">%s</a>' % (href, html.escape(text)) for text, href in c["crumb"])
    return f''' id="main">
  <div class="wrap section">
    <p class="guide-crumb">{crumbs}</p>
    <h1>{html.escape(c["h1"])}</h1>
    <p class="guide-lede">{html.escape(c["lede"])}</p>
  </div>

  <section class="wrap section workspace" id="workspace" aria-labelledby="tool-title">
    <div class="card panel-card">
      <div class="panel-head">
        <span class="panel-icon" aria-hidden="true"><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="4" y="4" width="9" height="9" rx="2"/><rect x="19" y="4" width="9" height="9" rx="2"/><rect x="4" y="19" width="9" height="9" rx="2"/><path d="M19 19h4v4h-4zM25 25h3M19 26h3v2"/></svg></span>
        <div class="panel-heading">
          <h2 id="tool-title">{html.escape(c["head"])}</h2>
          <p>{html.escape(c["sub"])}</p>
        </div>
      </div>
      <div class="panel-body one">
        <div class="field">
          <label class="label" for="bulk-input">{html.escape(c["label"])}</label>
          <textarea class="input" id="bulk-input" rows="8" spellcheck="false" autocapitalize="off" placeholder="{html.escape(c["ph"], quote=True)}"></textarea>
          <p class="hint">{c["limit"]}</p>
        </div>
        <p class="bulk-count" id="bulk-count" role="status" aria-live="polite"></p>
      </div>
      <div class="btn-row">
        <button class="btn btn-primary" id="bulk-download" type="button" disabled>{html.escape(c["download"])}</button>
      </div>
      <p class="status" id="bulk-status" role="status" aria-live="polite"></p>
    </div>

    <div class="card bulk-preview-card">
      <h2>{html.escape(c["preview"])}</h2>
      <div class="bulk-preview" id="bulk-preview"></div>
      <p class="hint">{html.escape(c["note"])}</p>
    </div>
  </section>

  <section class="wrap section" aria-labelledby="steps-title">
    <h2 id="steps-title">{html.escape(c["steps_title"])}</h2>
    <ol class="guide-steps">{steps}</ol>
  </section>

  <section class="wrap section" aria-labelledby="links-title">
    <h2 id="links-title">{html.escape(c["links_title"])}</h2>
    <ul class="related">{links}</ul>
  </section>
</main>

'''


def guide_main(c, tool_href, tool_label, extra):
    return f''' id="main" class="wrap legal-page">
  <article class="legal-card guide-page">
    <p class="guide-crumb"><a href="/">QR Generator</a> / <a href="/guides/">Guides</a></p>
    <h1>{html.escape(c["h1"])}</h1>
    <p class="guide-lede">{html.escape(c["lede"])}</p>
    <p class="guide-inline-cta"><a href="{tool_href}">{html.escape(tool_label)}</a></p>
    {extra}
  </article>
</main>

'''


BULK_GUIDE_EN = """
    <h2 id="how-many">How many codes fit on one sheet</h2>
    <p>An A4 page is 210 mm wide. Leave 12 mm of margin on each side and you have 186 mm to fill. A QR code needs
    at least 20 mm on a side to scan reliably from a phone held in one hand, and 25 mm is comfortable. That gives
    seven codes across and nine down: 63 codes per sheet at 25 mm, or more if you accept the 20 mm minimum.</p>
    <p>Below 20 mm the failure is not the pattern but the printer. Home printers bleed ink by a fraction of a
    millimetre, and a code printed at 15 mm loses enough edge contrast that older phones give up. If you need
    small codes, print fewer per sheet and use a laser printer on matte paper.</p>

    <h2 id="batch">Make the batch, then check the batch</h2>
    <ol>
      <li>Collect the values in a spreadsheet, one per row. A column of links, or table numbers, or coupon codes.</li>
      <li>Paste that column into the <a href="/bulk-qr-code-generator">bulk generator</a>. The order of the lines
      is the order of the files, so keep the sheet sorted the way you want the codes numbered.</li>
      <li>Download the ZIP. It contains <code>001.png</code> to <code>100.png</code> plus a <code>codes.txt</code>
      sheet that pairs each file with its line.</li>
      <li>Scan three codes from the batch, not one: the first, one from the middle and the last. If they read, the
      rest were made the same way.</li>
    </ol>

    <h2 id="mistakes">The two mistakes worth avoiding</h2>
    <p><strong>Unreadable file names.</strong> A folder of codes called <code>001.png</code> is only useful with the
    text sheet beside it. If the codes go to a designer, rename them to what they point at before sending.</p>
    <p><strong>Long links.</strong> The same address with tracking parameters can triple the number of modules in
    the pattern and make the code unreadable at 20 mm. Trim the link first; short addresses print better and scan
    from further away.</p>

    <p>Ready to try it? <a href="/bulk-qr-code-generator">Open the bulk generator</a>, or read
    <a href="/guides/website-link-qr-code">the single-link guide</a> first if you only need one code.</p>
"""

BULK_GUIDE_AR = """
    <h2 id="how-many">كم رمزًا يتسع في ورقة واحدة</h2>
    <p>عرض ورقة A4 هو 210 مم. اترك 12 مم هامشًا من كل جهة فيبقى 186 مم. يحتاج رمز QR إلى 20 مم على الأقل لكل
    ضلع ليُمسح بثبات من هاتف يُحمل بيد واحدة، و25 مم مقاس مريح. بهذا تتسع سبعة رموز عرضًا وتسعة طولًا: 63 رمزًا
    في الورقة عند 25 مم، وأكثر إن قبلت الحد الأدنى 20 مم.</p>
    <p>تحت 20 مم لا تكون المشكلة في النمط بل في الطابعة. تطبع الطابعات المنزلية بزيادة أو نقصان جزء من المليمتر،
    والرمز المطبوع عند 15 مم يفقد من تباين الحواف ما يجعل الهواتف الأقدم تتوقف عن قراءته.</p>

    <h2 id="batch">أنشئ الدفعة ثم افحصها</h2>
    <ol>
      <li>اجمع القيم في جدول، قيمة واحدة في كل صف: عمود روابط، أو أرقام طاولات، أو أكواد خصم.</li>
      <li>الصق العمود في <a href="/ar/bulk-qr-code">المولد بالجملة</a>. ترتيب الأسطر هو ترتيب الملفات، فاحفظ
      الجدول بالترتيب الذي تريد ترقيم الرموز به.</li>
      <li>نزّل ملف ZIP. يحتوي <code>001.png</code> حتى <code>100.png</code> مع ورقة <code>codes.txt</code>
      تربط كل ملف بالسطر الخاص به.</li>
      <li>امسح ثلاثة رموز من الدفعة لا رمزًا واحدًا: الأول ورمزًا من المنتصف والأخير. إن قُرئت فالباقي صُنع
      بالطريقة نفسها.</li>
    </ol>

    <h2 id="mistakes">خطأان يستحقان التجنب</h2>
    <p><strong>أسماء ملفات غير مفهومة.</strong> مجلد رموز بأسماء <code>001.png</code> لا يفيد إلا بورقة النصوص
    بجانبه. إن كانت الرموز ستذهب إلى مصمم، أعد تسميتها بما تشير إليه قبل الإرسال.</p>
    <p><strong>الروابط الطويلة.</strong> الرابط نفسه مع معاملات تتبع قد يضاعف عدد الوحدات في النمط ثلاث مرات
    ويجعل الرمز غير مقروء عند 20 مم. اختصر الرابط أولًا؛ العناوين القصيرة تطبع أفضل وتُمسح من مسافة أبعد.</p>

    <p>جاهز للتجربة؟ <a href="/ar/bulk-qr-code">افتح المولد بالجملة</a>، أو اقرأ
    <a href="/ar/guides/website-link-qr-code">دليل الرمز الواحد</a> إن كنت تحتاج رمزًا واحدًا فقط.</p>
"""


HOME_CARD = {
    "en": '''  <!-- new tools: bulk -->
  <section class="wrap section" id="tools" aria-labelledby="tools-title">
    <div class="section-head">
      <h2 id="tools-title">More tools</h2>
      <p>Batch codes and print-ready helpers. Same engine, same privacy: everything is made in your browser.</p>
    </div>
    <div class="tool-grid">
      <a class="tool-card" href="/bulk-qr-code-generator">
        <span class="t-icon"><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="4" y="4" width="9" height="9" rx="2"/><rect x="19" y="4" width="9" height="9" rx="2"/><rect x="4" y="19" width="9" height="9" rx="2"/><path d="M19 19h4v4h-4zM25 25h3M19 26h3v2"/></svg></span>
        <span><span class="t-name">Bulk codes</span><span class="t-desc">Up to 100 codes, one ZIP</span></span>
      </a>
    </div>
  </section>

''',
    "ar": '''  <!-- new tools: bulk -->
  <section class="wrap section" id="tools" aria-labelledby="tools-title">
    <div class="section-head">
      <h2 id="tools-title">أدوات أخرى</h2>
      <p>رموز بالجملة وأدوات جاهزة للطباعة. المحرك نفسه والخصوصية نفسها: كل شيء يُنشأ في متصفحك.</p>
    </div>
    <div class="tool-grid">
      <a class="tool-card" href="/ar/bulk-qr-code">
        <span class="t-icon"><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="4" y="4" width="9" height="9" rx="2"/><rect x="19" y="4" width="9" height="9" rx="2"/><rect x="4" y="19" width="9" height="9" rx="2"/><path d="M19 19h4v4h-4zM25 25h3M19 26h3v2"/></svg></span>
        <span><span class="t-name">رموز بالجملة</span><span class="t-desc">حتى 100 رمز في ملف ZIP</span></span>
      </a>
    </div>
  </section>

''',
}


def add_home_cards():
    """Put the cards on the homepage without touching the generated tool grid."""
    added = []
    for lang, rel in (("en", "index.html"), ("ar", "ar/index.html")):
        path = SRC / rel
        doc = path.read_text(encoding="utf-8")
        if "<!-- new tools: bulk -->" in doc:
            continue
        anchor = '<div class="tool-grid" id="tool-grid"></div>'
        if anchor not in doc:
            raise SystemExit(f"{rel}: tool grid not found")
        doc = doc.replace(anchor + "\n  </section>\n", anchor + "\n  </section>\n\n" + HOME_CARD[lang], 1)
        path.write_text(doc, encoding="utf-8")
        added.append(rel)
    return added


def sitemap_add(entries):
    path = SRC / "sitemap.xml"
    doc = path.read_text(encoding="utf-8")
    blocks = []
    for en_slug, ar_slug, priority in entries:
        for lang, slug in (("en", en_slug), ("ar", ar_slug)):
            if f"<loc>{BASE}{slug}</loc>" in doc:
                continue
            blocks.append(
                "  <url>\n    <loc>%s%s</loc>\n"
                '    <xhtml:link rel="alternate" hreflang="en" href="%s%s"/>\n'
                '    <xhtml:link rel="alternate" hreflang="ar" href="%s%s"/>\n'
                '    <xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>\n'
                "    <lastmod>%s</lastmod>\n    <changefreq>monthly</changefreq>\n"
                "    <priority>%s</priority>\n  </url>\n"
                % (BASE, slug, BASE, en_slug, BASE, ar_slug, BASE, en_slug, TODAY, priority))
    if blocks:
        doc = doc.replace("</urlset>", "".join(blocks) + "</urlset>")
        path.write_text(doc, encoding="utf-8")
    return len(blocks)


def main():
    written = []
    for lang in ("en", "ar"):
        c = BULK[lang]
        page = shell(lang, "tool", c["slugs"], c["title"], c["desc"], bulk_main(c),
                     scripts=c["script"])
        out = SRC / ((c["slugs"]["en"] if lang == "en" else c["slugs"]["ar"]).lstrip("/") + ".html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        written.append(out.relative_to(ROOT))

    for lang in ("en", "ar"):
        c = GUIDE[lang]
        tool_href = BULK[lang]["slugs"][lang]
        tool_label = "Open the bulk generator" if lang == "en" else "افتح المولد بالجملة"
        body = BULK_GUIDE_EN if lang == "en" else BULK_GUIDE_AR
        page = shell(lang, "guide", c["slugs"], c["title"], c["desc"],
                     guide_main(c, tool_href, tool_label, body))
        out = SRC / ((c["slugs"]["en"] if lang == "en" else c["slugs"]["ar"]).lstrip("/") + ".html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        written.append(out.relative_to(ROOT))

    for rel in add_home_cards():
        print("homepage card added:", rel)

    added = sitemap_add([
        (BULK["en"]["slugs"]["en"], BULK["en"]["slugs"]["ar"], "0.8"),
        (GUIDE["en"]["slugs"]["en"], GUIDE["en"]["slugs"]["ar"], "0.6"),
    ])
    for path in written:
        print("wrote", path)
    print(f"sitemap: {added} new url entries")


if __name__ == "__main__":
    main()
