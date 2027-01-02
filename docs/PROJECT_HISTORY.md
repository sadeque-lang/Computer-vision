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

- Repository renamed to `sadeque-lang/GestureVision-Studio`.
- Protected `main` established.
- Apache-2.0 clean-room governance and release boundaries documented.
- Beta platform-neutral core and cross-platform CI added.
- Seven deterministic core tests and Ruff lint passed on Ubuntu/Windows.
- Original legacy source added to isolated `legacy-stable` under its original MIT notice.
- Virtual Hand Clone reviewed as research only.

### 2027-01-02 — build, license and repository audit

- Re-audited branches, PRs, Actions, releases, uploaded archives and source.
- Run 53172706127 exposed an incorrect scanner design: it scanned dependency resources after PyInstaller rather than user source inputs.
- Run 53295621847 passed the corrected source-only scan and package flow.
- Run 53296288622 built and uploaded the Windows package but its release job failed because the publish runner lacked a local Git checkout. Checkout was added; subsequent ordinary builds skipped publishing as intended.
- Static audit found a frozen-runtime preflight issue: `sys.executable -c` would relaunch the packaged EXE. Frozen builds now skip that subprocess.
- Dependency inventory showed pyvirtualcam is GPL-2.0 and pystray LGPL-3.0, not MIT. Notices, license texts and corresponding-source archives were added.
- Build moved into a clean Python 3.12 virtual environment and runtime/build dependencies were pinned.
- Final Windows build run 53297265873 passed. Artifact 18465666495 was downloaded, inspected and checksum-verified.
- PRs #6–#13 merged. Main remains protected; latest recorded Beta CI run 53297848822 passed.
- Legacy repository cleanup removed duplicate upload-instruction files and stale placeholders; the legacy app README now describes the actual source/build layout.

## What worked

- Branch separation and protected main.
- Clean-room core CI on Ubuntu and Windows.
- Legacy dependency installation, PyInstaller, source-only scan, isolated build environment, license inventory, corresponding-source collection, artifact upload and checksum verification.

## What failed

- Early Actions runs failed before runner allocation; exact causes were unavailable.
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
- `beta`: only active clean-room product-development branch.
- `legacy-stable`: separate one-time legacy preservation/build track.
- Stable promotion requires explicit approval of an exact tested Beta tag.
- Legacy binary publication requires explicit GPL-compatible distribution approval and physical Windows acceptance.
