#!/usr/bin/env python3
"""Turn a built Hugo site into redirect pages for the GitHub Pages copy.

rockybranches.com is served by a Cloudflare Worker. GitHub Pages serves a
second copy at rockybranches.github.io, which search engines can see as a
duplicate. This script replaces every HTML page in the build with a small
page that sends visitors to the same path on rockybranches.com, and drops
the sitemap so only the main site is offered for indexing.

Usage: pages-redirects.py PUBLIC_DIR
"""

import html
import json
import sys
from pathlib import Path

SITE = "https://rockybranches.com"

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Rocky Branches has moved</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{href}">
<meta http-equiv="refresh" content="0; url={href}">
<script>location.replace({target});</script>
</head>
<body>
<p>This site is now at <a href="{href}">{href}</a>.</p>
</body>
</html>
"""


def url_for(public: Path, page: Path) -> str:
    rel = page.relative_to(public).as_posix()
    if rel == "index.html":
        return SITE + "/"
    if rel.endswith("/index.html"):
        return SITE + "/" + rel[: -len("index.html")]
    return SITE + "/" + rel


def main() -> None:
    public = Path(sys.argv[1])
    count = 0
    for page in public.rglob("*.html"):
        if page.relative_to(public).as_posix() == "404.html":
            # Unknown paths: keep the path the visitor asked for.
            href = SITE + "/"
            target = json.dumps(SITE) + " + location.pathname + location.search + location.hash"
        else:
            href = url_for(public, page)
            target = json.dumps(href) + " + location.search + location.hash"
        page.write_text(PAGE.format(href=html.escape(href), target=target))
        count += 1
    for name in ("sitemap.xml",):
        (public / name).unlink(missing_ok=True)
    print(f"Wrote {count} redirect pages to {SITE}")


if __name__ == "__main__":
    main()
