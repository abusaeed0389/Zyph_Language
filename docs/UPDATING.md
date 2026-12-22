# Build and update the APK

## Update from a phone (no computer)

1. Upload the new `Zyph-Language.zip` to the repository root (**Add file, Upload files**) and commit.
2. The `Android APK` workflow unpacks it, runs the language tests, builds the APK and replaces the `latest-apk` release. This takes 2 to 4 minutes. Watch it under **Actions**.
3. Open **Releases, Zyph Latest APK** and download `Zyph.apk`. The direct link never changes:
   `https://github.com/abusaeed0389/Zyph_Language/releases/download/latest-apk/Zyph.apk`

You can also edit `ui/index.html` directly on GitHub. Every push to `main` builds a new APK.

## Build on a computer

You need JDK 17, the Android SDK (platform 34) and Gradle 8.7.

```bash
python3 tools/sync_core.py --check        # core in ui/index.html matches zyph.js
node reference/javascript/test.js         # 86 checks
python3 -m unittest discover -s reference/python
cd android
gradle assembleRelease
# android/app/build/outputs/apk/release/app-release.apk
```

Install with `adb install -r app-release.apk`. The APK is signed with the debug key so it installs directly. Updates install over the old version as long as every build uses the same key, so keep using the GitHub workflow or the same machine.

## Release a version

1. Raise `versionCode` and `versionName` in `android/app/build.gradle`, and `APP_VERSION` in `ui/index.html`.
2. Add an entry to `CHANGELOG.md`.
3. Push a tag such as `v1.1.0` for a release with that name, or just push to `main` to refresh `latest-apk`.

## Change the code table

Do not. The table and rules in `docs/SPEC.md` are the language. The UI never edits the core block between `ZYPH-CORE-BEGIN` and `ZYPH-CORE-END`; `tools/sync_core.py` copies it from `reference/javascript/zyph.js`, and CI fails if they differ.

## Bengali font

The app uses the Bengali font that Android already ships (Noto Sans Bengali), which covers Android 5.0 and later. To bundle your own, add the font file to `ui/fonts/` and an `@font-face` rule at the top of the `<style>` block in `ui/index.html`, then put its family name first in `--sans`. Everything in `ui/` is packaged into the APK.
