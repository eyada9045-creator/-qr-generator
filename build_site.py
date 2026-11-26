#!/usr/bin/env python3
"""Production build for the QR Generator site.

Source lives in easyqr/ and is what you edit. The build writes easyqr-dist/,
which is what gets deployed (see easyqr.json):

  * CSS and JS are minified with esbuild.
  * Every asset gets a content hash in its filename, so it can be cached
    forever by the browser and the CDN while HTML stays revalidated.
  * HTML references are rewritten to the hashed names and scripts are
    deferred so the parser is never blocked.

Optional: set SITE_ORIGIN to rewrite the absolute canonical/Open Graph/sitemap
origin at build time (used when hosting somewhere other than the original
domain), e.g. SITE_ORIGIN=https://example.pages.dev python3 build_site.py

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

# Absolute origin baked into the pages (canonical, og:url, JSON-LD, sitemap).
LIVE_ORIGIN = "https://easyqr-73ydnd.freebuff.site"
LIVE_HOST = LIVE_ORIGIN.split("://", 1)[1]
SITE_ORIGIN = os.environ.get("SITE_ORIGIN", "").strip().rstrip("/")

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
    """Point absolute references at SITE_ORIGIN when one is set."""
    if not SITE_ORIGIN:
        return text
    host = SITE_ORIGIN.split("://", 1)[-1]
    return text.replace(LIVE_ORIGIN, SITE_ORIGIN).replace(LIVE_HOST, host)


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

    # 4. Optionally point every absolute URL at the origin this copy is served
    #    from, so a migration needs no source edits.
    if SITE_ORIGIN:
        rewritten = 0
        for path in OUT.rglob("*"):
            if not path.is_file() or path.suffix not in (".html", ".xml", ".txt", ".js", ".json"):
                continue
            original = path.read_text(encoding="utf-8")
            if LIVE_HOST not in original:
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
