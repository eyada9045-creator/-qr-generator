#!/usr/bin/env python3
"""Builds the printable A4 card tool (a second tool module).

The page shell, the guide layout, the homepage card block and the sitemap writer
all live in tools/build_new_tools.py; this module only adds the printable card's
own content and reuses those helpers, so the design system still has exactly one
implementation.

Run after tools/build_new_tools.py (which rebuilds the homepage card section)
and before build_site.py:
    python3 tools/build_new_tools.py
    python3 tools/build_print_card.py
    python3 tools/inline_tools_css.py
    python3 build_site.py
"""
import html
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from build_new_tools import (END, ROOT as PROJECT, SRC,  # noqa: E402
                             guide_main, shell, sitemap_add)
from deep_content import GUIDE_DEEP, TOOL_DEEP, faq_ld  # noqa: E402


PRINT = {
    "en": {
        "slugs": {"en": "/printable-qr-card", "ar": "/ar/printable-qr-card"},
        "title": "Printable QR Card - A4 Wi-Fi Card and Table Tent, Free",
        "desc": ("Make a print-ready A4 card with a QR code, a title and a line of text: a Wi-Fi card for guests "
                 "or a restaurant table card. English and Arabic, saved as a PDF in your browser."),
        "h1": "Printable QR card for A4",
        "lede": ("A Wi-Fi card for guests or a table card for a restaurant, on one A4 page with your own title and "
                 "line of text. Type the details, check the preview, then save the PDF and print it at Actual size."),
        "crumb": [("QR Generator", "/"), ("Generators", "/#generators")],
        "head": "Your card",
        "sub": "The code, the title and the line of text are all on the page.",
        "kind_label": "Card type",
        "kinds": [("wifi", "Wi-Fi card"), ("menu", "Restaurant table card")],
        "ssid_label": "Network name (SSID)",
        "ssid_ph": "Cafe Guest",
        "pass_label": "Password",
        "pass_ph": "Optional for an open network",
        "security_label": "Security",
        "security": [("WPA", "WPA / WPA2"), ("WEP", "WEP"), ("nopass", "Open network")],
        "link_label": "Menu link",
        "link_ph": "https://example.com/menu",
        "title_label": "Card title",
        "title_ph": "Wi-Fi",
        "line_label": "Line under the title",
        "line_ph": "Scan to join the network",
        "download": "Download A4 PDF",
        "preview": "A4 preview",
        "preview_alt": "Preview of the printable A4 card with its QR code",
        "note": ("The page is A4 (210 x 297 mm) and the code prints 100 mm wide, wide enough to scan across a "
                 "table. Print at Actual size, not Fit to page, or the code shrinks with the paper."),
        "steps": [
            "Choose a Wi-Fi card or a table card and fill in the details.",
            "Write the title and the line of text, in English or Arabic.",
            "Save the PDF and print it at Actual size. One card per page, so trim or fold it as a tent.",
        ],
        "steps_title": "Three steps",
        "links_title": "Related tools",
        "links": [("Wi-Fi QR code on its own", "/wifi-qr-code-generator"),
                  ("Framed code with a call to action", "/framed-qr-code-generator"),
                  ("Printing guide: size, contrast, quiet zone", "/guides/printed-qr-code-size-contrast-quiet-zone")],
        "script": '<script src="/js/print.js"></script>',
    },
    "ar": {
        "slugs": {"en": "/printable-qr-card", "ar": "/ar/printable-qr-card"},
        "title": "بطاقة QR للطباعة - بطاقة Wi-Fi وبطاقة طاولة بحجم A4",
        "desc": ("أنشئ بطاقة A4 جاهزة للطباعة مع رمز QR وعنوان وسطر نصي: بطاقة Wi-Fi للزوار أو بطاقة طاولة "
                 "لمطعمك. بالعربية والإنجليزية، وتُحفظ كملف PDF داخل متصفحك."),
        "h1": "بطاقة QR للطباعة بحجم A4",
        "lede": ("بطاقة Wi-Fi للزوار أو بطاقة طاولة للمطعم، في صفحة A4 واحدة بعنوانك وسطرك النصي. اكتب البيانات، "
                 "راجع المعاينة، ثم احفظ ملف PDF واطبعه على مقاس «الحجم الفعلي»."),
        "crumb": [("مولد باركود QR", "/ar/"), ("المولدات", "/ar/#generators")],
        "head": "بطاقتك",
        "sub": "الرمز والعنوان والسطر النصي جميعها على الصفحة.",
        "kind_label": "نوع البطاقة",
        "kinds": [("wifi", "بطاقة Wi-Fi"), ("menu", "بطاقة طاولة في مطعم")],
        "ssid_label": "اسم الشبكة (SSID)",
        "ssid_ph": "ضيوف المقهى",
        "pass_label": "كلمة المرور",
        "pass_ph": "اتركها فارغة للشبكة المفتوحة",
        "security_label": "التأمين",
        "security": [("WPA", "WPA / WPA2"), ("WEP", "WEP"), ("nopass", "شبكة مفتوحة")],
        "link_label": "رابط القائمة",
        "link_ph": "https://example.com/menu",
        "title_label": "عنوان البطاقة",
        "title_ph": "شبكة Wi-Fi",
        "line_label": "السطر أسفل العنوان",
        "line_ph": "امسح للانضمام إلى الشبكة",
        "download": "تنزيل ملف A4 بصيغة PDF",
        "preview": "معاينة A4",
        "preview_alt": "معاينة البطاقة المطبوعة بحجم A4 مع رمز QR",
        "note": ("الصفحة بمقاس A4 (210 × 297 مم) ويُطبع الرمز بعرض 100 مم، وهو ما يكفي للمسح من الطرف الآخر "
                 "للطاولة. اطبع على «الحجم الفعلي» لا «ملاءمة الصفحة»، وإلا صغر الرمز مع الورق."),
        "steps": [
            "اختر بطاقة Wi-Fi أو بطاقة طاولة واملأ البيانات.",
            "اكتب العنوان والسطر النصي، بالعربية أو الإنجليزية.",
            "احفظ ملف PDF واطبعه على الحجم الفعلي. بطاقة واحدة في الصفحة، فاقصها أو اثنها على شكل مثلث.",
        ],
        "steps_title": "ثلاث خطوات",
        "links_title": "أدوات ذات صلة",
        "links": [("رمز Wi-Fi وحده", "/ar/wifi-qr-code"),
                  ("رمز مؤطر مع عبارة دعوة", "/ar/framed-qr-code"),
                  ("دليل الطباعة: المقاس والتباين والهامش", "/ar/guides/printed-qr-code-size-contrast-quiet-zone")],
        "script": '<script src="/js/print.js"></script>',
    },
}

PRINT_GUIDE = {
    "en": {
        "slugs": {"en": "/guides/printable-qr-card", "ar": "/ar/guides/printable-qr-card"},
        "title": "Printable QR Cards: Paper, Size and Folding - QR Generator",
        "desc": ("How to print a QR card for a table or a guest Wi-Fi network: paper weight, the size the code "
                 "needs, where to fold a table tent, and what to write under the code."),
        "h1": "Printable QR cards: paper, size and folding",
        "lede": ("A card that scans while it lies flat still fails on a table: it curls, smudges at the corners, "
                 "and stands at an angle to the phone. Three choices fix all of that before you print."),
    },
    "ar": {
        "slugs": {"en": "/guides/printable-qr-card", "ar": "/ar/guides/printable-qr-card"},
        "title": "بطاقات QR للطباعة: الورق والمقاس والثني",
        "desc": ("كيف تطبع بطاقة QR لطاولة أو لشبكة Wi-Fi للزوار: ثقل الورق، والمقاس الذي يحتاجه الرمز، ومكان "
                 "ثني بطاقة الطاولة، وما تكتبه أسفل الرمز."),
        "h1": "بطاقات QR للطباعة: الورق والمقاس والثني",
        "lede": ("البطاقة التي تُمسح وهي مسطحة قد تفشل على الطاولة: تتقوّس، وتتلطخ حوافها، وتقف بزاوية أمام "
                 "الهاتف. ثلاثة قرارات تحل ذلك قبل الطباعة."),
    },
}

CARD = {
    "href": {"en": "/printable-qr-card", "ar": "/ar/printable-qr-card"},
    "icon": ('<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
             '<path d="M9 4h9l5 5v19H9z"/><path d="M18 4v5h5"/>'
             '<path d="M13 14h4v4h-4zM20 14h2M13 21h2M19 21h3v3h-3z"/></svg>'),
    "name": {"en": "Printable cards", "ar": "بطاقات للطباعة"},
    "desc": {"en": "A4 Wi-Fi and table cards", "ar": "بطاقات Wi-Fi وطاولة بحجم A4"},
}


def print_main(c):
    kinds = "".join('<option value="%s">%s</option>' % (value, html.escape(label))
                    for value, label in c["kinds"])
    security = "".join('<option value="%s">%s</option>' % (value, html.escape(label))
                       for value, label in c["security"])
    steps = "".join("<li>%s</li>" % html.escape(step) for step in c["steps"])
    links = "".join('<li><a href="%s">%s</a></li>' % (href, html.escape(text))
                    for text, href in c["links"])
    crumbs = " / ".join('<a href="%s">%s</a>' % (href, html.escape(text))
                        for text, href in c["crumb"])
    return f''' id="main">
  <div class="wrap section">
    <p class="guide-crumb">{crumbs}</p>
    <h1>{html.escape(c["h1"])}</h1>
    <p class="guide-lede">{html.escape(c["lede"])}</p>
  </div>

  <section class="wrap section workspace" aria-labelledby="tool-title">
    <div class="card panel-card">
      <div class="panel-head">
        <span class="panel-icon" aria-hidden="true"><svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M8 3h11l5 5v21H8z"/><path d="M19 3v5h5"/><path d="M12 14h4v4h-4zM20 14h2M12 21h2M19 21h3v3h-3z"/></svg></span>
        <div class="panel-heading">
          <h2 id="tool-title">{html.escape(c["head"])}</h2>
          <p>{html.escape(c["sub"])}</p>
        </div>
      </div>
      <form class="panel-body" id="print-form" novalidate>
        <div class="field field-full">
          <label class="label" for="print-kind">{html.escape(c["kind_label"])}</label>
          <select class="input" id="print-kind">{kinds}</select>
        </div>
        <div class="print-fields" id="print-wifi">
          <div class="field">
            <label class="label" for="print-ssid">{html.escape(c["ssid_label"])}</label>
            <input class="input" id="print-ssid" type="text" value="Cafe Guest" spellcheck="false" autocapitalize="off" autocomplete="off" placeholder="{html.escape(c["ssid_ph"], quote=True)}">
          </div>
          <div class="field">
            <label class="label" for="print-pass">{html.escape(c["pass_label"])}</label>
            <input class="input" id="print-pass" type="text" spellcheck="false" autocapitalize="off" autocomplete="off" placeholder="{html.escape(c["pass_ph"], quote=True)}">
          </div>
          <div class="field field-full">
            <label class="label" for="print-security">{html.escape(c["security_label"])}</label>
            <select class="input" id="print-security">{security}</select>
          </div>
        </div>
        <div class="print-fields" id="print-menu" hidden>
          <div class="field field-full">
            <label class="label" for="print-link">{html.escape(c["link_label"])}</label>
            <input class="input" id="print-link" type="url" value="https://example.com/menu" spellcheck="false" autocapitalize="off" autocomplete="off" placeholder="{html.escape(c["link_ph"], quote=True)}">
          </div>
        </div>
        <div class="field">
          <label class="label" for="print-title">{html.escape(c["title_label"])}</label>
          <input class="input" id="print-title" type="text" maxlength="40" autocomplete="off" placeholder="{html.escape(c["title_ph"], quote=True)}">
        </div>
        <div class="field">
          <label class="label" for="print-line">{html.escape(c["line_label"])}</label>
          <input class="input" id="print-line" type="text" maxlength="60" autocomplete="off" placeholder="{html.escape(c["line_ph"], quote=True)}">
        </div>
        <p class="hint">{html.escape(c["note"])}</p>
      </form>
      <div class="btn-row">
        <button class="btn btn-primary" id="print-pdf" type="button" disabled>{html.escape(c["download"])}</button>
      </div>
      <p class="status" id="print-status" role="status" aria-live="polite"></p>
    </div>

    <div class="card print-preview-card">
      <div class="panel-head">
        <div class="panel-heading">
          <h2>{html.escape(c["preview"])}</h2>
        </div>
      </div>
      <div class="print-preview-wrap">
        <canvas class="print-preview" id="print-preview" width="1800" height="2545" role="img" aria-label="{html.escape(c["preview_alt"], quote=True)}"></canvas>
      </div>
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
{c.get("deep", "")}</main>

'''


PRINT_GUIDE_EN = """
    <h2 id="paper">Paper and folding</h2>
    <p>A table tent is a sheet folded once, standing on a short edge. Fold 160 g/m² card stock and it stays
    upright; fold ordinary 80 g/m² paper and the code tilts away from every phone that tries to read it. If the
    card will sit flat instead, 120 g/m² is enough.</p>
    <p>One practical trick: print the card twice, once for each face, and fold so the code appears on both sides
    of the tent. A guest sitting on either side then has a code facing them, and nobody has to spin the card.</p>

    <h2 id="size">The size that actually scans</h2>
    <p>On an A4 page the code should be 80 to 100 mm wide for a card read from across a table. Below 50 mm a phone
    needs to come close and the card stops being self-service. The <a href="/printable-qr-card">card maker</a>
    prints the code at 100 mm, which leaves room for a title above and a line of text below.</p>
    <p>Print at Actual size rather than Fit to page. Fitting shrinks the whole page by a few percent, and that is
    exactly the margin that turns a comfortable code into a marginal one.</p>

    <h2 id="copy">What to write on the card</h2>
    <p>Two lines is enough: what the code opens, and what the person gets. "Our menu — scan to see today's dishes"
    tells a guest more than a bare Scan me. On a Wi-Fi card, print the network name and the password under the
    code as well: a guest whose camera refuses to focus can still type them.</p>
    <p>Finally, keep the card clean. Laminating a table card in a café is worth the two minutes: it survives
    spilled coffee, and the reflection from a matte pouch is far easier for a phone than a glossy one.</p>

    <p><a href="/printable-qr-card">Open the printable card maker</a>, or read
    <a href="/guides/printed-qr-code-size-contrast-quiet-zone">the print-size guide</a> for the numbers behind
    these sizes.</p>
"""

PRINT_GUIDE_AR = """
    <h2 id="paper">الورق والثني</h2>
    <p>بطاقة الطاولة ورقة تُثنى مرة واحدة وتقف على حرفها القصير. اثنِ ورقًا مقوى بوزن 160 جم/م² فيبقى واقفًا؛
    أما ورق 80 جم/م² العادي فيميل بالرمز بعيدًا عن كل هاتف يحاول قراءته. وإن كانت البطاقة ستوضع مسطحة فيكفي
    120 جم/م².</p>
    <p>حيلة عملية: اطبع البطاقة مرتين، وجهًا لكل طبعة، واثنها بحيث يظهر الرمز على وجهي المثلث. بهذا يجد الضيف
    رمزًا في مواجهته أيًا كان الجانب الذي يجلس إليه، ولا يحتاج أحد إلى تدوير البطاقة.</p>

    <h2 id="size">المقاس الذي يُمسح فعلًا</h2>
    <p>في صفحة A4 يجب أن يكون عرض الرمز بين 80 و100 مم لبطاقة تُقرأ من الطرف الآخر للطاولة. وتحت 50 مم يحتاج
    الهاتف إلى الاقتراب فتفقد البطاقة فائدتها. يصنع <a href="/ar/printable-qr-card">صانع البطاقات</a> الرمز
    بعرض 100 مم، ويترك متسعًا لعنوان أعلى وسطر نصي أسفل.</p>
    <p>اطبع على «الحجم الفعلي» لا «ملاءمة الصفحة». الملاءمة تصغّر الصفحة كلها ببضعة بالمئة، وهذا بالضبط الهامش
    الذي يحول رمزًا مريحًا إلى رمز حدّي.</p>

    <h2 id="copy">ماذا تكتب على البطاقة</h2>
    <p>سطران يكفيان: ماذا يفتح الرمز، وماذا يحصل عليه الشخص. «قائمتنا — امسح لترى أطباق اليوم» تقول للضيف أكثر
    من «امسحني» وحدها. وفي بطاقة Wi-Fi اطبع اسم الشبكة وكلمة المرور أسفل الرمز أيضًا: الضيف الذي ترفض كاميراه
    التركيز يستطيع كتابتهما بيده.</p>
    <p>وأخيرًا أبقِ البطاقة نظيفة. تغليف بطاقة الطاولة في مقهى يستحق الدقيقتين: يحميها من انسكاب القهوة، وانعكاس
    الغلاف المطفي أسهل على الهاتف بكثير من اللامع.</p>

    <p><a href="/ar/printable-qr-card">افتح صانع البطاقات للطباعة</a>، أو اقرأ
    <a href="/ar/guides/printed-qr-code-size-contrast-quiet-zone">دليل مقاس الطباعة</a> لمعرفة أرقام هذه
    المقاسات.</p>
"""

READER_SCRIPT = '<script defer src="/js/reader-paste.js"></script>'


def add_card(lang, rel):
    """Append one card to the homepage tools grid built by build_new_tools.py."""
    path = SRC / rel
    doc = path.read_text(encoding="utf-8")
    if CARD["href"][lang] in doc:
        return False
    end = doc.find(END)
    if end == -1:
        raise SystemExit(f"{rel}: homepage card markers missing")
    section_close = doc.rfind("</section>", 0, end)
    grid_close = doc.rfind("</div>", 0, section_close)
    if grid_close == -1:
        raise SystemExit(f"{rel}: tools grid not found")
    card = ('      <a class="tool-card" href="%s">\n'
            '        <span class="t-icon">%s</span>\n'
            '        <span><span class="t-name">%s</span><span class="t-desc">%s</span></span>\n'
            '      </a>\n'
            % (CARD["href"][lang], CARD["icon"],
               html.escape(CARD["name"][lang]), html.escape(CARD["desc"][lang])))
    path.write_text(doc[:grid_close] + card + doc[grid_close:], encoding="utf-8")
    return True


def add_reader_paste():
    """The reader lives on the home page; its paste shortcut ships as its own
    small script, wired at build time so the page source stays as it is."""
    added = []
    for rel in ("index.html", "ar/index.html"):
        path = SRC / rel
        doc = path.read_text(encoding="utf-8")
        if "reader-paste.js" in doc:
            continue
        if "</body>" not in doc:
            raise SystemExit(f"{rel}: no closing body tag")
        path.write_text(doc.replace("</body>", READER_SCRIPT + "\n</body>", 1), encoding="utf-8")
        added.append(rel)
    return added


def main():
    written = []
    for lang in ("en", "ar"):
        c = dict(PRINT[lang])
        c["deep"] = TOOL_DEEP.get(("printable", lang), {}).get("html", "")
        page = shell(lang, "tool", c["slugs"], c["title"], c["desc"], print_main(c),
                     extra_head=faq_ld(TOOL_DEEP[("printable", lang)]["faq"]),
                     scripts=c["script"])
        out = SRC / ((c["slugs"]["en"] if lang == "en" else c["slugs"]["ar"]).lstrip("/") + ".html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        written.append(out.relative_to(PROJECT))

    bodies = {"en": PRINT_GUIDE_EN + GUIDE_DEEP[("printable", "en")]["html"],
              "ar": PRINT_GUIDE_AR + GUIDE_DEEP[("printable", "ar")]["html"]}
    labels = {"en": "Open the printable card maker", "ar": "افتح صانع البطاقات للطباعة"}
    for lang in ("en", "ar"):
        c = PRINT_GUIDE[lang]
        page = shell(lang, "guide", c["slugs"], c["title"], c["desc"],
                     guide_main(c, PRINT[lang]["slugs"][lang], labels[lang], bodies[lang],
                                "/guides/" if lang == "en" else "/ar/guides/",
                                "/" if lang == "en" else "/ar/"),
                     extra_head=faq_ld(GUIDE_DEEP[("printable", lang)]["faq"]))
        out = SRC / ((c["slugs"]["en"] if lang == "en" else c["slugs"]["ar"]).lstrip("/") + ".html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        written.append(out.relative_to(PROJECT))

    for lang, rel in (("en", "index.html"), ("ar", "ar/index.html")):
        if add_card(lang, rel):
            print("homepage card added:", rel)
    for rel in add_reader_paste():
        print("reader paste helper added:", rel)

    added = sitemap_add([
        (PRINT["en"]["slugs"]["en"], PRINT["en"]["slugs"]["ar"], "0.8"),
        (PRINT_GUIDE["en"]["slugs"]["en"], PRINT_GUIDE["en"]["slugs"]["ar"], "0.6"),
    ])
    for path in written:
        print("wrote", path)
    print(f"sitemap: {added} new url entries")


if __name__ == "__main__":
    main()
