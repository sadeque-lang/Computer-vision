# GestureVision Studio — project history

Last updated: 2027-01-02

## Goal

Build a reliable, configurable gesture-controlled camera/reaction application for Windows OBS Virtual Camera first, with a separately scoped Android V1. Keep the new implementation clean-room and maintain a separate one-time preservation track for the original It's Giving app.

## Timeline

### 2026-10 to 2026-11 — original app requirements and audit

The earlier Windows app was requested to support configurable camera/output dimensions, resizable UI and preview, gesture detection toggle without stopping virtual camera, automatic tray minimization, custom gesture/image calibration, manual gesture priority, multi-hand support, broad image formats, GIF timing, compressed assets, and universal reaction delay. The user later clarified that a single-file executable was not required for the redesigned streaming/recording-focused app.

A separate source ZIP was supplied for audit. The uploaded snapshot included a local virtual environment and reaction assets, so the entire archive was not suitable for repository upload.

### 2027-01-01 — repository and clean-room foundation

- Repository renamed to `sadeque-lang/GestureVision-Studio`.
- Protected `main` branch established.
- Clean-room governance, Apache-2.0 policy, safety boundaries, architecture, research, release policy, and directory scaffold added.
- `beta` branch created for active clean-room implementation.
- Initial platform-neutral core added: 21-landmark data contract, gesture candidate/event models, validated configuration, and temporal gesture gate.
- Cross-platform CI added for Python 3.12 on Ubuntu and Windows.
- Beta CI run 53164071489 passed Ruff and seven pytest cases.
- Original legacy app source added to the separate `legacy-stable` branch with its original MIT license and third-party notices.
- Legacy source release uploaded as a ZIP. That release contains source only, not a Windows executable.
- Virtual Hand Clone archive reviewed as a research reference; no source or model was imported.

### 2027-01-02 — fresh audit and Legacy packaging repair

- Repository branches, PRs, Actions runs, release assets, and recursive file trees rechecked.
- Legacy Windows run 53172706127 confirmed that dependency installation and PyInstaller EXE creation succeeded.
- That run failed because the post-build scanner rejected dependency-bundled image resources. The scanner was moved to the source-input boundary to check only user media/model assets and private data folders.
- The follow-up workflow run 53295621847 is the current build evidence to verify before declaring the Legacy artifact complete.
- Documentation refresh prepared to correct old repository/product naming and stale status claims.

## What worked

- Branch isolation and protected main.
- Cross-platform clean-room core CI.
- Legacy Python 3.12 dependency installation.
- PyInstaller on a hosted Windows runner.
- Excluding local virtual environments, calibration/custom gesture data, user reaction media, and model weights from the legacy source upload.

## What failed and why

- Initial Legacy workflow runs failed before job allocation; no logs were available to establish exact causes.
- The first fully allocated run built the EXE, but the package scan failed because it inspected all files in the PyInstaller bundle, including legitimate dependency resources. This was a scanner design error, not a PyInstaller error.
- Documentation was inconsistent across branches because updates were recorded in Beta but not reflected in the main README/status.

## Decisions to preserve

- Legacy Stable remains separate and one-time.
- Clean-room Beta is the only active product-development branch.
- Clean-room Stable requires explicit user approval of an exact Beta version.
- No complete archive uploads or user data in Git.
- No accuracy promises without held-out measurement.
- No release claim without artifact inspection and platform acceptance.
