#!/usr/bin/env python3
"""Tell Bing and other IndexNow search engines about every page in sitemap.xml.

Publish the site first, then run from the website folder:
  python tools/submit-indexnow.py
"""
import json, pathlib, re, urllib.request
from urllib.parse import urlparse

root = pathlib.Path(__file__).resolve().parent.parent
urls = re.findall(r"<loc>(.*?)</loc>", (root / "sitemap.xml").read_text(encoding="utf-8"))
key = next(p.stem for p in root.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem))
body = {"host": urlparse(urls[0]).netloc, "key": key, "keyLocation": f"{urls[0]}{key}.txt", "urlList": urls}
req = urllib.request.Request("https://api.indexnow.org/indexnow", json.dumps(body).encode(),
                             {"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req) as r:
    print("IndexNow answered with status", r.status, "for", len(urls), "addresses")
