#!/usr/bin/env python3
"""Point internal links on the Arabic pages at the Arabic pages.

The Arabic generator and guide shells are built from the English templates, so
a handful of anchors still carry an English target: the "read the guide"
fallback inside the workspace, the brand link, the guide breadcrumb, and the
guides buttons on the about and contact pages. Every target below already has
an Arabic page listed in the sitemap, so each link is retargeted to it.

Deliberately untouched: the language-switch buttons (class="lang-btn",
hreflang="en"), the <link rel="alternate" hreflang="en"> head tags, and the
"read the guides in English" button on /ar/guides/ - those are meant to open
the English site, and the head, canonical, schema, scripts and text stay as
they are.

Idempotent: each swap only matches the English form, so a second run changes
nothing.

Run: python3 tools/ar_links.py   (or via the npm build script)
"""

import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "easyqr-dist" / "ar"

SWAPS = (
    # workspace fallback: app.js replaces this with the tool's own Arabic guide
    ('<a id="tool-guide-link" href="/guides/website-link-qr-code"',
     '<a id="tool-guide-link" href="/ar/guides/website-link-qr-code"'),
    # header logo on the guide pages
    ('<a class="brand" href="/"', '<a class="brand" href="/ar/"'),
    # breadcrumb home on the guide pages
    ('<p class="guide-crumb"><a href="/">', '<p class="guide-crumb"><a href="/ar/">'),
    # guides buttons on the about and contact pages
    ('href="/guides/" data-guides-link', 'href="/ar/guides/" data-guides-link'),
)


def main():
    if not OUT.is_dir():
        raise SystemExit(f"missing build output: {OUT}")

    changed = 0
    for path in sorted(OUT.rglob("*.html")):
        doc = path.read_text(encoding="utf-8")
        new = doc
        for old, replacement in SWAPS:
            new = new.replace(old, replacement)
        if new != doc:
            path.write_text(new, encoding="utf-8")
            changed += 1

    print(f"arabic internal links retargeted on {changed} pages")


if __name__ == "__main__":
    main()
