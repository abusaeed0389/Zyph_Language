# Contributing to Zyph Language

Thanks for helping. Zyph is intentionally small, so changes to the language itself are rare and careful; everything around it is open.

## Good first contributions

- A new implementation (Go, Rust, Java, C, Dart, Swift...) under `reference/<language>/` that passes `spec/test-vectors.json`.
- Spec wording fixes and extra examples.
- New test vectors for edge cases.
- App translations and accessibility improvements.

## Ground rules

1. **The spec is the source of truth.** If code and `docs/SPEC.md` disagree, open an issue.
2. **Language changes need a spec change.** Update `docs/SPEC.md`, add test vectors and bump the version as described in section 10. Changes to how valid 1.0 codes decode will not be accepted in 1.x.
3. **Core logic lives in one place.** Edit `reference/javascript/zyph.js`, then run `python tools/sync_core.py` to copy it into `ui/index.html`.
4. **No network, no tracking in the app.** The Android manifest must not request the INTERNET permission.

## Run the checks

```bash
python -m unittest discover -s reference/python
node reference/javascript/test.js
python tools/sync_core.py --check
```

To add or change vectors, edit `tools/gen_vectors.py`, run it, and review the diff of `spec/test-vectors.json` by hand.

## Pull requests

Keep each pull request focused, describe what changed and why, and make sure CI is green. By contributing you agree that your work is released under the MIT license.
