#!/usr/bin/env python3
"""Static audit for the FreeQR and EasyQR sites.

Crawls every built HTML page, checks metadata, headings, images, internal links,
sitemap/robots consistency and obvious security smells. No network access and no
third-party packages, so it can run anywhere.

Usage: python3 tests/static_audit.py [--json]
Exit code is 1 when a check fails, so it works as a CI gate.
"""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITES = [
    {"name": "easyqr", "dir": os.path.join(ROOT, "easyqr-dist"), "base": None},
    {"name": "freeqr", "dir": os.path.join(ROOT, "site-public"), "base": None},
]

CLEAN_PREFIXES = ("easyqr/", "site-public/")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = None
        self._in_title = False
        self._in = None
        self.meta = {}
        self.links = []          # (tag, attrs)
        self.imgs = []
        self.headings = []       # (level, text, hidden)
        self._h = None
        self._stack = []         # (tag, hidden_before) for hidden-block tracking
        self.hidden_depth = 0
        self.ids = []
        self.anchors = []
        self.lang = None
        self.dir = None
        self.text = []
        self.scripts = []
        self.styles = []
        self.jsonld = []
        self._script_ld = False
        self._buf = []
        self.tags = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        void = tag in ("area", "base", "br", "col", "embed", "hr", "img", "input",
                       "link", "meta", "param", "source", "track", "wbr")
        self._stack.append((tag, self.hidden_depth, void))
        if not void and "hidden" in a:
            self.hidden_depth += 1
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
            self.dir = a.get("dir")
        elif tag == "title":
            self._in_title = True
            self._buf = []
        elif tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta[key] = a.get("content", "")
        elif tag in ("a", "link", "area"):
            self.links.append((tag, a))
            if tag == "a":
                self.anchors.append(a)
        elif tag == "img":
            self.imgs.append(a)
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._h = (int(tag[1]), [], self.hidden_depth > 0)
        elif tag in ("script", "style"):
            self.scripts.append(a) if tag == "script" else self.styles.append(a)
            self._in = tag
            self._buf = []
            if a.get("type") == "application/ld+json":
                self._script_ld = True
        elif tag == "input":
            pass

    def handle_endtag(self, tag):
        if self._stack:
            top_tag, depth_before, was_void = self._stack[-1]
            if top_tag == tag and not was_void:
                self._stack.pop()
                self.hidden_depth = depth_before
        if tag == "title":
            self._in_title = False
            self.title = " ".join("".join(self._buf).split())
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6") and self._h:
            self.headings.append((self._h[0], " ".join("".join(self._h[1]).split()), self._h[2]))
            self._h = None
        elif tag == "script" and self._in == "script":
            if self._script_ld:
                self.jsonld.append("".join(self._buf))
                self._script_ld = False
            self._in = None
        elif tag == "style" and self._in == "style":
            self._in = None

    def handle_data(self, data):
        if self._in_title:
            self._buf.append(data)
        elif self._h is not None:
            self._h[1].append(data)
        elif self._in == "script":
            self._buf.append(data)
        elif self._in == "style":
            self._buf.append(data)
        else:
            self.text.append(data)


def clean_url_for(rel):
    """Host serves <page>.html at the extensionless URL."""
    rel = rel.replace(os.sep, "/")
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    if rel.endswith(".html"):
        return "/" + rel[: -len(".html")]
    return "/" + rel


def load(path):
    with open(path, encoding="utf-8") as fh:
        raw = fh.read()
    p = Page()
    p.feed(raw)
    p.raw = raw
    return p


def resolve(site_dir, page_rel, href):
    """Return the file a relative href points at, or None if it is external."""
    if not href or href.startswith(("#", "mailto:", "tel:", "sms:", "data:", "javascript:", "geo:", "bitcoin:", "whatsapp:")):
        return None
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", href):
        return None
    path = unquote(href.split("#")[0].split("?")[0])
    if not path:
        return None
    if path.startswith("/"):
        return os.path.join(site_dir, path.lstrip("/"))
    base = os.path.dirname(os.path.join(site_dir, page_rel))
    return os.path.normpath(os.path.join(base, path))


def exists(target):
    if os.path.isdir(target):
        return os.path.isfile(os.path.join(target, "index.html"))
    if os.path.isfile(target):
        return True
    # clean URLs: /about -> about.html, /guides/ -> guides/index.html
    if os.path.isfile(target + ".html"):
        return True
    if os.path.isfile(os.path.join(target, "index.html")):
        return True
    return False


def audit_site(site):
    name, base = site["name"], site["dir"]
    pages = []
    for dirpath, _dirs, files in os.walk(base):
        for fn in sorted(files):
            if fn.endswith(".html"):
                pages.append(os.path.relpath(os.path.join(dirpath, fn), base))
    pages.sort()

    issues = []
    warnings = []
    info = {"site": name, "pages": []}
    titles = {}
    descriptions = {}
    canonicals = {}

    for rel in pages:
        p = load(os.path.join(base, rel))
        url_path = clean_url_for(rel)
        is_test = url_path.rstrip("/").endswith("test-qr")
        rec = {"path": url_path, "title": p.title, "h1": None}
        add = lambda msg: issues.append(f"{name} {url_path}: {msg}")
        warn = lambda msg: warnings.append(f"{name} {url_path}: {msg}")

        if not p.title:
            add("missing <title>")
        else:
            if len(p.title) > 65:
                warn(f"title is {len(p.title)} chars (>65)")
            if len(p.title) < 15:
                warn(f"title is short ({len(p.title)} chars)")
            titles.setdefault(p.title, []).append(url_path)

        desc = p.meta.get("description", "")
        if not desc and not is_test:
            add("missing meta description")
        else:
            if not 50 <= len(desc) <= 170:
                warn(f"meta description is {len(desc)} chars")
            descriptions.setdefault(desc, []).append(url_path)

        canonical = None
        for tag, a in p.links:
            if tag == "link" and a.get("rel") == "canonical":
                canonical = a.get("href")
        is_404 = url_path.rstrip("/").endswith("404")
        is_test = url_path.rstrip("/").endswith("test-qr")
        if not canonical and not is_404 and not is_test:
            add("missing canonical")
        if canonical:
            canon_path = url_path
            if not canonical.startswith("https://"):
                add(f"canonical is not absolute https: {canonical}")
            elif urlparse(canonical).path != canon_path:
                add(f"canonical path {urlparse(canonical).path} != page path {canon_path}")
            canonicals.setdefault(canonical, []).append(url_path)
        rec["canonical"] = canonical

        robots = p.meta.get("robots", "")
        if is_404 and "noindex" not in robots:
            add("404 page is indexable")
        if not is_404 and not is_test and "noindex" in robots:
            add("public page is noindex")

        if not p.lang:
            add("missing <html lang>")
        if not p.meta.get("viewport"):
            add("missing viewport meta")
        # is_test was resolved above

        h1s = [t for lvl, t, hidden in p.headings if lvl == 1 and not hidden]
        rec["h1"] = h1s
        if len(h1s) == 0 and not is_test:
            add("no <h1>")
        elif len(h1s) > 1:
            add(f"{len(h1s)} <h1> elements")
        elif h1s and len(h1s[0]) > 90:
            warn(f"h1 is {len(h1s[0])} chars")

        visible = [h for h in p.headings if not h[2]]
        if visible and visible[0][0] != 1:
            warn("first heading is not an h1")

        for a in p.imgs:
            src = a.get("src", "")
            if not src and "hidden" in a:
                continue
            if not src:
                add("img without src")
                continue
            if src.startswith("data:"):
                continue
            target = resolve(base, rel, src)
            if target and not exists(target):
                add(f"broken image {src}")
            if "alt" not in a and "aria-hidden" not in a:
                warn(f"img without alt: {src}")

        seen_ids = set()
        for i in p.ids:
            if i in seen_ids:
                add(f"duplicate id #{i}")
            seen_ids.add(i)

        for a in p.anchors:
            href = a.get("href", "")
            if not href:
                add(f"anchor without href: {a.get('class', '')}")
                continue
            if href.startswith("#"):
                if len(href) > 1 and href[1:] not in seen_ids:
                    add(f"in-page link to missing id {href}")
                continue
            if href.startswith("javascript:"):
                add("javascript: link")
                continue
            target = resolve(base, rel, href)
            if target is None:
                if href.startswith("http://"):
                    add(f"insecure http link {href}")
                continue
            if not exists(target):
                add(f"broken link {href}")
            if a.get("target") == "_blank" and "noopener" not in (a.get("rel") or ""):
                warn(f"target=_blank without rel=noopener: {href}")

        for a in p.scripts:
            if a.get("src"):
                target = resolve(base, rel, a["src"])
                if target and not exists(target):
                    add(f"missing script {a['src']}")
        for a in p.styles:
            if a.get("href"):
                target = resolve(base, rel, a["href"])
                if target and not exists(target):
                    add(f"missing stylesheet {a['href']}")

        for block in p.jsonld:
            try:
                json.loads(block)
            except Exception as exc:
                add(f"invalid JSON-LD ({exc})")

        for key in ("og:title", "og:description", "og:type"):
            if key not in p.meta:
                warn(f"missing {key}")
        if not any(k.startswith("og:image") for k in p.meta) and not is_404:
            warn("missing og:image")
        if p.meta.get("twitter:card") and not any(k.startswith("og:image") for k in p.meta):
            warn("twitter card without og:image")

        inline = re.findall(r'\son(?:click|load|error|mouseover)\s*=', p.raw, re.I)
        if inline:
            add(f"{len(inline)} inline event handler(s)")
        if "eval(" in p.raw:
            warn("eval( in page source")
        if "your-domain" in p.raw:
            add("placeholder domain 'your-domain' still in page")
        info["pages"].append(rec)

    for title, paths in titles.items():
        if len(paths) > 1:
            issues.append(f"{name}: duplicate title on {paths}")
    for desc, paths in descriptions.items():
        if len(paths) > 1:
            warnings.append(f"{name}: duplicate meta description on {paths}")
    for canon, paths in canonicals.items():
        if len(paths) > 1:
            issues.append(f"{name}: duplicate canonical {canon} on {paths}")

    # sitemap
    sm_path = os.path.join(base, "sitemap.xml")
    sitemap_urls = []
    if not os.path.isfile(sm_path):
        issues.append(f"{name}: missing sitemap.xml")
    else:
        raw = open(sm_path, encoding="utf-8").read()
        sitemap_urls = re.findall(r"<loc>([^<]+)</loc>", raw)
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
        if not raw.lstrip().startswith("<?xml"):
            warnings.append(f"{name}: sitemap has no XML declaration")
        if "<urlset" not in raw:
            issues.append(f"{name}: sitemap has no <urlset>")
        seen = set()
        for u in sitemap_urls:
            if u in seen:
                issues.append(f"{name}: duplicate sitemap entry {u}")
            seen.add(u)
            path = urlparse(u).path
            target = os.path.join(base, path.lstrip("/"))
            if path.endswith("/"):
                target = os.path.join(base, path.strip("/"), "index.html")
            elif not path.endswith(".html"):
                target = target + ".html"
            if not exists(os.path.join(base, path.lstrip("/"))):
                if not os.path.isfile(target):
                    issues.append(f"{name}: sitemap URL not built: {u}")
        listed = {urlparse(u).path for u in sitemap_urls}
        for rec in info["pages"]:
            path = rec["path"]
            if path.rstrip("/").endswith("404") or path.rstrip("/").endswith("test-qr"):
                continue
            if path not in listed:
                issues.append(f"{name}: page missing from sitemap {path}")

    # robots.txt
    rb_path = os.path.join(base, "robots.txt")
    if not os.path.isfile(rb_path):
        issues.append(f"{name}: missing robots.txt")
    else:
        rb = open(rb_path, encoding="utf-8").read()
        if "Sitemap:" not in rb:
            warnings.append(f"{name}: robots.txt has no Sitemap line")
        if re.search(r"^Disallow:\s*/\s*$", rb, re.M):
            issues.append(f"{name}: robots.txt blocks the whole site")

    info["issues"] = issues
    info["warnings"] = warnings
    return info


def main():
    out = {"sites": []}
    failed = 0
    for site in SITES:
        if not os.path.isdir(site["dir"]):
            continue
        info = audit_site(site)
        out["sites"].append(info)
        pages = info["pages"]
        print(f"\n=== {info['site']}: {len(pages)} pages ===")
        for err in info["issues"]:
            print(f"  FAIL {err}")
        for warn in info["warnings"]:
            print(f"  WARN {warn}")
        print(f"  {len(info['issues'])} failures, {len(info['warnings'])} warnings")
        failed += len(info["issues"])
    if "--json" in sys.argv:
        print(json.dumps(out, indent=2))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
