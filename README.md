<p align="center">
  <img src="assets/banner.svg" alt="Zyph Language: a hidden code language for Banglish and English" width="100%">
</p>

<p align="center">
  <img alt="Spec" src="https://img.shields.io/badge/spec-v1.0-6B0F1A">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-6B0F1A">
  <img alt="Works offline" src="https://img.shields.io/badge/offline-100%25-6B0F1A">
  <img alt="Android" src="https://img.shields.io/badge/android-5.0%2B-6B0F1A">
</p>

# Zyph Language

**Zyph** is a small hidden code language. You write Banglish or English, and Zyph turns every letter into a two digit number. The same table turns the numbers back into text.

```text
Hello World   ->   16 88 27 27 28 34 77 28 19 27 66
ami valo achi ->   00 29 18 34 99 00 27 28 34 00 44 16 18
```

This repository holds everything about the language: the written specification, reference implementations in Python and JavaScript, a shared test suite, and the Zyph Android app (a few MB, fully offline).

> Zyph is an encoding for fun and light privacy. It is **not encryption**. Anyone with the table can read it, and a short message can be broken by hand. Do not use it to protect secrets. See [SECURITY.md](SECURITY.md).

## The code table

| Letter | Code | Letter | Code | Letter | Code | Letter | Code |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| A | `00` | H | `16` | O | `28` | V | `99` |
| B | `22` | I | `18` | P | `26` | W | `77` |
| C | `44` | J | `23` | Q | `24` | X | `55` |
| D | `66` | K | `25` | R | `19` | Y | `33` |
| E | `88` | L | `27` | S | `17` | Z | `11` |
| F | `12` | M | `29` | T | `15` | | |
| G | `14` | N | `32` | U | `13` | | |

A space between words is **`34`**. Case is ignored when encoding, so `Hello` and `HELLO` give the same code.

| Input | Written as | Why |
|---|---|---|
| Space or tab | `34` | Word separator |
| New line | new line | Lines stay lines, they have no code |
| `0`-`9`, `[`, `]` | `[5]`, `[[]`, `[]]` | Wrapped in brackets so a digit is never mistaken for a code |
| Everything else (`, . ! ?` and other symbols, Bangla letters, emoji) | unchanged | Passes through as it is |

Codes are written with one space between them (`22 33 88`). The compact form without spaces (`223388`) is also valid, and every decoder reads both.

## Quick start

### Python

```bash
cd reference/python
python zyph.py encode "Hello World"          # 16 88 27 27 28 34 77 28 19 27 66
python zyph.py decode "22 33 88" --case upper   # BYE
echo "ami valo achi" | python zyph.py encode
```

```python
import zyph
zyph.encode("Hello World")        # '16 88 27 27 28 34 77 28 19 27 66'
zyph.decode("22 33 88").text      # 'bye'
```

### JavaScript

```bash
cd reference/javascript
node cli.js encode "Hello World"
node cli.js decode "16 88 27 27 28" --case title
```

```js
const Zyph = require('./zyph.js');
Zyph.encode('Hello World');                 // '16 88 27 27 28 34 77 28 19 27 66'
Zyph.decode('22 33 88', { case: 'upper' }); // { text: 'BYE', unmatched: 0 }
```

### In the browser

[`ui/index.html`](ui/index.html) is the complete app in one file. Open it in any browser, or publish the `ui` folder with GitHub Pages (the included `pages.yml` workflow does this).

## The Android app

The app is the same interface wrapped in a WebView. Everything happens on the phone: no internet permission, no accounts, no tracking, no AI.

- **Encode**: type Banglish or English and watch the code appear as tiles (code on top, letter below), or as plain text. Copy, Share, Save as TXT and Favourite are one tap away.
- **Decode**: paste a code and read the text in `abc`, `Abc` or `ABC`. Unknown codes show as `?`, and the warning lists which codes were not recognised.
- **Key**: the full table as tappable tiles. Search by letter or code, tap a tile to copy one code, or copy the full key.
- **History and Favourites**: results you copy, share or save are kept on the device. Star the ones you want to keep, export them as a TXT file, or clear everything with a confirmation. Turn history off or choose its size in Settings.
- **Bangla and English interface**: switch in Settings. Only the app text changes; the Zyph code never does.
- **Settings**: Appearance, Language, Encoding, Decoding, Behavior, Data management and About, each with a short description, reset and delete-all confirmations, and haptic feedback.
- **About**: version, developer, website, repository, latest APK, portfolio, bug report, share, and the privacy policy.
- **Open in Decode / Open in Encode** sends a result to the other tab, and your text is kept when you switch tabs.

Colors are maroon and white in both themes. The privacy policy is in [PRIVACY.md](PRIVACY.md).

### Get the APK

Open **Releases** on the right of the repository page and download `Zyph.apk` from the newest release. A new release is published automatically after every push; a tag such as `v1.0.0` gives it that name. The file is also under **Actions, Android APK, Artifacts**. Setup steps, including how to do everything from a phone, are in [docs/GITHUB-SETUP.md](docs/GITHUB-SETUP.md).

To build locally you need JDK 17, the Android SDK and Gradle 8.7:

```bash
cd android
gradle assembleRelease
# android/app/build/outputs/apk/release/app-release.apk
```

The APK is signed with the debug key so it installs directly. Use your own keystore for Google Play.

## Repository layout

```text
Zyph-Language/
├── docs/
│   ├── SPEC.md              Language specification (normative)
│   ├── GITHUB-SETUP.md      Publish the repo and build the APK, phone friendly
│   ├── UPDATING.md          Build and update the APK, add a Bengali font
│   └── DESIGN.md            Why Zyph works the way it does
├── spec/test-vectors.json   Conformance tests shared by every implementation
├── reference/
│   ├── python/              zyph.py, tests, CLI
│   └── javascript/          zyph.js, tests, CLI
├── ui/index.html            The app and web playground (single file)
├── PRIVACY.md               Privacy policy
├── android/                 Android project that wraps ui/
├── tools/                   sync_core.py, gen_vectors.py
├── assets/                  Logo, banner, social preview
└── .github/                 Workflows, issue and pull request templates
```

## Specification and conformance

The language is defined in [docs/SPEC.md](docs/SPEC.md). An implementation is conformant when it passes every case in [spec/test-vectors.json](spec/test-vectors.json). Run the reference tests:

```bash
python -m unittest discover -s reference/python
node reference/javascript/test.js
python tools/sync_core.py --check
```

## Roadmap

- Implementations in more languages (Go, Rust, Java, C). Pull requests welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).
- Optional key rotation (a shifted table) as an extension, clearly separated from the base language.
- Localized app interface (Bangla).

## Contributing

Bug reports, new implementations and documentation fixes are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md) first.

## Author

Created and maintained by **[Abu Saeed](https://isaeedx.vercel.app)**. Portfolio and contact: [isaeedx.vercel.app](https://isaeedx.vercel.app).

Official website: [zyphl.vercel.app](https://zyphl.vercel.app/).

## License

[MIT](LICENSE) © 2026 Abu Saeed
