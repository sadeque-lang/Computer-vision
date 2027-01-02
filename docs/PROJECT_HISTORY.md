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

### 2027-01-02 — build, audit and core pipeline

- Re-audited branches, PRs, Actions, releases, uploaded archives and source.
- Corrected legacy source scanner, release checkout, frozen EXE preflight, dependency licenses and contaminated build environment.
- Final Legacy Windows build run 53297265873 passed. Artifact 18465666495 was inspected and checksum-verified; GPL/LGPL notices and corresponding source are included.
- PRs #6–#16 merged; main remains protected. Obsolete topic branches from merged PRs remain for manual pruning; no open PRs remain.
- Removed duplicate legacy upload instructions and stale placeholders; rewrote legacy README/checklist to reflect the actual build and release state.
- Added immutable `FramePacket`, `FrameSource`/`FrameSink` protocols and thread-safe single-slot `LatestFrameBuffer`.
- Added `ReactionRouter` with manual priority and confidence tie-break, plus `ReactionScheduler` with 250 ms default delay and 0–5000 ms range.
- Hardened committed `GestureEvent` validation.
- First reaction module CI attempt failed Ruff import modernization/order checks. Fixed imports; [run 53298939261](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53298939261) passed Ruff and 21 tests on Ubuntu and Windows.

## What worked

- Branch separation and protected main.
- Clean-room core CI on Ubuntu and Windows.
- Legacy dependency installation, PyInstaller, source-only scan, isolated build environment, license inventory, corresponding-source collection, artifact upload and checksum verification.
- Frame contracts, stale-frame dropping, priority routing and delayed reaction scheduling now have deterministic tests.

## What failed

- Early Actions runs failed before runner allocation; exact causes unavailable.
- A post-build scan rejected dependency-bundled resources.
- A release job lacked a local checkout.
- Frozen EXE preflight incorrectly assumed `sys.executable` was Python.
- The original dependency notice mislabeled pyvirtualcam's license.
- Initial dependency inventory included runner-global packages.
- Initial reaction module failed Ruff because imports were not in the required standard order; corrected and verified green.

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
