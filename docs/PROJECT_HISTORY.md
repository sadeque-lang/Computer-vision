# GestureVision Studio — project history

Last updated: 2027-01-02

## Goal

Build a reliable Windows gesture-controlled camera/reaction app with OBS Virtual Camera first, followed by a separately scoped Android V1. Keep the new implementation clean-room and preserve the original It's Giving app on an isolated legacy track.

## Timeline

### 2026-10 to 2026-11 — original app requirements

Requirements included configurable camera/output dimensions, resizable UI/preview, gesture toggle without stopping virtual-camera output, tray minimization, custom gesture/image calibration, manual priority, multi-hand support, broad image formats, GIF timing, compressed assets, and universal reaction delay. Streaming/recording performance was prioritized over a single-file executable.

The uploaded source ZIP contained a local virtual environment and reaction assets, so the full archive was not suitable for GitHub.

### 2027-01-01 — repository and clean-room foundation

- Repository renamed to `sadeque-lang/GestureVision-Studio`.
- Protected `main` established.
- Clean-room Apache-2.0 governance and release boundaries documented.
- Beta platform-neutral core and cross-platform CI added.
- Beta CI passed Ruff and seven pytest cases.
- Original legacy app source added to isolated `legacy-stable` with its original MIT notice.
- Virtual Hand Clone reviewed as research only.

### 2027-01-02 — fresh audit, packaging and license fixes

- Rechecked repository branches, PRs, Actions runs, releases, uploaded archives and legacy source.
- Run 53172706127 exposed a scanner design error: it scanned dependency resources after PyInstaller rather than user source inputs.
- Run 53295621847 passed the corrected source-only scan and package flow.
- Run 53296288622 passed the Windows build, dependency inventory, package verification and artifact upload, but the release job failed because the publish runner lacked a local Git checkout. PR #9 added checkout.
- Static audit found a frozen-runtime bug: `sys.executable -c` would relaunch the PyInstaller EXE. The legacy source now skips that preflight subprocess when frozen and writes user state beside the EXE.
- Dependency inventory exposed incorrect licensing: pyvirtualcam is GPL-2.0 and pystray is LGPL-3.0. PR #10 added the exact pyvirtualcam corresponding source and license materials and corrected notices.
- PR #11 isolated the build in a clean venv and pinned packaging tools; runtime dependencies were pinned to match pyvirtualcam v0.15.0 source.
- Final Windows build run 53297265873 succeeded. Artifact 18465666495 was downloaded, inspected and checksum-verified; corresponding source and license materials are included.
- Permanent release publication remains gated on explicit user approval of the GPL-compatible binary distribution and target-PC acceptance.

## What worked

- Branch separation and protected main.
- Clean-room core CI on Ubuntu and Windows.
- Legacy dependency installation and PyInstaller on hosted Windows.
- Source-only user media/model scan, isolated build environment, exact source retrieval, dependency inventory, artifact packaging and checksum verification.

## What failed and why

- Early workflow runs failed before runner allocation; exact causes unavailable.
- First allocated build failed because a post-build scanner rejected third-party resources.
- First release job failed because it lacked a local Git checkout.
- Static audit found a frozen EXE preflight issue that compile success did not reveal.
- Original third-party notice mislabeled pyvirtualcam as MIT; upstream metadata identifies GPL-2.0.
- First dependency inventory included runner-global packages; the build was moved into a clean venv.

## Decisions to preserve

- Legacy Stable remains separate and one-time.
- Clean-room Beta is the only active product-development branch.
- Stable requires explicit approval of an exact tested Beta version.
- No complete archive uploads or private user data in Git.
- No accuracy promises without held-out measurement.
- No binary release without source, dependency-license compliance, checksum, and target-platform acceptance.
