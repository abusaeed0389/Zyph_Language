#!/usr/bin/env python3
"""Copy the Zyph core from reference/javascript/zyph.js into ui/index.html.

    python tools/sync_core.py           # update ui/index.html
    python tools/sync_core.py --check   # exit 1 if they differ (used by CI)
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "reference", "javascript", "zyph.js")
DST = os.path.join(ROOT, "ui", "index.html")
BLOCK = re.compile(r"/\*ZYPH-CORE-BEGIN\*/.*?/\*ZYPH-CORE-END\*/", re.S)


def read(p):
    with open(p, encoding="utf-8", newline="") as f:
        return f.read()


def main():
    core = BLOCK.search(read(SRC)).group(0)
    html = read(DST)
    if not BLOCK.search(html):
        sys.exit("ui/index.html has no ZYPH-CORE markers")
    new = BLOCK.sub(lambda _m: core, html, count=1)
    if "--check" in sys.argv:
        if new != html:
            sys.exit("ui/index.html is out of date. Run: python tools/sync_core.py")
        print("core in sync")
        return
    if new != html:
        with open(DST, "w", encoding="utf-8", newline="") as f:
            f.write(new)
        print("updated ui/index.html")
    else:
        print("already in sync")


main()
