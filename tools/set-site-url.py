#!/usr/bin/env python3
"""Change the website address in every file.

Usage (run from the website folder):
  python tools/set-site-url.py https://NEW-NAME.github.io/ https://github.com/NEW-NAME/NEW-NAME.github.io
"""
import pathlib, re, sys

if len(sys.argv) != 3:
    sys.exit(__doc__)
new_site = sys.argv[1].rstrip("/") + "/"
new_repo = sys.argv[2].rstrip("/")
if not new_site.startswith("https://") or not new_repo.startswith("https://github.com/"):
    sys.exit("Both addresses must start with https://, and the second must be a github.com address.")
root = pathlib.Path(__file__).resolve().parent.parent
home = (root / "index.html").read_text(encoding="utf-8")
old_site = re.search(r'rel="canonical" href="([^"]+)"', home).group(1)
contact = (root / "contact.html").read_text(encoding="utf-8")
old_repo = re.search(r'href="(https://github\.com/[^"]+)/issues/new"', contact).group(1)
changed = 0
for path in root.rglob("*"):
    if path.suffix not in {".html", ".xml", ".txt", ".csv", ".md"} or ".git" in path.parts:
        continue
    raw = path.read_bytes().decode("utf-8")
    text = raw.replace(old_repo, new_repo).replace(old_site, new_site)
    if text != raw:
        path.write_bytes(text.encode("utf-8"))
        changed += 1
print(f"Updated {changed} files: {old_site} -> {new_site}")
