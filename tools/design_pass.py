#!/usr/bin/env python3
"""One-off source edit for the visual design pass.

Run from the repository root:  python3 tools/design_pass.py
It is idempotent enough to fail loudly: every replacement is asserted, so a
mismatch stops the script instead of writing half a change.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS = ROOT / "easyqr" / "css" / "styles.css"
CORE = ROOT / "easyqr" / "js" / "qr-core.js"
APP = ROOT / "easyqr" / "js" / "app.js"
BUILD = ROOT / "build_site.py"

# --------------------------------------------------------------------------- CSS
p = CSS
s = p.read_text(encoding='utf-8')
start = s.index('/* ---------- design tokens')
end = s.index('* { box-sizing: border-box; }')
DARK = """    --primary: #2DD4BF;
    --primary-dark: #5EEAD4;
    --on-primary: #062A26;
    --text: #E8F1EF;
    --muted: #A9BAB7;
    --border: #24403B;
    --background: #0A1211;
    --surface: #101B1A;
    --surface-2: #16241F;
    --accent: #1B3A34;
    --header-bg: rgba(10, 18, 17, .92);
    --danger: #FF9B91;
    --danger-soft: #2A1716;
    --danger-line: #5C2A26;
    --ok: #6EE7A8;
    --warning: #FCD34D;
    --shadow: 0 1px 2px rgba(0, 0, 0, .5), 0 14px 30px -18px rgba(0, 0, 0, .7);
    --shadow-lift: 0 2px 6px rgba(0, 0, 0, .5), 0 20px 40px -22px rgba(0, 0, 0, .8);"""

TOKENS = """/* ---------- design tokens ------------------------------------------------
   One palette, one radius scale, one spacing scale, one shadow. The teal accent
   is declared once and every component reads these names, so a change here is
   the only place a colour, radius or shadow ever needs editing. */
:root {
  /* brand accent: teal is dark enough for white text (5.5:1); the pressed
     shade is darker still (7.6:1), so a hover state is never weaker. */
  --primary: #0F766E;
  --primary-dark: #115E59;
  --on-primary: #FFFFFF;      /* text and icons on the accent */

  /* surfaces and text */
  --text: #111827;            /* headings and body */
  --muted: #475569;           /* secondary text (7:1 on --background) */
  --border: #DCE5E3;
  --background: #F5FAF9;
  --surface: #FFFFFF;         /* cards, inputs, header */
  --surface-2: #E8F6F3;       /* soft tint: chips, table headers, hover */
  --accent: #CCFBF1;
  --on-dark: #E2E8F0;         /* text on the camera stage */
  --header-bg: rgba(255, 255, 255, .92);
  /* the code itself is always drawn on white so it always scans, in any theme */
  --qr-surface: #FFFFFF;

  /* feedback only: destructive actions and status messages */
  --danger: #B3261E;
  --danger-soft: #FFF5F3;
  --danger-line: #F0BDB7;
  --ok: #137333;
  --warning: #92400E;

  /* one radius scale */
  --radius-sm: 10px;
  --radius-md: 12px;
  --radius-lg: 16px;
  --radius-xl: 18px;
  --radius-pill: 999px;

  /* one spacing scale */
  --space-1: .35rem;
  --space-2: .6rem;
  --space-3: 1rem;
  --space-4: 1.5rem;
  --space-5: 2.25rem;
  --space-6: 3.5rem;

  /* one soft depth for cards and one for interactive lift */
  --shadow: 0 1px 2px rgba(17, 24, 39, .04), 0 12px 30px -18px rgba(17, 24, 39, .18);
  --shadow-lift: 0 2px 4px rgba(17, 24, 39, .05), 0 18px 38px -22px rgba(17, 24, 39, .28);

  /* aliases: older rules keep their names and follow the palette */
  --teal: var(--primary);
  --teal-dark: var(--primary-dark);
  --teal-soft: var(--surface-2);
  --navy: var(--text);
  --line: var(--border);
  --bg: var(--background);
  --card: var(--surface);
  --mint: var(--surface-2);
  --white: #FFFFFF;
  --radius: var(--radius-xl);
}

/* ---------- dark palette ----------
   Follows the system setting, and the header toggle can override it either way.
   Only the canonical names change; the aliases above resolve through them. */
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
""" + DARK + """
  }
}
:root[data-theme="dark"] {
""" + DARK + """
}

/* The browser's own UI (scrollbars, form controls) follows the same choice
   instead of staying light in the dark. */
:root[data-theme="dark"] { color-scheme: dark; }
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) { color-scheme: dark; }
}

"""
s = s[:start] + TOKENS + s[end:]


def sub(old, new):
    global s
    assert old in s, old[:60]
    s = s.replace(old, new, 1)


sub("  background: rgba(255, 255, 255, .92);", "  background: var(--header-bg);")
sub(".btn-primary { background: var(--teal); color: var(--white);",
    ".btn-primary { background: var(--primary); color: var(--on-primary);")
sub("background: var(--teal); color: var(--white); font-weight: 800; letter-spacing: .08em;",
    "background: var(--primary); color: var(--on-primary); font-weight: 800; letter-spacing: .08em;")
sub("border-radius: 50%; background: var(--teal); color: var(--white); font-weight: 800; font-size: .9rem;",
    "border-radius: 50%; background: var(--primary); color: var(--on-primary); font-weight: 800; font-size: .9rem;")
sub(".cookie-actions .cookie-accept { background: var(--teal); border-color: var(--teal); color: var(--card); font-weight: 600; }",
    ".cookie-actions .cookie-accept { background: var(--primary); border-color: var(--primary); color: var(--on-primary); font-weight: 600; }")
sub("  background: var(--navy); color: var(--white); padding: .6rem 1rem; border-radius: 10px;",
    "  background: var(--primary); color: var(--on-primary); padding: .6rem 1rem; border-radius: var(--radius-sm);")
sub(".hint-caution { color: #92400e; }", ".hint-caution { color: var(--warning); }")
sub("#qr-canvas { width: 100%; height: auto; max-width: 420px; border-radius: 8px; display: block; }",
    "#qr-canvas { width: 100%; height: auto; max-width: 420px; border-radius: var(--radius-sm); display: block; background: var(--qr-surface); }")

# phone cookie bar: the full notice wraps and the privacy link stays visible
tail_marker = "/* ---------- thin cookie bar on phones ---------- */"
assert tail_marker in s
head, tail = s.split(tail_marker, 1)
rest = tail[tail.index('[dir="rtl"] .nav-toggle'):]
NEW = """/* ---------- cookie bar on phones ----------
   The full notice is shown and wraps instead of being truncated to one line, so
   the Privacy policy link inside it is always readable. The bar reserves that
   space below the page while it is on screen, so the footer stays reachable. */
.cookie-short { display: none; }

@media (max-width: 620px) {
  body.has-cookie-bar { padding-bottom: 220px; }
  .cookie-banner {
    left: 0; right: 0; bottom: 0; margin: 0; max-width: none;
    flex-direction: column; align-items: stretch; flex-wrap: wrap;
    gap: var(--space-2); padding: 10px 12px;
    border-radius: 0; border-inline: 0; border-bottom: 0;
    font-size: .78rem; line-height: 1.45;
    max-height: calc(100vh - 16px); overflow-y: auto;
  }
  /* the long copy carries the privacy link, so keep it and let it wrap */
  .cookie-banner p {
    flex: 1 1 auto; min-width: 0; max-width: none;
    white-space: normal; overflow: visible; text-overflow: clip;
  }
  .cookie-short { display: none; }
  .cookie-long { display: inline; }
  .cookie-banner a { white-space: nowrap; text-decoration: underline; }
  .cookie-actions { display: flex; gap: 6px; flex: 0 0 auto; }
  .cookie-actions button { flex: 1 1 0; min-height: 44px; padding: 0 12px; font-size: .82rem; }
  html[data-ads="on"] .ad-slot { margin-block: .5rem; }
}

"""
s = head + NEW + rest

# the preview plate stays light in both themes
sub("""    linear-gradient(45deg, var(--bg) 25%, transparent 25%, transparent 75%, var(--bg) 75%) 0 0 / 24px 24px,
    linear-gradient(45deg, var(--bg) 25%, var(--white) 25%, var(--white) 75%, var(--bg) 75%) 12px 12px / 24px 24px;""",
    """    /* A light plate in every theme, so the preview always matches the white
       background of the downloaded PNG and the code stays scannable. */
    linear-gradient(45deg, #F1F5F4 25%, transparent 25%, transparent 75%, #F1F5F4 75%) 0 0 / 24px 24px,
    linear-gradient(45deg, #F1F5F4 25%, #FFFFFF 25%, #FFFFFF 75%, #F1F5F4 75%) 12px 12px / 24px 24px;""")

# surfaces follow the theme, then one radius scale everywhere
s = s.replace("background: var(--white);", "background: var(--surface);")
s = s.replace("border: 2px solid var(--white);", "border: 2px solid var(--surface);")
s = s.replace("border-radius: 10px;", "border-radius: var(--radius-sm);")
s = s.replace("border-radius: 12px;", "border-radius: var(--radius-md);")
s = s.replace("border-radius: 14px;", "border-radius: var(--radius-lg);")
s = s.replace("border-radius: 999px;", "border-radius: var(--radius-pill);")

s += """
/* ---------- theme toggle ---------- */
.theme-btn {
  display: inline-flex; align-items: center; justify-content: center;
  width: 44px; height: 44px; padding: 0; flex: none;
  border: 1px solid var(--border); border-radius: var(--radius-pill);
  background: var(--surface); color: var(--text);
  cursor: pointer; transition: background .15s, border-color .15s, transform .1s;
}
.theme-btn:hover { border-color: var(--primary); background: var(--surface-2); }
.theme-btn:active { transform: scale(.97); }
.theme-btn:focus-visible { outline: 3px solid var(--primary-dark); outline-offset: 2px; }
.theme-btn svg { width: 18px; height: 18px; }
.theme-btn .theme-sun { display: none; }
:root[data-theme="dark"] .theme-btn .theme-sun { display: block; }
:root[data-theme="dark"] .theme-btn .theme-moon { display: none; }
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) .theme-btn .theme-sun { display: block; }
  :root:not([data-theme="light"]) .theme-btn .theme-moon { display: none; }
}

/* ---------- trust strip ---------- */
.trust-strip {
  display: flex; flex-wrap: wrap; gap: var(--space-1) .55rem;
  margin: var(--space-4) 0 0; padding: 0; list-style: none;
}
.trust-strip li {
  display: inline-flex; align-items: center; gap: .4rem;
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius-pill); padding: .38rem .7rem;
  font-size: .84rem; font-weight: 600; color: var(--muted);
}
.trust-strip svg { width: 15px; height: 15px; flex: none; color: var(--primary); }
@media (max-width: 480px) {
  .trust-strip { gap: .35rem; margin-top: var(--space-3); }
  .trust-strip li { font-size: .78rem; padding: .3rem .55rem; }
}

/* ---------- style presets ---------- */
.presets { gap: .45rem; }
.preset { width: 40px; height: 40px; }
@media (max-width: 480px) {
  .preset { width: 36px; height: 36px; }
}

/* ---------- dark mode details ---------- */
:root[data-theme="dark"] .hero {
  background:
    radial-gradient(900px 420px at 85% -10%, var(--surface-2) 0%, transparent 60%),
    linear-gradient(180deg, var(--surface) 0%, var(--background) 100%);
}
:root[data-theme="dark"] .hero-card { box-shadow: var(--shadow-lift); }
:root[data-theme="dark"] .brand-mark rect:first-child { fill: var(--primary); }
:root[data-theme="dark"] .tool-card[aria-pressed="true"] { box-shadow: 0 0 0 2px rgba(45, 212, 191, .28); }
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) .hero {
    background:
      radial-gradient(900px 420px at 85% -10%, var(--surface-2) 0%, transparent 60%),
      linear-gradient(180deg, var(--surface) 0%, var(--background) 100%);
  }
  :root:not([data-theme="light"]) .hero-card { box-shadow: var(--shadow-lift); }
  :root:not([data-theme="light"]) .brand-mark rect:first-child { fill: var(--primary); }
  :root:not([data-theme="light"]) .tool-card[aria-pressed="true"] { box-shadow: 0 0 0 2px rgba(45, 212, 191, .28); }
}
"""
p.write_text(s, encoding='utf-8')
print('styles.css updated')

# ----------------------------------------------------------------- presets
p = CORE
s = p.read_text(encoding='utf-8')
old = """    { id: 'blue', label: 'Classic blue', fg: '#1a73e8', bg: '#ffffff' },
    { id: 'ink', label: 'Ink', fg: '#111827', bg: '#ffffff' },
    { id: 'forest', label: 'Forest', fg: '#1b5e20', bg: '#ffffff' },
    { id: 'plum', label: 'Plum', fg: '#6a1b9a', bg: '#ffffff' },
    { id: 'sunset', label: 'Sunset', fg: '#b3261e', bg: '#fff7ed' },
    { id: 'night', label: 'Night', fg: '#ffffff', bg: '#111827' }"""
new = """    { id: 'teal', label: 'Teal', fg: '#0f766e', bg: '#ffffff' },
    { id: 'ink', label: 'Ink', fg: '#111827', bg: '#ffffff' },
    { id: 'blue', label: 'Classic blue', fg: '#1a73e8', bg: '#ffffff' },
    { id: 'navy', label: 'Navy', fg: '#0b2447', bg: '#ffffff' },
    { id: 'forest', label: 'Forest', fg: '#1b5e20', bg: '#ffffff' },
    { id: 'olive', label: 'Olive', fg: '#3f6212', bg: '#ffffff' },
    { id: 'plum', label: 'Plum', fg: '#6a1b9a', bg: '#ffffff' },
    { id: 'wine', label: 'Wine', fg: '#8e1b3a', bg: '#ffffff' },
    { id: 'slate', label: 'Slate', fg: '#334155', bg: '#ffffff' },
    { id: 'sand', label: 'Sand', fg: '#57534e', bg: '#fdf8ef' },
    { id: 'sunset', label: 'Sunset', fg: '#b3261e', bg: '#fff7ed' },
    { id: 'amber', label: 'Amber', fg: '#92400e', bg: '#fffbeb' },
    { id: 'night', label: 'Night', fg: '#ffffff', bg: '#111827' }"""
assert old in s
p.write_text(s.replace(old, new, 1), encoding='utf-8')
print('qr-core.js updated')

# ----------------------------------------------------------------- app.js
p = APP
s = p.read_text(encoding='utf-8')


def app_sub(old, new):
    global s
    assert old in s, old[:70]
    s = s.replace(old, new, 1)


app_sub("""      'preset.blue': 'Classic blue',
      'preset.ink': 'Ink',
      'preset.forest': 'Forest',
      'preset.plum': 'Plum',
      'preset.sunset': 'Sunset',
      'preset.night': 'Night',""",
"""      'preset.teal': 'Teal',
      'preset.ink': 'Ink',
      'preset.blue': 'Classic blue',
      'preset.navy': 'Navy',
      'preset.forest': 'Forest',
      'preset.olive': 'Olive',
      'preset.plum': 'Plum',
      'preset.wine': 'Wine',
      'preset.slate': 'Slate',
      'preset.sand': 'Sand',
      'preset.sunset': 'Sunset',
      'preset.amber': 'Amber',
      'preset.night': 'Night',""")

app_sub("""      'preset.blue': 'أزرق كلاسيكي',
      'preset.ink': 'حبري',
      'preset.forest': 'أخضر غامق',
      'preset.plum': 'برقوقي',
      'preset.sunset': 'غروب',
      'preset.night': 'ليلي',""",
"""      'preset.teal': 'تركوازي',
      'preset.ink': 'حبري',
      'preset.blue': 'أزرق كلاسيكي',
      'preset.navy': 'كحلي',
      'preset.forest': 'أخضر غامق',
      'preset.olive': 'زيتوني',
      'preset.plum': 'برقوقي',
      'preset.wine': 'نبيذي',
      'preset.slate': 'رمادي مزرق',
      'preset.sand': 'رملي',
      'preset.sunset': 'غروب',
      'preset.amber': 'عنبري',
      'preset.night': 'ليلي',""")

app_sub("      'hero.pill4': 'Runs offline',", """      'hero.pill4': 'Runs offline',
      'trust.free': 'Free',
      'trust.signup': 'No signup',
      'trust.watermark': 'No watermark',
      'trust.browser': 'Works in your browser',
      'trust.languages': 'English and Arabic',""")

app_sub("      'hero.pill4': 'يعمل دون إنترنت',", """      'hero.pill4': 'يعمل دون إنترنت',
      'trust.free': 'مجاني',
      'trust.signup': 'بلا تسجيل',
      'trust.watermark': 'بلا علامة مائية',
      'trust.browser': 'يعمل في متصفحك',
      'trust.languages': 'العربية والإنجليزية',""")

# the exported PNG is exactly the chosen square size
app_sub("""    var target = document.createElement('canvas');
    var px = Math.max(1600, parseInt(style.size, 10) * 2 || 400);""",
"""    var target = document.createElement('canvas');
    // Exactly the size chosen in Export size: a square PNG at 400, 600 or
    // 1000 px. Nothing is silently upscaled, so the download matches the label.
    var px = parseInt(style.size, 10) || 400;""")

# width, height and viewBox of the SVG are all the chosen size
app_sub("      var result = Core.toSVG(Math.max(1000, parseInt(style.size, 10) || 400), currentContent(), options());",
"""      // width, height and viewBox are all the chosen size, so the vector file
      // opens at exactly the dimensions the dropdown promised.
      var result = Core.toSVG(parseInt(style.size, 10) || 400, currentContent(), options());""")
p.write_text(s, encoding='utf-8')
print('app.js updated')

# ----------------------------------------------------------------- trust strip
TICK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<path d="m4 12.5 5 5L20 6.5"/></svg>')


def strip(items):
    out = ['        <ul class="trust-strip">']
    for key, text in items:
        out.append('          <li>' + TICK + '<span data-i18n="' + key + '">' + text + '</span></li>')
    out.append('        </ul>')
    return '\n'.join(out)


EN = [('trust.free', 'Free'), ('trust.signup', 'No signup'), ('trust.watermark', 'No watermark'),
      ('trust.browser', 'Works in your browser'), ('trust.languages', 'English and Arabic')]
AR = [('trust.free', 'مجاني'), ('trust.signup', 'بلا تسجيل'), ('trust.watermark', 'بلا علامة مائية'),
      ('trust.browser', 'يعمل في متصفحك'), ('trust.languages', 'العربية والإنجليزية')]

for path, items, must in (('easyqr/index.html', EN, 'Runs offline'),
                          ('easyqr/ar/index.html', AR, 'يعمل دون إنترنت')):
    q = ROOT / path
    t = q.read_text(encoding='utf-8')
    a = t.index('        <p class="pills">')
    b = t.index('        </p>', a) + len('        </p>')
    assert must in t[a:b]
    q.write_text(t[:a] + strip(items) + t[b:], encoding='utf-8')
    print('trust strip ->', path)

# ----------------------------------------------------------------- build_site.py
p = BUILD
s = p.read_text(encoding='utf-8')
HEAD_BLOCK = (
'# ---------------------------------------------------------------------------\n'
'# Presentation extras, added here so the hand-written pages and the generated\n'
'# ones cannot drift apart:\n'
'#   * the saved light/dark choice is applied before the first paint, so a dark\n'
'#     page never flashes white (the toggle itself ships in js/theme.js);\n'
'#   * every page declares the same icon set and apple-touch-icon;\n'
'#   * og:image points at the social preview for the page own language.\n'
'# ---------------------------------------------------------------------------\n'
'THEME_MARKER = \'id="qrgen-theme-init"\'\n'
'THEME_INIT = (\n'
'    \'<script id="qrgen-theme-init">\\n\'\n'
'    "  try { var t = localStorage.getItem(\'qrgen-theme\');\\n"\n'
'    "    if (t === \'dark\' || t === \'light\') { document.documentElement.setAttribute(\'data-theme\', t); } } catch (e) {}\\n"\n'
'    \'</script>\'\n'
')\n'
'\n'
'ICONS = (\n'
'    \'<link rel="apple-touch-icon" sizes="180x180" href="/img/apple-touch-icon.png">\\n\'\n'
'    \'<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png">\\n\'\n'
'    \'<link rel="icon" type="image/png" sizes="16x16" href="/img/favicon-16.png">\\n\'\n'
'    \'<link rel="icon" href="/img/favicon.ico" sizes="any">\\n\'\n'
')\n'
'ICON_MARKER = \'href="/img/apple-touch-icon.png"\'\n'
'\n'
'OG_IMAGE = re.compile(\'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*(")\', re.I)\n'
'\n'
'\n'
'def add_head_extras(page: pathlib.Path, script_href: str) -> bool:\n'
'    """Theme bootstrap, toggle script, icons and the language og:image."""\n'
'    text = page.read_text(encoding="utf-8")\n'
'    original = text\n'
'    arabic = page.relative_to(OUT).as_posix().startswith("ar/")\n'
'\n'
'    if THEME_MARKER not in text:\n'
'        text, found = HEAD.subn(lambda m: m.group(0) + "\\n" + THEME_INIT, text, count=1)\n'
'        if not found:\n'
'            return False\n'
'\n'
'    if "js/theme" not in text:\n'
'        text = text.replace("</head>", f\'<script defer src="{script_href}"></script>\\n</head>\', 1)\n'
'\n'
'    if ICON_MARKER not in text:\n'
'        text = text.replace("</head>", ICONS + "</head>", 1)\n'
'\n'
'    og_url = SITE_ORIGIN + ("/img/og-ar.png" if arabic else "/img/og-en.png")\n'
'    text = OG_IMAGE.sub(lambda m: m.group(1) + og_url + m.group(2), text)\n'
'\n'
'    if text == original:\n'
'        return False\n'
'    page.write_text(text, encoding="utf-8")\n'
'    return True\n'
'\n'
'\n'
'FOOTER_NAV')
old_anchor = 'FOOTER_NAV = re.compile('
assert old_anchor in s
s = s.replace(old_anchor, HEAD_BLOCK, 1)

CALL = ('    # 3a-bis. Theme bootstrap, toggle script, icons and og:image, all from here\n'
        '    #         so every page gets exactly the same head.\n'
        '    theme_href = "/" + assets["js/theme.js"]\n'
        '    extras = sum(1 for page in html_files if add_head_extras(page, theme_href))\n'
        '    print(f"  theme, icons and og:image added to {extras} pages")\n')
anchor = '    print(f"  consent defaults added to {tagged} pages")\n'
assert anchor in s
s = s.replace(anchor, anchor + '\n' + CALL, 1)
p.write_text(s, encoding='utf-8')
print('build_site.py updated')
