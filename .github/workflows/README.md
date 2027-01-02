# GitHub Actions workflows

## Current workflows

- `ci.yml` on `beta`: Ruff lint and deterministic core tests on Ubuntu and Windows.
- `legacy-stable-windows.yml` on `legacy-stable`: one-time Windows x64 PyInstaller package. It checks source inputs for user media/model files, creates a clean Python 3.12 virtual environment, installs pinned runtime/build dependencies, generates an installed dependency/license inventory, retrieves exact pyvirtualcam corresponding source, builds the EXE, verifies package/license/source files, writes SHA-256, and uploads an Actions artifact.
- The legacy publish job is separate and has `contents: write` only when a deliberate `release:` commit is pushed. Ordinary builds never publish a GitHub Release.

## Release safety

- Legacy workflow checks out `legacy-stable` explicitly and does not build clean-room Beta source.
- Source scan runs before PyInstaller. Third-party dependency bundles may contain icons/sample resources; those are not user reaction media.
- pyvirtualcam is GPL-2.0 and pystray is LGPL-3.0; the package carries their notices and corresponding source material.
- Main branch is protected; workflow definitions on main change through PRs.

## Planned workflows

- Clean-room Windows Beta package after a Windows app entry point exists.
- Android Beta APK after the mobile camera/inference stack is selected and validated.
- Stable publishing only after explicit approval of a specific tested Beta tag.
