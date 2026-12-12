#!/usr/bin/env python3
"""Make the built site's own links root-relative.

Zola writes every internal link, image and stylesheet as an absolute https URL
from base_url. Root-relative links keep the site whole however it is reached
(http or https, apex or www), for instance while GitHub Pages is still waiting
for its certificate. The canonical link and the Open Graph tags stay absolute.

Usage: relative-links.py [public-dir]   (the domain is read from public/CNAME)
"""
import pathlib
import re
import sys

public = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")
domain = (public / "CNAME").read_text().strip()
origin = re.escape(f"https://{domain}/")
attr = re.compile(rf'\b(href|src|srcset)="{origin}')
home = re.compile(rf'\bhref="https://{re.escape(domain)}"')
canonical = re.compile(r'<link rel="canonical"[^>]*>')

changed = 0
for page in public.rglob("*.html"):
    text = page.read_text()
    keep = canonical.findall(text)
    new = home.sub('href="/"', attr.sub(r'\1="/', text))
    for tag in keep:  # put the canonical link back as it was
        new = canonical.sub(lambda _m, t=tag: t, new, count=1)
    if new != text:
        page.write_text(new)
        changed += 1
print(f"relative-links: {changed} pages rewritten for {domain}")
