# GitHub Actions workflows

## Current

- `beta/.github/workflows/ci.yml`: Ruff lint and deterministic core tests on Ubuntu and Windows.
- `legacy-stable/.github/workflows/legacy-stable-windows.yml`: isolated Windows x64 PyInstaller build. Uses Python 3.12 venv and pinned dependencies; validates source inputs; inventories licenses; collects exact pyvirtualcam corresponding source; verifies package and SHA-256; uploads an Actions artifact.
- Legacy publish is a separate job triggered only by an intentional `release:` commit on `legacy-stable`. It has `contents: write`; ordinary builds do not publish releases.

## Safety

- Legacy workflow checks out `legacy-stable` explicitly and never builds clean-room Beta.
- Source scanning happens before PyInstaller; third-party bundled resources are not user reaction assets.
- pyvirtualcam is GPL-2.0 and pystray LGPL-3.0; required notices and source materials are packaged.
- Main is protected; workflow changes on main go through PRs.

## Planned

- Clean-room Windows Beta package after an app entry point exists.
- Android debug APK after camera/inference stack selection.
- Stable publish only after explicit approval of a specific tested Beta tag.
