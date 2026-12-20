# Security

## Zyph is not encryption

Zyph replaces each letter with a fixed, published number. It hides text from a casual glance and nothing more. Anyone with the table can decode it instantly, and even without the table the letter frequencies of the language give it away. Do not use Zyph to protect passwords, keys, personal data or anything that must stay private. Use proper end-to-end encryption for that.

## Reporting a vulnerability

If you find a flaw in the reference code or the app (for example input that makes a decoder hang or crash, or the app leaking data), please report it privately instead of opening a public issue. Contact the maintainer, Abu Saeed, through [isaeedx.vercel.app](https://isaeedx.vercel.app), or use GitHub's *Report a vulnerability* button on the Security tab if it is enabled.

## App privacy

The Android app has no INTERNET permission and keeps settings (and, only if you turn it on, your last text) in local storage on the device.
