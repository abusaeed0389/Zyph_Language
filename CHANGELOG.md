# Changelog

All notable changes are listed here. The language specification and the app are versioned separately. The specification stays at 1.0; the app is 1.1.0.

## 1.1.0 - 2026-12-21

The Zyph code table, encoding rules, specification and reference implementations are unchanged. All 86 shared checks still pass, and the core block in `ui/index.html` is byte for byte the one in `reference/javascript/zyph.js`.

### App

- New interface in the same maroon and white identity: consistent 20 px line icons, a 4 px spacing grid, 44 px touch targets, toasts instead of button flashes, bottom sheets for confirmations, and short fade and slide animations that respect the reduced motion setting.
- New History tab with Favourites. Results are recorded when you copy, share, save, star or transfer them. Entries can be starred, copied, shared, reopened in the editor, deleted (with Undo) or exported. History can be turned off and limited to 50, 100 or 200 entries. Favourites are never trimmed.
- Save as TXT from Encode, Decode and History, through the Android file picker. No storage permission is needed.
- Confirmations for clearing history, clearing favourites, clearing saved text, resetting settings and deleting all data. Clearing an input box offers Undo.
- Bangla and English interface with a language switch in Settings. The choice is remembered, and the first launch follows the phone language. The Zyph code is never translated.
- Key tab: larger tiles, search by letter or code, tap a tile to copy that code, and the existing Copy full key button.
- Settings are grouped into Appearance, Language, Encoding, Decoding, Behavior, Data management and About Zyph, with a description under each setting.
- About Zyph: logo, version, description, developer credit, official website, GitHub repository, latest APK, developer portfolio, report a bug, share the app and the privacy policy.
- Better empty states and better error messages. The decode warning now lists the unknown codes and explains how to write a digit.
- Text is kept in memory when you switch tabs, and across app restarts only if Keep my text is on.
- The Android back button closes a dialog first, then returns to Encode, then exits.
- Version is now 1.1.0 (versionCode 3). No new permissions. The app still has no INTERNET permission.

### Website and docs

- Added PRIVACY.md and docs/UPDATING.md.

## 1.0.0 - 2026-12-20

First public release.

- Zyph Language specification 1.0 (`docs/SPEC.md`) and shared test vectors.
- Reference implementations in Python and JavaScript, with command line tools.
- Zyph app for Android: Encode, Decode, Key and Settings screens, dark and light themes, tiles and plain output, spaced and compact codes, haptic feedback, optional memory of last tab and text.
- Web playground from the same `ui/index.html`.
- GitHub Actions for tests, the APK build and the web playground.
