#!/usr/bin/env python3
"""Inlines the small tool-page stylesheet into the pages that need it.

build_site.py copies nothing from easyqr/css/ (every stylesheet there is hashed
and emitted by the build), so a plain <link> to css/tools.css would 404. The
file is only a couple of kilobytes and it is used by two pages, so inlining it
costs less than another request and keeps the shared stylesheet untouched.

Run after tools/build_new_tools.py and before build_site.py.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "easyqr"
LINK = '<link rel="stylesheet" href="/css/tools.css">'


def main():
    css = (SRC / "css" / "tools.css").read_text(encoding="utf-8").strip()
    style = "<style>\n" + css + "\n</style>"
    count = 0
    for page in SRC.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        if LINK not in text:
            continue
        page.write_text(text.replace(LINK, style), encoding="utf-8")
        count += 1
    print(f"inlined tool styles into {count} pages")


if __name__ == "__main__":
    main()
