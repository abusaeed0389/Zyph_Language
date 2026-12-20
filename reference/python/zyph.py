#!/usr/bin/env python3
"""Zyph Language - Python reference implementation (spec v1.0).

(c) Abu Saeed - https://isaeedx.vercel.app - MIT License

Usage as a library::

    import zyph
    zyph.encode("Hello World")              # '16 88 27 27 28 34 77 28 19 27 66'
    zyph.decode("22 33 88")                 # DecodeResult(text='bye', unmatched=0)

Usage as a command::

    python zyph.py encode "Hello World"
    python zyph.py decode "22 33 88" --case upper
    echo "ami valo achi" | python zyph.py encode
"""
from __future__ import annotations

import argparse
import re
import sys
from typing import List, NamedTuple, Optional

VERSION = "1.0"
SPACE_CODE = "34"

MAP = {
    "A": "00", "B": "22", "C": "44", "D": "66", "E": "88", "F": "12", "G": "14",
    "H": "16", "I": "18", "J": "23", "K": "25", "L": "27", "M": "29", "N": "32",
    "O": "28", "P": "26", "Q": "24", "R": "19", "S": "17", "T": "15", "U": "13",
    "V": "99", "W": "77", "X": "55", "Y": "33", "Z": "11",
}
REV = {code: letter for letter, code in MAP.items()}

# Whitespace set, identical in every Zyph implementation (spec section 4.1).
_WS = "\t\x0b\x0c \u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff"
_WS_ONE = re.compile("^[" + _WS + "]$")
_DECODE = re.compile(
    r"\[(.)\]|([0-9]{2})|([0-9])|(\r?\n)|([" + _WS + r"\r])|(.)", re.DOTALL
)
_CASES = ("lower", "title", "upper")


class Token(NamedTuple):
    kind: str   # 'l' letter/space code, 'x' passthrough, 'br' newline, 'sp' space, 'bad'
    s: str      # text contributed to the output


class DecodeResult(NamedTuple):
    text: str
    unmatched: int


def tokens_encode(text: str) -> List[Token]:
    out: List[Token] = []
    for ch in text:
        if ("a" <= ch <= "z") or ("A" <= ch <= "Z"):
            out.append(Token("l", MAP[ch.upper()]))
        elif ch == "\n":
            out.append(Token("br", "\n"))
        elif ch == "\r":
            continue
        elif _WS_ONE.match(ch):
            out.append(Token("l", SPACE_CODE))
        elif ch in "0123456789[]":
            out.append(Token("x", "[" + ch + "]"))
        else:
            out.append(Token("x", ch))
    return out


def encode(text: str, compact: bool = False) -> str:
    """Encode Banglish/English text into Zyph code."""
    out: List[str] = []
    prev = False
    for tok in tokens_encode(text):
        if tok.kind == "br":
            out.append("\n")
            prev = False
        else:
            out.append((" " if prev and not compact else "") + tok.s)
            prev = True
    return "".join(out)


def decode(code: str, case: str = "lower") -> DecodeResult:
    """Decode Zyph code. ``case`` is 'lower', 'title' or 'upper'."""
    if case not in _CASES:
        raise ValueError("case must be one of %s" % (_CASES,))
    out: List[str] = []
    unmatched = 0
    start = True
    for m in _DECODE.finditer(code):
        if m.group(1) is not None:
            out.append(m.group(1))
            start = False
        elif m.group(2) is not None:
            c = m.group(2)
            if c == SPACE_CODE:
                out.append(" ")
                start = True
            elif c in REV:
                letter = REV[c]
                if case == "upper" or (case == "title" and start):
                    out.append(letter)
                else:
                    out.append(letter.lower())
                start = False
            else:
                unmatched += 1
                out.append("?")
                start = False
        elif m.group(3) is not None:
            unmatched += 1
            out.append("?")
            start = False
        elif m.group(4) is not None:
            out.append("\n")
            start = True
        elif m.group(5) is not None:
            pass  # separator, ignored
        else:
            out.append(m.group(6))
            start = False
    return DecodeResult("".join(out), unmatched)


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(prog="zyph", description="Zyph %s - hidden code language" % VERSION)
    sub = p.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("encode", help="text -> code")
    e.add_argument("text", nargs="*")
    e.add_argument("--compact", action="store_true", help="no spaces between codes")
    d = sub.add_parser("decode", help="code -> text")
    d.add_argument("code", nargs="*")
    d.add_argument("--case", choices=_CASES, default="lower")
    sub.add_parser("key", help="print the code table")
    a = p.parse_args(argv)

    if a.cmd == "key":
        for k, v in MAP.items():
            print("%s=%s" % (k, v))
        print("SPACE=" + SPACE_CODE)
        return 0

    words = a.text if a.cmd == "encode" else a.code
    data = " ".join(words) if words else sys.stdin.read().rstrip("\n")
    if a.cmd == "encode":
        print(encode(data, compact=a.compact))
    else:
        r = decode(data, case=a.case)
        print(r.text)
        if r.unmatched:
            print("warning: %d unmatched code(s) shown as ?" % r.unmatched, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
