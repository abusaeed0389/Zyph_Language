# Publish the repo and get the APK

You can do all of this from a phone browser. You need a GitHub account. Only **one** file is pasted by hand.

## 1. Create the public repository

1. GitHub, **New repository**.
2. Name: `Zyph-Language` (GitHub turns spaces into hyphens). Visibility: **Public**.
3. Description: `A hidden code language for Banglish and English, with spec, reference code and an offline Android app.`
4. Create it. Do not add a README or license; they are in the zip.

## 2. Allow releases

**Settings, Actions, General, Workflow permissions**: choose *Read and write permissions* and save.

## 3. Upload the zip

**Add file, Upload files**, choose `Zyph-Language.zip`, commit.

## 4. Add the one workflow

1. **Add file, Create new file**. Name: `.github/workflows/android.yml`.
2. Paste the text of `android.yml` (shipped next to the zip). Commit.

The workflow starts by itself. It unpacks the zip into the repo (and deletes the zip), builds the APK (2 to 4 minutes) and publishes it in **Releases**. If you add the workflow before the zip, it simply waits; uploading the zip later runs it.

## 5. Download the APK

Open **Releases** (right side of the repo page) and download `Zyph.apk` from the newest release. Every push to `main` makes a new release (`apk-1`, `apk-2`, ...). For a clean version number, create a tag such as `v1.0.0` and the release will use that name.

The APK is also under Actions, open the run, **Artifacts**, `Zyph-apk`.

If a build fails, open the failed run, copy the red error lines from the log and fix or report them.

## Optional extras

The zip also contains `.github/workflows/ci.yml` (tests) and `pages.yml` (web playground). A workflow cannot write workflow files, so to use them create the same file names by hand and paste their text. For the playground also set **Settings, Pages, Source** to *GitHub Actions*.

## Polish the repo page

- **About** (gear icon): topics `zyph`, `encoding`, `bangla`, `banglish`, `android`, `cipher`; website `https://isaeedx.vercel.app`.
- **Settings, General, Social preview**: upload `assets/social-preview.png`.
