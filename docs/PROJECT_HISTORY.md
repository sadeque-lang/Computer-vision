# GestureVision Studio — project history

Last updated: 2027-01-02

## Goal

Build a reliable Windows gesture-controlled camera/reaction app with OBS Virtual Camera first, followed by Android V1. Preserve the original It's Giving application on an isolated legacy track; develop the new product clean-room.

## Timeline

### 2026-10 to 2026-11 — original requirements

- Configurable camera/output dimensions; resizable UI/preview; fixed virtual-camera output.
- Gesture detection toggle without stopping camera; minimize to tray.
- Custom gesture/image calibration, manual priority, multi-hand support.
- Broad image formats, WebP, preserved GIF timing, compressed assets and universal reaction delay.
- Streaming/recording optimization; no single-file executable requirement.
- Uploaded archive contained local virtualenv and reaction assets and was unsuitable for wholesale GitHub upload.

### 2027-01-01 — repository foundation

- Repository renamed to `sadeque-lang/GestureVision-Studio`; protected `main`.
- Apache-2.0 clean-room governance and release boundaries documented.
- Beta platform-neutral core and cross-platform CI added.
- Original legacy source isolated on `legacy-stable` under its original MIT notice.
- Virtual Hand Clone reviewed as research only.

### 2027-01-02 — implementation and releases

- Re-audited branches, workflows, source archives, dependencies and package contents.
- Fixed legacy source scanning, frozen EXE preflight, dependency license notices and isolated build inventory.
- Added immutable `FramePacket`, source/sink protocols, bounded latest-frame buffer, temporal gesture gate, priority reaction router and delayed scheduler.
- Added validation and regression tests. Latest [CI run 53299627694](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53299627694) passed Ruff and 22 tests on Ubuntu and Windows.
- Added [Clean Beta package workflow](https://github.com/sadeque-lang/GestureVision-Studio/actions/workflows/clean-beta-package.yml). [Run 53299627743](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53299627743) passed cross-platform verification and built wheel + sdist. Artifact 18466421823; SHA-256 `72e0e54df3954fbe956646154c76f3ec03fe8d5ebcd61b408207d2d7d3379c62`.
- User approved publication with GPL-2.0 pyvirtualcam and LGPL-3.0 pystray obligations. Legacy workflow [run 53299532220](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53299532220) completed successfully and published [legacy-v1.0.0](https://github.com/sadeque-lang/GestureVision-Studio/releases/tag/legacy-v1.0.0), with Windows x64 ZIP and checksum.
- Legacy app source retains MIT notice; combined binary includes GPL/LGPL notices, license texts and corresponding source.
- Main remains protected. PRs #6–#20 merged. Seventeen obsolete remote topic branches remain for owner-reviewed pruning.

## What worked

- Protected main and separation of legacy / clean-room tracks.
- Cross-platform lint and tests; 22 tests pass.
- Clean Beta wheel and source distribution build and artifact upload.
- Legacy Windows x64 PyInstaller build and gated release publication.
- Dependency inventory, license texts and corresponding-source archive included in Legacy release.
- Frame pipeline, stale-frame dropping, priority routing and delayed scheduling covered by deterministic tests.

## What failed and why

- Initial post-PyInstaller scanner rejected dependency-bundled resources; fixed by scanning source inputs before bundling.
- Release publish initially lacked a local checkout; checkout of exact triggering commit added.
- Frozen EXE preflight assumed `sys.executable` was Python; fixed to skip subprocess preflight when frozen.
- Original notice mislabeled pyvirtualcam; corrected to GPL-2.0.
- First dependency inventory included runner-global packages; isolated build venv fixed it.
- First reaction module CI failed Ruff import modernization/order; imports fixed and latest CI passed.

## What not to repeat

- Never commit entire dev ZIPs, virtualenvs, personal media, calibration data, recordings or model weights.
- Never merge legacy source into clean-room Beta.
- Never treat CI success as hardware/OBS acceptance.
- Never distribute a binary without correct license notices and corresponding source.
- Never promise 1–5% error without held-out evaluation.

## Current channel policy

- `main`: protected governance/docs.
- `beta`: active clean-room development.
- `legacy-stable`: one-time original app preservation/build.
- Stable promotion requires explicit approval of an exact tested Beta tag.
- Legacy v1.0.0 is published; target-PC validation is still required.
