# Design notes

Why Zyph looks the way it does. None of this is normative; the rules are in [SPEC.md](SPEC.md).

## A table you can hold in your head

Zyph has one table of 27 entries and six encoding rules. A person with the table can encode and decode on paper. That is the whole point: no keys to manage, no tools required.

## Two digits, always

Every code is exactly two digits. A decoder can therefore read any run of digits two at a time, and the compact form (`223388`) is unambiguous without separators.

## Digits are escaped, symbols are not

Plain digits in the text would look like code pairs, so they are written as `[5]`. Brackets are escaped for the same reason (`[[]`, `[]]`). Other symbols cannot be confused with digits, so they pass through. This keeps punctuation readable and keeps the decoder simple.

## Spaces get a code, new lines do not

A space inside a line must survive as a word break, so it has code `34`. A new line is already visible structure in any text file, so it stays as a new line.

## Case is lost on purpose

The table has one code per letter. Decoding offers three display modes (`abc`, `Abc`, `ABC`) instead of storing case, which keeps the code short and the table small.

## Unknown codes never stop a decode

Real messages get edited, truncated and mistyped. The decoder prints `?` for what it cannot read and carries on, and tells the user how many it skipped.

## One implementation of the rules per language, one set of tests

Every implementation is checked against the same JSON vectors. The app's interface embeds the JavaScript reference code verbatim; `tools/sync_core.py --check` fails CI if they drift apart.

## The app

The interface is a single offline HTML file wrapped in an Android WebView. It is the same file the web playground serves, so there is one UI to maintain and the APK stays around 2 MB. Maroon and white are the brand colors; the dark theme uses a deep maroon background and the light theme a faint rose white. The logo is a white diamond, the "key", surrounded by eight dots, the "pairs".
