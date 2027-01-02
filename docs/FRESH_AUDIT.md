# Fresh audit — 2027-01-02

Repository: `sadeque-lang/GestureVision-Studio`

## Current state

- `main` protected; legacy and clean-room tracks remain isolated.
- Beta is a platform-neutral Python core. It is not yet a Windows desktop app.
- Legacy Stable Windows binary successfully published as [legacy-v1.0.0](https://github.com/sadeque-lang/GestureVision-Studio/releases/tag/legacy-v1.0.0).
- Clean Beta core wheel + sdist successfully built and uploaded by [run 53299627743](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53299627743).
- Latest Beta CI [run 53299627694](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53299627694): Ruff and 22 tests passed on Ubuntu and Windows.
- Legacy publish [run 53299532220](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53299532220) passed build, package, artifact download and release publication.
- PRs #6–#20 merged. Seventeen older remote branches remain for owner-reviewed pruning; no open PRs remain before this documentation update.
- No clean-room Windows app, Android client or product website source exists in this repository.

## What worked

- Repository rename, protected main and separation of legacy and clean-room tracks.
- Beta core tests and Ruff on Ubuntu and Windows (22 tests).
- Clean Beta wheel and source archive build; artifact 18466421823, digest `sha256:72e0e54df3954fbe956646154c76f3ec03fe8d5ebcd61b408207d2d7d3379c62`.
- Legacy Windows x64 PyInstaller build, isolated Python 3.12 environment, dependency inventory and license collection.
- Legacy package includes MIT app license, GPL/LGPL notices and texts, pyvirtualcam corresponding source and app corresponding-source archive.
- User approved GPL-compatible publication; permanent release and checksum asset are live.

## What failed and why

- Initial post-PyInstaller scanner rejected dependency-bundled resources; fixed by scanning source inputs before bundling.
- Earlier release job lacked a local checkout; exact triggering commit checkout added.
- Frozen EXE preflight treated `sys.executable` as Python; frozen-mode subprocess preflight disabled.
- pyvirtualcam notice initially mislabeled; corrected to GPL-2.0.
- Initial dependency inventory included runner-global packages; clean isolated venv fixed it.
- First reaction-module lint failed import modernization/order; fixed before latest green run.

## What not to repeat

- Do not commit user media, calibration, recordings, model weights or local environments.
- Do not mix legacy source into clean-room Beta.
- Do not treat CI/package success as hardware/OBS acceptance.
- Do not omit corresponding source or dependency notices.
- Do not promise gesture error rates without held-out evaluation.

## Next actions

1. Test Legacy v1.0.0 on physical Windows hardware and OBS.
2. Implement clean-room Windows camera capture and virtual-camera output.
3. Connect reaction routing/scheduling to real asset loading and rendering.
4. Implement UI, tray lifecycle, configuration persistence and image/GIF tests.
5. Build clean-room Windows Beta only after the actual app shell and adapters exist.
6. Start Android V1 after Windows pipeline stability.
