#!/usr/bin/env python3
"""Repair the one line the generated design edit damaged in build_site.py.

Idempotent: running it twice is harmless.
"""
import pathlib

p = pathlib.Path(__file__).resolve().parent.parent / 'build_site.py'
s = p.read_text(encoding='utf-8')

if "FOOTER_NAVr'<nav" in s:
    s = s.replace("FOOTER_NAVr'<nav", "FOOTER_NAV = re.compile(r'<nav", 1)
    p.write_text(s, encoding='utf-8')
    print('build_site.py repaired')
else:
    print('build_site.py already intact')

compile(s, 'build_site.py', 'exec')
print('build_site.py compiles')
