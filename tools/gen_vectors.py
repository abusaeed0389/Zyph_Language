#!/usr/bin/env python3
"""Regenerate spec/test-vectors.json from the Python reference implementation.

Review the diff by hand before committing: the vectors are the contract that
every Zyph implementation is tested against.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "reference", "python"))
import zyph  # noqa: E402

ENCODE = [
    ("empty", ""),
    ("single letter", "a"),
    ("hello world", "Hello World"),
    ("case is ignored", "bYe"),
    ("banglish", "ami valo achi"),
    ("digits are escaped", "abc123"),
    ("brackets are escaped", "a[b]"),
    ("punctuation passes through", "Hi, you!"),
    ("newline is kept", "a\nb"),
    ("crlf drops the CR", "a\r\nb"),
    ("tab becomes space", "a\tb"),
    ("each space is a code", "a  b"),
    ("leading and trailing space", " a "),
    ("non-ascii passes through", "ami \u09ac\u09be\u0982\u09b2\u09be"),
    ("emoji passes through", "a\U0001F600b"),
    ("non-breaking space", "a\u00a0b"),
    ("all letters", "abcdefghijklmnopqrstuvwxyz"),
]

DECODE = [
    ("empty", ""),
    ("hello world", "16 88 27 27 28 34 77 28 19 27 66"),
    ("compact form", "22113334"),
    ("spaced and compact mix", "22 1133 34"),
    ("newline is kept", "00\n22"),
    ("crlf is a newline", "00\r\n22"),
    ("title case restarts after space", "16 18 34 16 18"),
    ("title case restarts after newline", "16 18\n16 18"),
    ("unknown pair", "01"),
    ("unknown pair among letters", "16 01 18"),
    ("lone digit", "1"),
    ("odd digit run", "123"),
    ("escaped digit", "16 [5] 18"),
    ("escaped bracket", "[[] [\u005d]"),
    ("stray bracket passes through", "[ 16"),
    ("punctuation passes through", "16 18 , 34 33 28 13 !"),
    ("extra whitespace is ignored", "  16   18  "),
    ("non-ascii passes through", "16 \u09ac"),
    ("escaped emoji", "[\U0001F600]"),
]

vectors = {
    "spec_version": zyph.VERSION,
    "encode": [],
    "decode": [],
}
for name, text in ENCODE:
    vectors["encode"].append({
        "name": name,
        "input": text,
        "spaced": zyph.encode(text),
        "compact": zyph.encode(text, compact=True),
    })
for name, code in DECODE:
    row = {"name": name, "input": code}
    for case in ("lower", "title", "upper"):
        r = zyph.decode(code, case)
        row[case] = r.text
        row["unmatched"] = r.unmatched
    vectors["decode"].append(row)

out = os.path.join(ROOT, "spec", "test-vectors.json")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(vectors, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("wrote", out, len(vectors["encode"]), "encode,", len(vectors["decode"]), "decode")
