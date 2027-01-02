# GitHub Actions workflows

## Current workflows

- `ci.yml` on `beta`: lint and deterministic core tests on Ubuntu and Windows.
- `legacy-stable-windows.yml` on `legacy-stable`: one-time Windows x64 PyInstaller package. The workflow checks source inputs for user media/model files, builds on a hosted Windows runner, verifies required output files, writes SHA-256, and uploads a 30-day artifact.

## Release safety

- Legacy workflow checks out `legacy-stable` explicitly and does not build clean-room Beta source.
- The source scan is intentionally performed before PyInstaller packaging. Third-party dependency bundles may contain icons or image resources; those are not user reaction media.
- No GitHub Release is created automatically by the build workflow. Inspect the artifact and checksum first, then publish deliberately.
- Main branch is protected; changes to main workflow definitions go through pull requests.

## Planned workflows

- Clean-room Windows Beta package after a Windows app entry point exists.
- Android Beta APK after the mobile camera/inference stack is selected and validated.
- Stable publishing only after explicit approval of a specific tested Beta tag.
