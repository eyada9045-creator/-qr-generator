#!/usr/bin/env python3
"""Production build for the QR Generator site.

Source lives in easyqr/ and is what you edit. The build writes easyqr-dist/,
which is what gets deployed (see easyqr.json):

  * CSS and JS are minified with esbuild.
  * Every asset gets a content hash in its filename, so it can be cached
    forever by the browser and the CDN while HTML stays revalidated.
  * HTML references are rewritten to the hashed names and scripts are
    deferred so the parser is never blocked.

The site URL is defined once, in DEFAULT_ORIGIN below. Every absolute
reference (canonical, hreflang, og:url, og:image, JSON-LD "url", sitemap,
robots.txt) is written from it at build time, so moving to a new domain or a
custom one is a one-line change. Any *.pages.dev or *.freebuff.site URL left in
the source is treated as an old address of this site and rewritten.

Optional: set SITE_ORIGIN to build for a different origin without editing the
file, e.g. SITE_ORIGIN=https://preview.pages.dev python3 build_site.py

Run: python3 build_site.py
Needs: node + esbuild (the pinned devDependency if node_modules exists,
otherwise npx fetches esbuild@0.25.0 on first run).
"""
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "easyqr"
OUT = ROOT / "easyqr-dist"

# ---------------------------------------------------------------------------
# The site URL lives here and nowhere else. Change this line when the domain
# changes (custom domain, new project name); everything else follows.
DEFAULT_ORIGIN = "https://qr-generator-5ti.pages.dev"
# ---------------------------------------------------------------------------
SITE_ORIGIN = (os.environ.get("SITE_ORIGIN") or DEFAULT_ORIGIN).strip().rstrip("/")

# Hosts that can only ever be an address this site used to live at. Matched
# with or without a scheme, because guides also print the bare host in prose
# ("read the address bar: it should say example.pages.dev/privacy").
SELF_HOST = re.compile(r"(?:https?://)?(?:[\w-]+\.)*(?:pages\.dev|freebuff\.site)")

# Prefer the locally installed esbuild so builds work offline and in CI;
# fall back to npx for a machine that has only node.
LOCAL_ESBUILD = ROOT / "node_modules" / ".bin" / "esbuild"


def _local_esbuild_works() -> bool:
    if not LOCAL_ESBUILD.exists():
        return False
    try:
        probe = subprocess.run([str(LOCAL_ESBUILD), "--version"],
                               capture_output=True, text=True)
    except OSError:
        return False
    return probe.returncode == 0


ESBUILD = ([str(LOCAL_ESBUILD)] if _local_esbuild_works()
           else ["npx", "--yes", "esbuild@0.25.0"])


def minify(path: pathlib.Path) -> str:
    proc = subprocess.run(
        ESBUILD + [str(path), "--minify", "--legal-comments=none",
                   "--target=es2019", "--charset=utf8"],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        sys.exit(f"esbuild failed on {path}:\n{proc.stderr}")
    return proc.stdout


def apply_origin(text: str) -> str:
    """Point every absolute reference at SITE_ORIGIN."""
    if not SITE_ORIGIN:
        return text
    own_host = SITE_ORIGIN.split("://", 1)[-1]

    def swap(match: re.Match) -> str:
        # Keep prose addresses bare ("it should say host/privacy") and give
        # real links the full origin.
        return SITE_ORIGIN if match.group(0).startswith("http") else own_host

    return SELF_HOST.sub(swap, text)


# ---------------------------------------------------------------------------
# Consent Mode v2 defaults. Nothing from Google is loaded here: the page only
# declares every non-essential category as denied and takes over the dataLayer
# stub, so no Google script can measure or set a cookie before the visitor
# chooses. js/cookie.js loads the container after an accepted choice and is the
# only place the container id is used. One central insertion point keeps the
# hand-written pages and the ~80 generated ones in step; pages that already
# carry the marker are skipped, so a rebuild never adds it twice.
# ---------------------------------------------------------------------------
CONSENT_MARKER = 'id="qrgen-consent-default"'
CONSENT_DEFAULTS = (
    '<script id="qrgen-consent-default">\n'
    "  window.dataLayer = window.dataLayer || [];\n"
    "  window.gtag = window.gtag || function(){dataLayer.push(arguments);};\n"
    "  gtag('consent', 'default', {\n"
    "    ad_storage: 'denied',\n"
    "    ad_user_data: 'denied',\n"
    "    ad_personalization: 'denied',\n"
    "    analytics_storage: 'denied',\n"
    "    functionality_storage: 'granted',\n"
    "    security_storage: 'granted'\n"
    "  });\n"
    "  window.qrgenConsentDefaults = true;\n"
    "</script>"
)
HEAD = re.compile(r"<head[^>]*>", re.I)
CHARSET_META = re.compile(r'<meta charset="[^"]*">', re.I)

# Google AdSense site verification. Declared once here, next to the other head
# extras, so every page - the hand-written ones and the generated generators
# and guides, English and Arabic - carries the tag inside <head>, and no page
# can ever end up with a second copy.
ADSENSE_TAG = '<meta name="google-adsense-account" content="ca-pub-7977763391059806">'


def add_adsense_tag(page: pathlib.Path) -> bool:
    """Put the AdSense verification tag in <head> once. Existing tag = no-op."""
    text = page.read_text(encoding="utf-8")
    if ADSENSE_TAG in text:
        return False
    if CHARSET_META.search(text):
        updated = CHARSET_META.sub(lambda m: m.group(0) + "\n" + ADSENSE_TAG,
                                   text, count=1)
    else:
        updated, found = HEAD.subn(lambda m: m.group(0) + "\n" + ADSENSE_TAG,
                                   text, count=1)
        if not found:
            return False
    page.write_text(updated, encoding="utf-8")
    return True


def add_consent_default(page: pathlib.Path) -> bool:
    """Declare the denied Consent Mode v2 defaults as the first thing in <head>."""
    text = page.read_text(encoding="utf-8")
    if CONSENT_MARKER in text:
        return False
    updated, found = HEAD.subn(lambda m: m.group(0) + "\n" + CONSENT_DEFAULTS, text, count=1)
    if not found:
        return False
    page.write_text(updated, encoding="utf-8")
    return True


# ---------------------------------------------------------------------------
# Presentation extras, added here so the hand-written pages and the generated
# ones cannot drift apart:
#   * the saved light/dark choice is applied before the first paint, so a dark
#     page never flashes white (the toggle itself ships in js/theme.js);
#   * every page declares the same icon set and apple-touch-icon;
#   * og:image points at the social preview for the page own language.
# ---------------------------------------------------------------------------
THEME_MARKER = 'id="qrgen-theme-init"'
THEME_INIT = (
    '<script id="qrgen-theme-init">\n'
    "  try { var t = localStorage.getItem('qrgen-theme');\n"
    "    if (t === 'dark' || t === 'light') { document.documentElement.setAttribute('data-theme', t); } } catch (e) {}\n"
    '</script>'
)

ICONS = (
    '<link rel="apple-touch-icon" sizes="180x180" href="/img/apple-touch-icon.png">\n'
    '<link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png">\n'
    '<link rel="icon" type="image/png" sizes="16x16" href="/img/favicon-16.png">\n'
    '<link rel="icon" href="/img/favicon.ico" sizes="any">\n'
)
ICON_MARKER = 'href="/img/apple-touch-icon.png"'

OG_IMAGE = re.compile('(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*(")', re.I)


def add_head_extras(page: pathlib.Path, script_href: str) -> bool:
    """Theme bootstrap, toggle script, icons and the language og:image."""
    text = page.read_text(encoding="utf-8")
    original = text
    arabic = page.relative_to(OUT).as_posix().startswith("ar/")

    if THEME_MARKER not in text:
        text, found = HEAD.subn(lambda m: m.group(0) + "\n" + THEME_INIT, text, count=1)
        if not found:
            return False

    if "js/theme" not in text:
        text = text.replace("</head>", f'<script defer src="{script_href}"></script>\n</head>', 1)

    if ICON_MARKER not in text:
        text = text.replace("</head>", ICONS + "</head>", 1)

    og_url = SITE_ORIGIN + ("/img/og-ar.png" if arabic else "/img/og-en.png")
    text = OG_IMAGE.sub(lambda m: m.group(1) + og_url + m.group(2), text)

    if text == original:
        return False
    page.write_text(text, encoding="utf-8")
    return True


FOOTER_NAV = re.compile(r'<nav class="footer-nav"[^>]*>.*?</nav>', re.S)
TERMS = {
    "en": ("Terms of Service", "/terms"),
    "ar": ("شروط الخدمة", "/ar/terms"),
}


def add_terms_link(page: pathlib.Path) -> bool:
    """Insert the Terms of Service link into a page's footer navigation."""
    relative = page.relative_to(OUT).as_posix()
    label, href = TERMS["ar" if relative.startswith("ar/") else "en"]
    text = page.read_text(encoding="utf-8")

    def patch(match: re.Match) -> str:
        nav = match.group(0)
        if f'href="{href}"' in nav:
            return nav
        if "data-lang-block" in nav:
            # The 404 page shows both languages from one file.
            link = (f'<a href="/terms" data-lang-block="en">{TERMS["en"][0]}</a>\n'
                    f'      <a href="/terms" data-lang-block="ar" hidden>{TERMS["ar"][0]}</a>')
        else:
            link = f'<a href="{href}" id="footer-terms">{label}</a>'
        anchor = nav.find("data-cookie-settings")
        if anchor != -1:
            start = nav.rfind("\n", 0, anchor) + 1
            lead = nav[start:anchor]
            indent = lead[:len(lead) - len(lead.lstrip())] or "      "
        else:
            start = nav.rfind("</nav>")
            indent = "      "
        return nav[:start] + indent + link + "\n" + nav[start:]

    updated = FOOTER_NAV.sub(patch, text, count=1)
    if updated == text:
        return False
    page.write_text(updated, encoding="utf-8")
    return True


def hashed(name: str, text: str) -> str:
    stem, dot, ext = name.rpartition(".")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:8]
    return f"{stem}.{digest}.{ext}"


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()

    # 1. Build the assets that HTML (or other JS) refers to by name.
    assets = {}          # "js/app.js" -> "js/app.1a2b3c4d.js"
    contents = {}        # output relative path -> text

    js_files = sorted((SRC / "js").glob("*.js"))
    for path in js_files:
        text = apply_origin(minify(path))
        target = hashed(path.name, text)
        assets[f"js/{path.name}"] = f"js/{target}"
        contents[f"js/{target}"] = text

    css = apply_origin(minify(SRC / "css" / "styles.css"))
    css_target = hashed("styles.css", css)
    assets["css/styles.css"] = f"css/{css_target}"
    contents[f"css/{css_target}"] = css

    # 2. Point app.js at the hashed reader script before it is written out.
    #    The reader bundle is lazy-loaded, so it is not referenced from HTML.
    reader = assets["js/jsqr.js"]
    for key in contents:
        if key.startswith("js/app."):
            contents[key] = contents[key].replace("js/jsqr.js", reader)

    for rel, text in contents.items():
        (OUT / rel).parent.mkdir(parents=True, exist_ok=True)
        (OUT / rel).write_text(text, encoding="utf-8")

    # 3. Copy everything that is not built, then rewrite HTML.
    for path in SRC.rglob("*"):
        if path.is_dir():
            continue
        rel = path.relative_to(SRC)
        if str(rel).startswith(("js/", "css/")):
            continue
        dest = OUT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest)

    html_files = list(OUT.rglob("*.html"))
    for page in html_files:
        text = page.read_text(encoding="utf-8")
        for logical, real in assets.items():
            # Matches ./js/app.js, ../js/app.js and a ?v=N cache-buster.
            pattern = re.compile(
                r"((?:\.\.?/)*" + re.escape(logical) + r")(?:\?v=\d+)?"
            )
            text = pattern.sub(lambda m, real=real: m.group(1).rsplit("/", 1)[0] + "/" + real.rsplit("/", 1)[1], text)
        # Defer every script so HTML parsing and first paint are not blocked.
        text = re.sub(r"<script src=", '<script defer src=', text)
        page.write_text(text, encoding="utf-8")

    # 3a. Consent Mode v2 defaults go on every page, right after <head>. The
    #     container itself is only loaded by js/cookie.js, after acceptance.
    tagged = sum(1 for page in html_files if add_consent_default(page))
    print(f"  consent defaults added to {tagged} pages")

    # 3a-bis. Theme bootstrap, toggle script, icons and og:image, all from here
    #         so every page gets exactly the same head.
    theme_href = "/" + assets["js/theme.js"]
    extras = sum(1 for page in html_files if add_head_extras(page, theme_href))
    print(f"  theme, icons and og:image added to {extras} pages")

    # 3a-ter. Google AdSense account verification, in every page head.
    verified = sum(1 for page in html_files if add_adsense_tag(page))
    print(f"  AdSense verification tag added to {verified} pages")

    # 3b. Every footer links to the Terms of Service. Adding it here, rather
    #     than in 80-odd page templates, keeps the hand-written pages and the
    #     generated ones in step; pages that already carry the link are left
    #     alone.
    added = sum(1 for page in html_files if add_terms_link(page))
    print(f"  terms link added to {added} pages")

    # 4. Optionally point every absolute URL at the origin this copy is served
    #    from, so a migration needs no source edits.
    if SITE_ORIGIN:
        rewritten = 0
        for path in OUT.rglob("*"):
            if not path.is_file() or path.suffix not in (".html", ".xml", ".txt", ".js", ".json"):
                continue
            original = path.read_text(encoding="utf-8")
            if not SELF_HOST.search(original):
                continue
            path.write_text(apply_origin(original), encoding="utf-8")
            rewritten += 1
        print(f"  origin -> {SITE_ORIGIN} in {rewritten} files")

    # 5. Hosting configuration for Cloudflare Pages (_headers, _redirects).
    hosting = ROOT / "pages-config"
    if hosting.is_dir():
        for name in ("_headers", "_redirects"):
            if (hosting / name).is_file():
                shutil.copy2(hosting / name, OUT / name)

    total = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())
    print(f"built {len(html_files)} pages into {OUT.name}/ ({total/1024:.0f} KB)")
    for logical, real in sorted(assets.items()):
        before = (SRC / logical).stat().st_size
        after = (OUT / real).stat().st_size
        print(f"  {logical:18} {before/1024:6.1f} KB -> {after/1024:6.1f} KB  {real}")
    print(f"esbuild: {ESBUILD[0]}")


if __name__ == "__main__":
    main()
