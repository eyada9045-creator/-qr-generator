#!/usr/bin/env python3
"""Builds the client-side tool pages that are not one of the 20 generators.

Each tool reuses the shared page shell (head, header, footer, cookie banner) by
reading a page the generator/guide builders already produced, then swaps only
the <main> content, the head metadata and the scripts. That keeps navigation,
design tokens and the consent logic identical to the rest of the site, with no
duplicated markup to drift.

The same run also writes the homepage cards for these tools and their sitemap
entries, so adding a tool means adding one entry to PAGES and one to GUIDES.

Run after the other builders and before build_site.py (which rewrites origins
and hashes):
    python3 .tools/build_guides.py
    python3 .tools/build_generators.py
    python3 tools/build_new_tools.py
    python3 tools/inline_tools_css.py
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
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_site import SITE_ORIGIN as BASE  # the site URL lives in one place
from deep_content import GUIDE_DEEP, TOOL_DEEP, faq_ld  # long-form sections, kept in one file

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


def crumbs_html(c):
    return " / ".join('<a href="%s">%s</a>' % (href, html.escape(text)) for text, href in c["crumb"])


def steps_html(steps):
    return "".join("<li>%s</li>" % html.escape(step) for step in steps)


def related_html(links):
    return "".join('<li><a href="%s">%s</a></li>' % (href, html.escape(text)) for text, href in links)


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

FRAME = {
    "en": {
        "slugs": {"en": "/framed-qr-code-generator", "ar": "/ar/framed-qr-code"},
        "title": "QR Code with Frame and \"Scan Me\" Text - PNG and SVG",
        "desc": ("Put your QR code in a frame with your own call to action, then download a print-ready PNG or a "
                 "crisp SVG. Free, no signup, and the code keeps its quiet zone so it still scans."),
        "h1": "QR code with a frame and a call to action",
        "lede": ("Choose a frame, type the words you want under the code and download a PNG for printing or an "
                 "SVG for a designer. The white border around the pattern is left alone, so the code still scans."),
        "crumb": [("QR Generator", "/"), ("Generators", "/#generators")],
        "head": "Design your code",
        "sub": "Edit the text and the frame; the preview updates as you type.",
        "content_label": "Link or text for the code",
        "content_ph": "https://example.com/menu",
        "content_hint": "A short address keeps the pattern simple and scans from further away.",
        "cta_label": "Call-to-action text",
        "cta_ph": "Scan me",
        "cta_hint": "Keep it short: three or four words read well at arm's length.",
        "style_label": "Frame style",
        "styles": [("band", "Bar below the code"), ("top", "Bar above the code"),
                   ("outline", "Thin outline"), ("split", "Split panel")],
        "note": ("The frame is drawn around the code, never on top of it. That white margin is part of what a "
                 "scanner reads, which is why a framed code still works where a decorated one fails."),
        "download_png": "Download PNG",
        "download_svg": "Download SVG",
        "preview": "Preview",
        "preview_alt": "Framed QR code preview with your call-to-action text",
        "steps": [
            "Paste the link or text the code should open.",
            "Pick a frame and type your call to action, for example Scan me or امسحني.",
            "Download the PNG for a home printer, or the SVG if a designer will scale it.",
        ],
        "steps_title": "Three steps",
        "links_title": "Related tools",
        "links": [("Same code without a frame", "/text-qr-code-generator"),
                  ("How big a printed code should be", "/guides/printed-qr-code-size-contrast-quiet-zone"),
                  ("Framed codes: guide", "/guides/framed-qr-code")],
        "guide": ("How to frame a QR code without breaking it", "/guides/framed-qr-code"),
        "script": '<script src="/js/frame.js"></script>',
    },
    "ar": {
        "slugs": {"en": "/framed-qr-code-generator", "ar": "/ar/framed-qr-code"},
        "title": "رمز QR بإطار ونص \"امسحني\" - PNG و SVG",
        "desc": ("ضع رمز QR داخل إطار مع عبارة من اختيارك، ثم نزّل صورة PNG جاهزة للطباعة أو ملف SVG واضح. "
                 "مجاني بلا تسجيل، ويحتفظ الرمز بالهامش الأبيض حوله فيبقى قابلًا للمسح."),
        "h1": "رمز QR بإطار وعبارة دعوة للمسح",
        "lede": ("اختر إطارًا واكتب العبارة التي تريدها أسفل الرمز، ثم نزّل PNG للطباعة أو SVG للمصمم. "
                 "الهامش الأبيض حول النمط يبقى كما هو، لذلك يظل الرمز قابلًا للمسح."),
        "crumb": [("مولد باركود QR", "/ar/"), ("المولدات", "/ar/#generators")],
        "head": "صمّم رمزك",
        "sub": "عدّل النص والإطار؛ تتحدث المعاينة أثناء الكتابة.",
        "content_label": "الرابط أو النص داخل الرمز",
        "content_ph": "https://example.com/menu",
        "content_hint": "العنوان القصير يبسّط النمط ويُمسح من مسافة أبعد.",
        "cta_label": "عبارة الدعوة للمسح",
        "cta_ph": "امسحني",
        "cta_hint": "اجعلها قصيرة: ثلاث أو أربع كلمات تُقرأ جيدًا من مسافة قريبة.",
        "style_label": "نمط الإطار",
        "styles": [("band", "شريط أسفل الرمز"), ("top", "شريط أعلى الرمز"),
                   ("outline", "إطار رفيع"), ("split", "لوحة مقسومة")],
        "note": ("يُرسم الإطار حول الرمز ولا يُرسم فوقه أبدًا. ذلك الهامش الأبيض جزء مما يقرأه الماسح، ولهذا "
                 "يعمل الرمز المؤطر حيث يفشل الرمز المزخرف."),
        "download_png": "تنزيل PNG",
        "download_svg": "تنزيل SVG",
        "preview": "المعاينة",
        "preview_alt": "معاينة رمز QR مؤطر مع عبارة الدعوة للمسح",
        "steps": [
            "الصق الرابط أو النص الذي يفتحه الرمز.",
            "اختر الإطار واكتب عبارتك، مثل امسحني أو Scan me.",
            "نزّل PNG لطابعة منزلية، أو SVG إن كان مصمم سيكبّر الصورة.",
        ],
        "steps_title": "ثلاث خطوات",
        "links_title": "أدوات ذات صلة",
        "links": [("الرمز نفسه بلا إطار", "/ar/text-qr-code"),
                  ("مقاس الرمز المطبوع المناسب", "/ar/guides/printed-qr-code-size-contrast-quiet-zone"),
                  ("دليل الإطارات: كيف تضيف إطارًا بلا إضرار", "/ar/guides/framed-qr-code")],
        "guide": ("كيف تضيف إطارًا إلى رمز QR دون أن يتعطل", "/ar/guides/framed-qr-code"),
        "script": '<script src="/js/frame.js"></script>',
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

FRAME_GUIDE = {
    "en": {
        "slugs": {"en": "/guides/framed-qr-code", "ar": "/ar/guides/framed-qr-code"},
        "title": "How to Frame a QR Code Without Breaking It - QR Generator",
        "desc": ("Which parts of a QR code a frame may cover, how much white space to keep around the pattern, "
                 "and why a thick border can stop a phone from reading it."),
        "h1": "How to frame a QR code without breaking it",
        "lede": ("A frame is safe as long as it stays outside the pattern and outside the white margin around it. "
                 "Move the border two millimetres inward and the same code stops scanning."),
    },
    "ar": {
        "slugs": {"en": "/guides/framed-qr-code", "ar": "/ar/guides/framed-qr-code"},
        "title": "كيف تضيف إطارًا إلى رمز QR دون أن يتعطل",
        "desc": ("أي أجزاء رمز QR يجوز أن يغطيها الإطار، وكم مساحة بيضاء تُترك حول النمط، ولماذا يُعطّل "
                 "الإطار السميك قراءة الرمز على الهاتف."),
        "h1": "كيف تضيف إطارًا إلى رمز QR دون أن يتعطل",
        "lede": ("الإطار آمن ما دام خارج النمط وخارج الهامش الأبيض حوله. حرّك الحدود مليمترين إلى الداخل "
                 "ويتوقف الرمز نفسه عن المسح."),
    },
}


def bulk_main(c):
    return f''' id="main">
  <div class="wrap section">
    <p class="guide-crumb">{crumbs_html(c)}</p>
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
    <ol class="guide-steps">{steps_html(c["steps"])}</ol>
  </section>

  <section class="wrap section" aria-labelledby="links-title">
    <h2 id="links-title">{html.escape(c["links_title"])}</h2>
    <ul class="related">{related_html(c["links"])}</ul>
  </section>
{c.get("deep", "")}</main>

'''


def frame_main(c):
    options = "".join('<option value="%s">%s</option>' % (value, html.escape(label))
                      for value, label in c["styles"])
    return f''' id="main">
  <div class="wrap section">
    <p class="guide-crumb">{crumbs_html(c)}</p>
    <h1>{html.escape(c["h1"])}</h1>
    <p class="guide-lede">{html.escape(c["lede"])}</p>
  </div>

  <section class="wrap section workspace" aria-labelledby="tool-title">
    <div class="card panel-card">
      <div class="panel-head">
        <span class="panel-icon" aria-hidden="true"><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="4" y="4" width="24" height="24" rx="4"/><path d="M10 10h5v5h-5zM18 10h4v4h-4zM10 18h4v4h-4zM18 18h4v4h-4z"/></svg></span>
        <div class="panel-heading">
          <h2 id="tool-title">{html.escape(c["head"])}</h2>
          <p>{html.escape(c["sub"])}</p>
        </div>
      </div>
      <form class="panel-body" id="frame-form" novalidate>
        <div class="field field-full">
          <label class="label" for="frame-content">{html.escape(c["content_label"])}</label>
          <input class="input" id="frame-content" type="text" value="https://example.com/menu" spellcheck="false" autocapitalize="off" autocomplete="off" placeholder="{html.escape(c["content_ph"], quote=True)}">
          <p class="hint">{html.escape(c["content_hint"])}</p>
        </div>
        <div class="field">
          <label class="label" for="frame-text">{html.escape(c["cta_label"])}</label>
          <input class="input" id="frame-text" type="text" maxlength="28" value="{html.escape(c["cta_ph"])}" autocomplete="off">
          <p class="hint">{html.escape(c["cta_hint"])}</p>
        </div>
        <div class="field">
          <label class="label" for="frame-style">{html.escape(c["style_label"])}</label>
          <select class="input" id="frame-style">{options}</select>
        </div>
        <p class="hint">{html.escape(c["note"])}</p>
      </form>
      <div class="btn-row">
        <button class="btn btn-primary" id="frame-png" type="button" disabled>{html.escape(c["download_png"])}</button>
        <button class="btn btn-ghost" id="frame-svg" type="button" disabled>{html.escape(c["download_svg"])}</button>
      </div>
      <p class="status" id="frame-status" role="status" aria-live="polite"></p>
    </div>

    <div class="card frame-preview-card">
      <div class="panel-head">
        <div class="panel-heading">
          <h2>{html.escape(c["preview"])}</h2>
        </div>
      </div>
      <div class="frame-preview-wrap">
        <canvas class="frame-preview" id="frame-preview" width="1200" height="1432" role="img" aria-label="{html.escape(c["preview_alt"], quote=True)}"></canvas>
      </div>
    </div>
  </section>

  <section class="wrap section" aria-labelledby="steps-title">
    <h2 id="steps-title">{html.escape(c["steps_title"])}</h2>
    <ol class="guide-steps">{steps_html(c["steps"])}</ol>
  </section>

  <section class="wrap section" aria-labelledby="links-title">
    <h2 id="links-title">{html.escape(c["links_title"])}</h2>
    <ul class="related">{related_html(c["links"])}</ul>
  </section>
{c.get("deep", "")}</main>

'''


def guide_main(c, tool_href, tool_label, extra, guides_href="/guides/", home_href="/"):
    return f''' id="main" class="wrap legal-page">
  <article class="legal-card guide-page">
    <p class="guide-crumb"><a href="{home_href}">QR Generator</a> / <a href="{guides_href}">Guides</a></p>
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

FRAME_GUIDE_EN = """
    <h2 id="quiet">The part a frame must not cover</h2>
    <p>Every QR code carries a white margin called the quiet zone: four modules wide on all sides. A scanner uses
    it to find where the pattern starts and ends. Cover it with a border, a photo or a caption and the same code
    that scanned on screen will refuse to scan on paper.</p>
    <p>So a frame has to sit <em>outside</em> that margin. In practice: leave the width of four small squares of
    white on every side, then start the border. If you have to crop, crop the frame, never the code.</p>

    <h2 id="types">Frames that survive printing</h2>
    <ul>
      <li><strong>Text under the code.</strong> The safest of all: a line reading Scan me below the pattern, with
      nothing touching the code itself. This is what the <a href="/framed-qr-code-generator">framed generator</a>
      makes by default.</li>
      <li><strong>Bars and panels.</strong> A solid colour band above or below works equally well, as long as the
      band stops before the white margin. Keep the text on that band high-contrast.</li>
      <li><strong>Thin outlines.</strong> Fine, but only outside the margin; an outline drawn tight around the
      black squares can merge with the finder patterns and confuse a scanner.</li>
      <li><strong>Avoid.</strong> Logos and arrows inside the code, heavy shadows across it, and gradients that
      make the dark modules lighter than the light ones.</li>
    </ul>

    <h2 id="size">Size, colour and contrast</h2>
    <p>Print the code at least 20 mm wide and keep the frame small enough that the code still fits the card. Dark
    modules on a light background is the rule, and a contrast ratio above 4.5:1 is a reasonable target; teal on
    white and black on white both pass comfortably.</p>
    <p>One more thing worth checking: the call to action has to make sense on its own. "Scan me" on a table card
    and "Scan me" on a shop window are read by the same person in different moods; add the smallest hint of what
    happens next when there is room for it.</p>

    <p><a href="/framed-qr-code-generator">Open the framed QR generator</a>, or read
    <a href="/guides/printed-qr-code-size-contrast-quiet-zone">the print-size guide</a> before you send anything
    to a printer.</p>
"""

FRAME_GUIDE_AR = """
    <h2 id="quiet">الجزء الذي لا يجوز أن يغطيه الإطار</h2>
    <p>يحمل كل رمز QR هامشًا أبيض يُسمى منطقة الهدوء، عرضه أربع وحدات من كل جهة. يستخدمه الماسح ليعرف أين يبدأ
    النمط وأين ينتهي. غطِّه بإطار أو صورة أو عبارة، ويرفض الرمز نفسه المسح على الورق بعد أن كان يُمسح على الشاشة.</p>
    <p>لذلك يجب أن يقع الإطار <em>خارج</em> ذلك الهامش. عمليًا: اترك عرض أربعة مربعات صغيرة بيضاء من كل جهة،
    ثم ابدأ الإطار. وإن اضطررت إلى الاقتصاص فاقتصّ من الإطار ولا تقتصّ من الرمز أبدًا.</p>

    <h2 id="types">إطارات تصمد أمام الطباعة</h2>
    <ul>
      <li><strong>نص أسفل الرمز.</strong> الأكثر أمانًا: سطر يقرأ «امسحني» تحت النمط دون أن يلمس الرمز.
      هذا ما ينشئه <a href="/ar/framed-qr-code">مولد الإطارات</a> افتراضيًا.</li>
      <li><strong>الأشرطة واللوحات.</strong> شريط لون صلب أعلى الرمز أو أسفله يعمل جيدًا أيضًا، بشرط أن يتوقف
      قبل الهامش الأبيض، وأن يكون نصه عالي التباين.</li>
      <li><strong>الإطارات الرفيعة.</strong> مقبولة إن بقيت خارج الهامش؛ أما الإطار الملاصق للمربعات السوداء فقد
      يندمج مع أنماط التحديد ويُربك الماسح.</li>
      <li><strong>ما يُتجنّب.</strong> الشعارات والأسهم داخل الرمز، والظلال الثقيلة فوقه، والتدرجات التي تجعل
      الوحدات الغامقة أفتح من الفاتحة.</li>
    </ul>

    <h2 id="size">المقاس واللون والتباين</h2>
    <p>اطبع الرمز بعرض 20 مم على الأقل، وأبقِ الإطار صغيرًا بما يكفي ليتسع الرمز في البطاقة. القاعدة: وحدات
    غامقة على خلفية فاتحة، ونسبة تباين أعلى من 4.5:1 هدف معقول؛ الأخضر المزرق على الأبيض والأسود على الأبيض
    يجتازانها بسهولة.</p>
    <p>وهناك ما يستحق التحقق: يجب أن تكون عبارة الدعوة مفهومة بذاتها. «امسحني» على بطاقة طاولة و«امسحني» على
    واجهة متجر يقرأها الشخص نفسه في حالتين مختلفتين؛ أضف تلميحًا صغيرًا لما يحدث بعد المسح إن وُجد متسع.</p>

    <p><a href="/ar/framed-qr-code">افتح مولد الرموز المؤطرة</a>، أو اقرأ
    <a href="/ar/guides/printed-qr-code-size-contrast-quiet-zone">دليل مقاس الطباعة والتباين</a> قبل أن ترسل
    شيئًا إلى المطبعة.</p>
"""

# ---------------------------------------------------------------- homepage

START = "<!-- new tools:start -->"
END = "<!-- new tools:end -->"
LEGACY = "<!-- new tools: bulk -->"

BULK_ICON = ('<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
             '<rect x="4" y="4" width="9" height="9" rx="2"/><rect x="19" y="4" width="9" height="9" rx="2"/>'
             '<rect x="4" y="19" width="9" height="9" rx="2"/><path d="M19 19h4v4h-4zM25 25h3M19 26h3v2"/></svg>')
FRAME_ICON = ('<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
              '<rect x="3" y="3" width="26" height="26" rx="4"/><path d="M10 10h5v5h-5zM18 10h4v4h-4zM10 18h4v4h-4z"/>'
              '<path d="M9 25h14"/></svg>')

CARDS = [
    {"href": {"en": "/bulk-qr-code-generator", "ar": "/ar/bulk-qr-code"},
     "icon": BULK_ICON,
     "name": {"en": "Bulk codes", "ar": "رموز بالجملة"},
     "desc": {"en": "Up to 100 codes, one ZIP", "ar": "حتى 100 رمز في ملف ZIP"}},
    {"href": {"en": "/framed-qr-code-generator", "ar": "/ar/framed-qr-code"},
     "icon": FRAME_ICON,
     "name": {"en": "Framed codes", "ar": "رموز بإطار"},
     "desc": {"en": "Frame and \"Scan me\" text", "ar": "إطار وعبارة «امسحني»"}},
]

HOME_HEAD = {
    "en": ("More tools", "Batch codes and print-ready helpers. Same engine, same privacy: "
                         "everything is made in your browser."),
    "ar": ("أدوات أخرى", "رموز بالجملة وأدوات جاهزة للطباعة. المحرك نفسه والخصوصية نفسها: "
                         "كل شيء يُنشأ في متصفحك."),
}


def card_section(lang):
    cards = []
    for card in CARDS:
        cards.append(
            '      <a class="tool-card" href="%s">\n'
            '        <span class="t-icon">%s</span>\n'
            '        <span><span class="t-name">%s</span><span class="t-desc">%s</span></span>\n'
            '      </a>\n'
            % (card["href"][lang], card["icon"],
               html.escape(card["name"][lang]), html.escape(card["desc"][lang])))
    head, sub = HOME_HEAD[lang]
    body = ('  <section class="wrap section" id="tools" aria-labelledby="tools-title">\n'
            '    <div class="section-head">\n'
            '      <h2 id="tools-title">%s</h2>\n'
            '      <p>%s</p>\n'
            '    </div>\n'
            '    <div class="tool-grid">\n%s    </div>\n'
            '  </section>\n  ' % (html.escape(head), html.escape(sub), "".join(cards)))
    return START + '\n' + body + END + '\n\n'


def add_home_cards():
    """Put the cards on the homepage without touching the generated tool grid."""
    added = []
    for lang, rel in (("en", "index.html"), ("ar", "ar/index.html")):
        path = SRC / rel
        doc = path.read_text(encoding="utf-8")
        block = card_section(lang)
        if START in doc and END in doc:
            pre, rest = doc.split(START, 1)
            _, post = rest.split(END, 1)
            new = pre + block + post.lstrip("\n")
        elif LEGACY in doc:
            pre, rest = doc.split(LEGACY, 1)
            cut = rest.index("</section>") + len("</section>")
            new = pre + block + rest[cut:].lstrip("\n")
        else:
            anchor = '<div class="tool-grid" id="tool-grid"></div>'
            if anchor not in doc:
                raise SystemExit(f"{rel}: tool grid not found")
            new = doc.replace(anchor + "\n  </section>\n",
                              anchor + "\n  </section>\n\n" + block, 1)
        if new != doc:
            path.write_text(new, encoding="utf-8")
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
            # The sitemap schema declares <url> as an ordered sequence:
            # loc, lastmod, changefreq, priority, then extension elements such as
            # xhtml:link. Google's parser enforces that order and rejects the
            # whole file when it is wrong, so the alternates go last.
            blocks.append(
                "  <url>\n    <loc>%s%s</loc>\n"
                "    <lastmod>%s</lastmod>\n    <changefreq>monthly</changefreq>\n"
                "    <priority>%s</priority>\n"
                '    <xhtml:link rel="alternate" hreflang="en" href="%s%s"/>\n'
                '    <xhtml:link rel="alternate" hreflang="ar" href="%s%s"/>\n'
                '    <xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>\n'
                "  </url>\n"
                % (BASE, slug, TODAY, priority, BASE, en_slug, BASE, ar_slug, BASE, en_slug))
    if blocks:
        doc = doc.replace("</urlset>", "".join(blocks) + "</urlset>")
        path.write_text(doc, encoding="utf-8")
    return len(blocks)


# ---------------------------------------------------------------- build

PAGES = [
    ("bulk", BULK, bulk_main),
    ("frame", FRAME, frame_main),
]

GUIDES = [
    {"key": "bulk", "tool": BULK, "cfg": GUIDE,
     "body": {"en": BULK_GUIDE_EN, "ar": BULK_GUIDE_AR},
     "label": {"en": "Open the bulk generator", "ar": "افتح المولد بالجملة"}},
    {"key": "frame", "tool": FRAME, "cfg": FRAME_GUIDE,
     "body": {"en": FRAME_GUIDE_EN, "ar": FRAME_GUIDE_AR},
     "label": {"en": "Open the framed QR generator", "ar": "افتح مولد الرموز المؤطرة"}},
]


def main():
    written = []
    for key, cfg, builder in PAGES:
        for lang in ("en", "ar"):
            c = dict(cfg[lang])
            deep = TOOL_DEEP.get((key, lang), {})
            c["deep"] = deep.get("html", "")
            page = shell(lang, "tool", c["slugs"], c["title"], c["desc"], builder(c),
                         extra_head=faq_ld(deep["faq"]) if deep.get("faq") else "",
                         scripts=c["script"])
            out = SRC / ((c["slugs"]["en"] if lang == "en" else c["slugs"]["ar"]).lstrip("/") + ".html")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page, encoding="utf-8")
            written.append(out.relative_to(ROOT))

    for guide in GUIDES:
        for lang in ("en", "ar"):
            c = guide["cfg"][lang]
            tool_href = guide["tool"][lang]["slugs"][lang]
            deep = GUIDE_DEEP.get((guide["key"], lang), {})
            page = shell(lang, "guide", c["slugs"], c["title"], c["desc"],
                         guide_main(c, tool_href, guide["label"][lang],
                                    guide["body"][lang] + deep.get("html", ""),
                                    "/guides/" if lang == "en" else "/ar/guides/",
                                    "/" if lang == "en" else "/ar/"),
                         extra_head=faq_ld(deep["faq"]) if deep.get("faq") else "")
            out = SRC / ((c["slugs"]["en"] if lang == "en" else c["slugs"]["ar"]).lstrip("/") + ".html")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(page, encoding="utf-8")
            written.append(out.relative_to(ROOT))

    for rel in add_home_cards():
        print("homepage cards updated:", rel)

    entries = []
    for key, cfg, builder in PAGES:
        entries.append((cfg["en"]["slugs"]["en"], cfg["en"]["slugs"]["ar"], "0.8"))
    for guide in GUIDES:
        entries.append((guide["cfg"]["en"]["slugs"]["en"], guide["cfg"]["en"]["slugs"]["ar"], "0.6"))
    added = sitemap_add(entries)
    for path in written:
        print("wrote", path)
    print(f"sitemap: {added} new url entries")


if __name__ == "__main__":
    main()
