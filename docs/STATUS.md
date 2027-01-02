# Project status

Last audited: 2027-01-02  
Repository: `sadeque-lang/GestureVision-Studio`  
Default branch: `main` (protected)

## Current state at a glance

| Track | Branch | State | Verified evidence |
|---|---|---|---|
| Governance/docs | `main` | Foundation exists; this audit refresh is proposed via PR | Main branch tree and protection inspected |
| Clean-room core | `beta` | Early platform-neutral core only | CI run 53164071489 passed on Ubuntu and Windows |
| Legacy app | `legacy-stable` | Original source preserved; Windows packaging workflow is being repaired | Latest workflow run must be checked before claiming artifact success |
| Windows clean-room app | `beta` | Not implemented | No desktop UI, camera adapter, OBS adapter, or EXE |
| Android | planned | Not implemented | No Android client or APK |
| Live product website | not in this repository | No site source/deployment found in this repository audit | Repository tree contains no web app/site project |

## What is implemented

- Repository renamed to `GestureVision-Studio`.
- Protected `main` branch and separate `beta` and `legacy-stable` branches.
- Clean-room policy and Apache-2.0 governance for new implementation work.
- Beta core data contracts for 21-landmark hand observations and gesture candidates/events.
- Initial validated app configuration, including output dimensions, FPS, inference width, max hands, and reaction delay (default 250 ms).
- Temporal gesture stability gate with confidence threshold, cooldown, release/re-arm, and held-gesture suppression.
- Seven deterministic tests and Ruff lint in cross-platform CI.
- Legacy source and notices kept separate from clean-room source.
- Legacy Windows workflow successfully reached a Windows runner; the last inspected failed run built the EXE but failed during packaging validation because the media scanner inspected bundled third-party dependency resources as if they were user reaction assets.

## What is not implemented or not yet verified

- Clean-room Windows UI, preview, camera capture, OBS virtual-camera adapter, tray lifecycle, and reaction rendering.
- Clean-room EXE or Android APK.
- Custom gesture calibration workflow, manual priority UI, multi-hand end-to-end tracking, and GIF/WebP runtime handling.
- Target-PC camera/OBS acceptance tests.
- Android physical-device tests.
- Measured gesture accuracy, false-activation rate, or performance baseline.
- Verified Legacy Stable Windows artifact/release (until a successful current run and artifact inspection are recorded).
- A deployed product website in this repository.

## Release-track boundaries

- `main`: governance, architecture, policies, and reviewed scaffolding.
- `beta`: clean-room implementation and active feature work.
- `legacy-stable`: original legacy source and one-time Windows package workflow only.
- Do not merge legacy implementation source into `main` or `beta`.
- Do not promote clean-room Beta to Stable without explicit approval of the exact tested Beta tag.

## Current build evidence

- Beta CI run: [53164071489](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53164071489), completed successfully; Ruff and seven tests on Ubuntu/Windows.
- Legacy run [53172706127](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53172706127), failed at the distribution scan after PyInstaller successfully produced the EXE. Root cause: the scanner searched the compiled bundle, which legitimately contains image resources from third-party dependencies.
- A corrected source-only scan was committed to `legacy-stable` as `0d4481d23a219baf4e2029faecb364446e02d061`; its follow-up run is [53295621847](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53295621847). Check this run before claiming build success.

## Next milestones

1. Complete and inspect the Legacy Stable artifact; publish only after artifact integrity and contents checks.
2. Keep the clean-room Beta CI green and add tests as core contracts evolve.
3. Implement Windows camera capture and preview behind explicit adapters.
4. Implement OBS virtual-camera output and validate with OBS on a real Windows machine.
5. Add reaction scheduling/rendering and settings persistence.
6. Add gesture inference only after dependency/model licensing and runtime compatibility are verified.
7. Prototype Android independently and decide its native camera/inference stack.
8. Build a representative accuracy/performance evaluation protocol before making claims.
