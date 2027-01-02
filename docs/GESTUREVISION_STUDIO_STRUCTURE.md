# GestureVision Studio — Repository Structure

This repository has two intentionally separate product tracks: a one-time legacy package and the clean-room GestureVision Studio implementation.

```text
.
├── .github/workflows/          # CI and hosted release builds
├── docs/                       # Architecture, roadmap, decisions, status
├── legacy/                     # Isolated one-time Legacy Stable package
│   ├── app/                    # Original app source (uploaded separately)
│   ├── docs/                   # Legacy-specific instructions and test notes
│   └── user-assets/            # Documentation only; no bundled reaction media
├── src/                        # Clean-room application source
├── tests/                      # Automated tests
├── android/                    # Future Android client
├── assets/                     # Project-owned/licensed resources only
└── tools/                      # Developer and release utilities
```

## Track boundaries

- `legacy/` is a one-time, media-free packaging exception. Preserve its original MIT license and third-party notices. Never merge its source into the clean-room implementation.
- `src/` and `tests/` are the clean-room codebase. Do not copy legacy implementation code into them.
- `android/` is reserved for the future Android client. No APK should be advertised until a hosted build succeeds.
- `assets/` may contain only project-owned or appropriately licensed application resources. User reaction media is not committed.
- `.github/workflows/` contains reproducible hosted CI/build workflows. Verify artifacts before publishing.

## Release policy

Legacy Stable is a one-time release. Clean-room Beta is developed independently. Clean-room Stable must not receive app changes or a stable release tag until the maintainer explicitly approves a specific tested Beta version.

## Product name

The product name is **GestureVision Studio**.
