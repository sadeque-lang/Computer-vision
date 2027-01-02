# GestureVision Studio — project history

Last updated: 2027-01-02

## Goal

Build a reliable Windows gesture-controlled camera/reaction application with OBS Virtual Camera first, followed by a separately engineered Android V1. Preserve the original It's Giving app on an isolated legacy track; develop the new product clean-room.

## Timeline

### 2026-10 to 2026-11 — original app requirements

- Configurable camera/output dimensions and resizable UI/preview.
- Gesture detection toggle without stopping virtual-camera output.
- Minimize-to-tray and low-overhead minimized operation.
- Custom gesture/image calibration, manual priority and multi-hand support.
- Broad image formats, WebP, preserved GIF timing, compressed assets and universal reaction delay.
- Streaming/recording optimization; no single-file executable requirement.
- Uploaded source archive included local virtualenv and reaction assets; the full ZIP was not suitable for GitHub.

### 2027-01-01 — repository and clean-room foundation

- Repository renamed to `sadeque-lang/GestureVision-Studio`; protected `main` established.
- Apache-2.0 clean-room governance and release boundaries documented.
- Beta platform-neutral core and cross-platform CI added.
- Original legacy source added to isolated `legacy-stable` under its original MIT notice.
- Virtual Hand Clone reviewed as research only.

### 2027-01-02 — build, audit and first pipeline implementation

- Re-audited branches, PRs, Actions, releases, uploaded archives and source.
- Corrected source scanner, release checkout, frozen EXE preflight, dependency licenses and contaminated build environment.
- Final Legacy Windows build run 53297265873 passed. Artifact 18465666495 was inspected and checksum-verified; GPL/LGPL notices and corresponding source are included.
- PRs #6–#15 merged. Main remains protected; no open PRs remain.
- Beta frame-pipeline CI run 53298370935 passed on Ubuntu and Windows; docs-sync CI run 53298528463 also passed.
- Remaining cleanup: obsolete topic branches from squash-merged PRs still exist remotely and need pruning.
- Removed duplicate legacy upload-instruction files and stale placeholders; rewrote the legacy app README as a real source/build guide.
- Began the clean-room frame pipeline: added immutable `FramePacket`, `FrameSource`/`FrameSink` protocols and a thread-safe single-slot `LatestFrameBuffer` that drops stale frames and rejects out-of-order input. Added six focused tests; run 53298370935 passed Ruff and the full test suite on Ubuntu and Windows.

## What worked

- Branch separation and protected main.
- Clean-room core CI on Ubuntu and Windows.
- Legacy dependency installation, PyInstaller, source-only scan, isolated build environment, license inventory, corresponding-source collection, artifact upload and checksum verification.
- Platform-neutral frame pipeline contract is now in Beta, with explicit bounded-buffer behavior.

## What failed

- Early Actions runs failed before runner allocation; exact causes unavailable.
- A post-build scan rejected dependency-bundled resources.
- A release job lacked a local checkout.
- Frozen EXE preflight incorrectly assumed `sys.executable` was Python.
- The original dependency notice mislabeled pyvirtualcam's license.
- Initial dependency inventory included runner-global packages.

## What not to repeat

- Never commit full development archives, local environments, private user media, calibration data, recordings or model weights.
- Never merge legacy source into the clean-room implementation.
- Never use CI build success as a substitute for runtime/OBS testing.
- Never publish binaries without accurate dependency notices and corresponding-source obligations.
- Never make numerical accuracy promises without held-out evaluation.

## Current decisions

- `main`: protected governance/documentation branch.
- `beta`: active clean-room product-development branch.
- `legacy-stable`: separate one-time legacy preservation/build track.
- Stable promotion requires explicit approval of an exact tested Beta tag.
- Legacy binary publication requires explicit GPL-compatible distribution approval and physical Windows acceptance.
