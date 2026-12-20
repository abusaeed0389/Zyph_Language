# Zyph Language Specification

**Version 1.0** · December 2026 · Author: [Abu Saeed](https://isaeedx.vercel.app)

The key words MUST, MUST NOT, SHOULD and MAY are used as in RFC 2119. This document is normative. The files in [`spec/test-vectors.json`](../spec/test-vectors.json) are the executable form of this specification.

## 1. Overview

Zyph is a character level substitution code. It maps the 26 letters of the Latin alphabet to two digit numbers and maps the space to `34`. It is meant for writing Banglish (Bangla in Latin letters) and English in a form that does not read as text at a glance.

Goals: small enough to learn from one table, identical results in every implementation, readable without special tools.

Non-goals: confidentiality. Zyph is a fixed public substitution (see section 11).

## 2. Terms

- **Text**: a sequence of Unicode code points.
- **Code**: the Zyph form of a text, also a sequence of Unicode code points.
- **Code pair**: two ASCII digits, such as `16`.
- **Token**: one unit produced while encoding or decoding.
- **Whitespace**: the set defined in 4.1. A **line break** is U+000A (LF) and is not whitespace in this specification.

## 3. The table

| Letter | Code | Letter | Code | Letter | Code | Letter | Code |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| A | `00` | H | `16` | O | `28` | V | `99` |
| B | `22` | I | `18` | P | `26` | W | `77` |
| C | `44` | J | `23` | Q | `24` | X | `55` |
| D | `66` | K | `25` | R | `19` | Y | `33` |
| E | `88` | L | `27` | S | `17` | Z | `11` |
| F | `12` | M | `29` | T | `15` | | |
| G | `14` | N | `32` | U | `13` | | |

- The space code is **`34`**.
- The table has 27 assigned pairs. The other 73 pairs (for example `01`, `20`, `98`) are **unassigned** and reserved for future versions. A version 1.0 decoder MUST treat them as unmatched (5.4).
- The table is a bijection: no two symbols share a code.

## 4. Encoding

Encoding turns a text into a code. Input is processed one Unicode code point at a time, in order. Each code point yields at most one token, chosen by the first matching rule:

| # | Code point | Token |
|---|---|---|
| 1 | ASCII letter `A-Z` or `a-z` | The code pair of its uppercase form |
| 2 | LF (U+000A) | A line break |
| 3 | CR (U+000D) | Nothing (dropped) |
| 4 | Whitespace (4.1) | `34` |
| 5 | ASCII digit `0-9`, `[` or `]` | The code point wrapped in brackets: `[5]`, `[[]`, `[]]` |
| 6 | Anything else | The code point unchanged |

### 4.1 Whitespace

Whitespace is exactly these code points: U+0009, U+000B, U+000C, U+0020, U+00A0, U+1680, U+2000 to U+200A, U+2028, U+2029, U+202F, U+205F, U+3000, U+FEFF. (U+000A and U+000D are handled by rules 2 and 3.) Every implementation MUST use this exact set so that results are identical everywhere.

### 4.2 Output format

The tokens are joined into the output:

- **Spaced form (standard).** A single U+0020 separates two consecutive tokens. No separator is written next to a line break, so a line never starts or ends with a separator.
- **Compact form.** Tokens are joined with no separator.

Encoders MUST support the spaced form and SHOULD offer the compact form. Both forms MUST be accepted by decoders. Encoders MUST NOT emit anything other than the rules above (no trailing newline, no byte order mark).

### 4.3 Properties

Encoding is not injective on arbitrary text: case, CR, and the kind of whitespace (space, tab, no-break space and so on) are lost. For any text `t`, `decode(encode(t))` equals `t` with ASCII letters lowercased, CR removed and every whitespace character replaced by U+0020.

## 5. Decoding

Decoding turns a code into text. A decoder reads the input left to right. At each position it applies the **first** matching rule from this list, consumes the matched characters and produces one token:

| # | Matches | Token |
|---|---|---|
| 1 | `[`, any one code point, `]` | That one code point (escape) |
| 2 | Two ASCII digits | The letter for the pair, a space for `34`, or *unmatched* (5.4) |
| 3 | One ASCII digit (not followed by a second digit) | *Unmatched* |
| 4 | LF, or CR followed by LF | A line break |
| 5 | Whitespace (4.1) or a lone CR | Nothing (separator, ignored) |
| 6 | Any other code point | That code point unchanged |

Rule 1 is tried first, so `[5]` is the digit 5, never the pair `5]`. A `[` that is not part of a complete escape matches rule 6 and passes through.

Because separators are ignored, spaced and compact forms and any mix of them decode the same: `22 11 33 34` and `22113334` both give `bzy ` (the last character is a space).

### 5.1 Letter case

A decoder MUST support three output modes. The mode only affects letters; the default is `lower`.

| Mode | Result |
|---|---|
| `lower` | Every letter lowercase |
| `title` | A letter is uppercase when it is the first token of the text, or the first token after a `34` or a line break. All other letters are lowercase |
| `upper` | Every letter uppercase |

In `title` mode, a token that is a passthrough character, an escape or an unmatched code counts as a token: `[h` decodes to `[h`, not `[H`.

### 5.2 Space token

`34` always produces U+0020. It is the only way a decoded space is produced.

### 5.3 Line breaks

A line break in the input produces LF in the output. It restarts title casing. Line breaks have no code.

### 5.4 Unmatched codes

A code pair with no letter (any unassigned pair) and a lone digit are **unmatched**. The decoder MUST output `?` in their place and SHOULD tell the user how many were unmatched. A decoder MUST NOT fail or stop on unmatched codes.

## 6. Grammar (informative)

```ebnf
code     = { line-break | item | separator } ;
item     = pair | escape | other ;
pair     = digit digit ;
escape   = "[" any-code-point "]" ;
separator= whitespace | "\r" ;
other    = any code point that is not a digit, "[" , whitespace, CR or LF ;
```

Where this grammar and section 5 differ, section 5 decides.

## 7. Examples

| Text | Spaced code |
|---|---|
| `BYE` | `22 33 88` |
| `Hello World` | `16 88 27 27 28 34 77 28 19 27 66` |
| `ami valo achi` | `00 29 18 34 99 00 27 28 34 00 44 16 18` |
| `Hi, you!` | `16 18 , 34 33 28 13 !` |
| `abc123` | `00 22 44 [1] [2] [3]` |
| `a[b]` | `00 [[] 22 []]` |

Decoding `16 01 18` gives `h?i` with one unmatched code.

## 8. Text encoding and files

- Texts and codes MUST be exchanged as UTF-8 without a byte order mark.
- Zyph code stored in a file SHOULD use the extension `.zyph` and the media type `text/x-zyph`. These are recommendations and are not registered.
- Characters outside ASCII pass through unchanged, so Bangla script, emoji and other text survive a round trip. Zyph does not transliterate Bangla script into Banglish.

## 9. Conformance

An implementation is **conformant with Zyph 1.0** if, for every case in `spec/test-vectors.json`, it produces the listed output. The file contains:

- `encode` cases: input text, expected spaced form and expected compact form.
- `decode` cases: input code, expected text in each of the three modes, and the expected number of unmatched codes.

Implementations SHOULD also run the vectors in CI. To add a case, edit `tools/gen_vectors.py`, regenerate, and review the diff by hand.

## 10. Versioning

The version is `MAJOR.MINOR`. A new MINOR adds behavior without changing how valid version 1.0 codes decode. A new MAJOR may change the table or the rules. The unassigned pairs are reserved so that a MINOR can assign them without breaking existing codes. Every release records its changes in [CHANGELOG.md](../CHANGELOG.md).

## 11. Security considerations

Zyph is a monoalphabetic substitution with a public key. It offers no confidentiality: anyone can decode it with this document, and the statistical patterns of the underlying language remain visible even without the table. Use real encryption for anything private. Implementations in security sensitive contexts SHOULD say so to their users.

Decoders process untrusted input. They MUST run in time linear in the input length and MUST NOT execute or interpret any part of it.
