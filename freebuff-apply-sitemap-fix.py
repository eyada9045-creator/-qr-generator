import pathlib
import sys

root = pathlib.Path('.')


def edit(path, pairs):
    p = root / path
    text = p.read_text(encoding='utf-8')
    for old, new in pairs:
        n = text.count(old)
        if n != 1:
            sys.exit('%s: expected exactly 1 match, found %d for %r' % (path, n, old[:70]))
        text = text.replace(old, new)
    p.write_text(text, encoding='utf-8')
    print('patched', path)


A_OLD = r'''        source = SRC / (path.strip("/").replace("/", "/") + ".html") if path != "/" else SRC / "index.html"
'''

A_NEW = r'''        rel = path.strip("/")
        if not rel:
            source = SRC / "index.html"
        elif path.endswith("/"):
            source = SRC / rel / "index.html"
        else:
            source = SRC / f"{rel}.html"
'''

B_OLD = r'''/sitemap.xml
  Cache-Control: public, max-age=0, must-revalidate
'''

B_NEW = r'''/sitemap.xml
  Content-Type: application/xml; charset=utf-8
  Cache-Control: public, max-age=0, must-revalidate
'''

C1_OLD = r'''import re
import sys
from html.parser import HTMLParser
'''

C1_NEW = r'''import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
'''

C2_OLD = r'''        sitemap_urls = re.findall(r"<loc>([^<]+)</loc>", raw)
'''

C2_NEW = r'''        sitemap_urls = re.findall(r"<loc>([^<]+)</loc>", raw)
        try:
            sm_root = ET.fromstring(raw)
        except ET.ParseError as exc:
            issues.append(f"{name}: sitemap is not well-formed XML ({exc})")
            sm_root = None
        if sm_root is not None:
            ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
            if sm_root.tag != ns + "urlset":
                issues.append(f"{name}: sitemap root is not <urlset> in the sitemap namespace ({sm_root.tag})")
            # The sitemap schema declares <url> as an ordered sequence:
            # loc, lastmod, changefreq, priority, then extension elements
            # (xhtml:link for hreflang). Out-of-order elements make the file
            # schema-invalid and Google reports "Sitemap could not be read".
            schema_order = {ns + "loc": 0, ns + "lastmod": 1,
                            ns + "changefreq": 2, ns + "priority": 3}
            for url_el in sm_root.findall(ns + "url"):
                loc_el = url_el.find(ns + "loc")
                if loc_el is None or not (loc_el.text or "").strip():
                    issues.append(f"{name}: sitemap <url> entry without a <loc>")
                seq = [schema_order.get(child.tag, 4) for child in url_el]
                if seq != sorted(seq):
                    issues.append(
                        f"{name}: sitemap <url> elements out of schema order for "
                        f"{(loc_el.text or '').strip() if loc_el is not None else '?'} "
                        f"(expected loc, lastmod, changefreq, priority, then xhtml:link): "
                        + ", ".join(child.tag.split("}")[-1] for child in url_el))
'''

D_OLD = r'''            blocks.append(
                "  <url>\n    <loc>%s%s</loc>\n"
                '    <xhtml:link rel="alternate" hreflang="en" href="%s%s"/>\n'
                '    <xhtml:link rel="alternate" hreflang="ar" href="%s%s"/>\n'
                '    <xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>\n'
                "    <lastmod>%s</lastmod>\n    <changefreq>monthly</changefreq>\n"
                "    <priority>%s</priority>\n  </url>\n"
                % (BASE, slug, BASE, en_slug, BASE, ar_slug, BASE, en_slug, TODAY, priority))
'''

D_NEW = r'''            # The sitemap schema declares <url> as an ordered sequence:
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
'''

edit('.tools/build_generators.py', [(A_OLD, A_NEW)])
edit('pages-config/_headers', [(B_OLD, B_NEW)])
edit('tests/static_audit.py', [(C1_OLD, C1_NEW), (C2_OLD, C2_NEW)])
edit('tools/build_new_tools.py', [(D_OLD, D_NEW)])
print('all edits applied')
