# GitHub Actions workflows

## Current workflows

- `ci.yml` on `beta`: lint and deterministic core tests on Ubuntu and Windows.
- `legacy-stable-windows.yml` on `legacy-stable`: one-time Windows x64 PyInstaller package. It scans source inputs for user media/model files, builds on a hosted Windows runner, generates installed dependency and license inventory, verifies expected output, writes SHA-256, and uploads an Actions artifact.
- The legacy workflow's separate publish job runs only when a push commit message starts with `release:`. It has `contents: write` permission; the build job remains read-only.

## Release safety

- Legacy workflow checks out `legacy-stable` explicitly and does not build clean-room Beta source.
- Source scan runs before PyInstaller. Third-party dependency bundles may contain icons/sample resources; those are not user reaction media.
- No release is published on ordinary source changes. The gated release job runs only after a deliberate release-prefixed commit and a successful build.
- Main branch is protected; workflow definitions on main are changed through PRs.

## Planned workflows

- Clean-room Windows Beta package after a Windows app entry point exists.
- Android Beta APK after the mobile camera/inference stack is selected and validated.
- Stable publishing only after explicit approval of a specific tested Beta tag.
