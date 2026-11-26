#!/usr/bin/env python3
"""Live crawl of a deployed site: status codes, links, 404 page and headers.

    python3 tests/live_audit.py https://easyqr-73ydnd-preview.freebuff.site
"""
import re
import sys
import urllib.request
import urllib.error
from urllib.parse import urljoin, urlparse

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")


def get(url, accept="text/html,application/xhtml+xml"):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return resp.status, resp.read().decode("utf-8", "replace"), dict(resp.headers), resp.geturl()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8", "replace"), dict(exc.headers), url
    except Exception as exc:  # noqa: BLE001
        return 0, str(exc), {}, url


def main():
    origin = sys.argv[1].rstrip("/")
    pages = ["/", "/about", "/contact", "/privacy", "/guides/", "/ar/guides/",
             "/guides/website-link-qr-code", "/ar/guides/website-link-qr-code",
             "/guides/wifi-qr-code-guests", "/guides/restaurant-menu-qr-code",
             "/guides/vcard-qr-code-business-card", "/guides/why-qr-code-not-scanning",
             "/guides/wifi-qr-codes"]
    if "--freeqr" in sys.argv:
        pages = ["/", "/url-qr", "/wifi-qr", "/text-qr", "/email-qr", "/phone-qr", "/sms-qr",
                 "/whatsapp-qr", "/location-qr", "/business-card", "/menu-qr", "/qr-reader",
                 "/about", "/privacy", "/terms"]

    failures = []
    seen = set()
    internal = set()

    for path in pages:
        url = origin + path
        status, body, headers, final = get(url)
        if status != 200:
            failures.append(f"page {path} -> {status}")
            continue
        if "text/html" not in headers.get("Content-Type", ""):
            failures.append(f"page {path} wrong content-type {headers.get('Content-Type')}")
        canon = re.search(r'<link rel="canonical" href="([^"]+)"', body)
        if not canon:
            failures.append(f"page {path} has no canonical")
        for href in re.findall(r'href="([^"#]+)', body):
            if re.match(r"^(https?://|mailto:|tel:|sms:|javascript:)", href):
                continue
            internal.add((path, href))

    for path, href in sorted(internal):
        target = urljoin(origin + path, href)
        if urlparse(target).netloc != urlparse(origin).netloc:
            continue
        if target in seen:
            continue
        seen.add(target)
        status, body, headers, final = get(target)
        if status != 200:
            failures.append(f"link from {path}: {href} -> {status}")

    # Check the assets the page actually asks for (names are content hashed
    # in the production build, so they cannot be hardcoded here).
    home = get(origin + "/")[1]
    site_assets = re.findall(r'<script[^>]+src="([^"]+)"', home)
    site_assets += re.findall(r'<link rel="stylesheet" href="([^"]+)"', home)
    # Same-origin references only; the host injects a third-party beacon script.
    site_assets = [a for a in site_assets if not re.match(r'^(https?:)?//', a)]
    for asset in site_assets + ["/img/og-cover.png"]:
        status, body, headers, final = get(origin + "/" + asset.lstrip("/"), accept="*/*")
        if status != 200:
            failures.append(f"asset {asset} -> {status}")
        elif asset.endswith(".png") and "image/png" not in headers.get("Content-Type", ""):
            failures.append(f"asset {asset} content-type {headers.get('Content-Type')}")

    # unknown page must return the styled 404 with noindex, and must not be cached
    status, body, headers, final = get(origin + "/this-page-does-not-exist-9f3a")
    if status != 404:
        failures.append(f"unknown URL -> {status} (expected 404)")
    if "noindex" not in body:
        failures.append("404 page is missing noindex")
    if "text/html" not in headers.get("Content-Type", ""):
        failures.append(f"404 content-type {headers.get('Content-Type')}")
    if "no-store" not in headers.get("Cache-Control", ""):
        failures.append(f"404 cache-control {headers.get('Cache-Control')}")

    # a missing asset must stay a plain 404 (no HTML page)
    status, body, headers, final = get(origin + "/js/missing-file.js", accept="*/*")
    if status != 404:
        failures.append(f"missing asset -> {status}")

    status, body, headers, _ = get(origin + "/robots.txt", accept="text/plain")
    if status != 200 or "Sitemap:" not in body:
        failures.append(f"robots.txt -> {status}")
    status, body, headers, _ = get(origin + "/sitemap.xml", accept="application/xml")
    if status != 200 or "<urlset" not in body:
        failures.append(f"sitemap.xml -> {status}")

    status, body, headers, _ = get(origin + "/.html")
    print(f"checked {len(pages)} pages, {len(seen)} links, {len(failures)} failures")
    for f in failures:
        print("  FAIL", f)
    hdr = get(origin + "/")[2]
    print("headers:", {k: v for k, v in hdr.items() if k.lower() in
                        ("content-type", "cache-control", "strict-transport-security",
                         "x-content-type-options", "content-security-policy", "server")})
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
