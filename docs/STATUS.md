# Project status

Last audited: 2027-01-02  
Repository: `sadeque-lang/GestureVision-Studio`  
Default branch: `main` (protected)

## Current state at a glance

| Track | Branch | State | Evidence |
|---|---|---|---|
| Governance/docs | `main` | Fresh audit and project docs merged | PRs #6 and #7 merged |
| Clean-room core | `beta` | Platform-neutral core only | CI run 53296053933 passed; later commits are being checked |
| Legacy app | `legacy-stable` | Original source; hosted Windows build succeeded | Run 53295621847 |
| Clean-room Windows | `beta` | Not implemented | No desktop UI, camera adapter, OBS adapter, or clean-room EXE |
| Android | planned | Not implemented | No Android client/APK |
| Product website | separate/not found here | Not part of this repository | No web app/site project in repository tree |

## Verified implementation

- Repository rename and protected `main`.
- Separate `main`, `beta`, and `legacy-stable` responsibilities.
- Clean-room policy and Apache-2.0 governance for new implementation.
- Beta Python core: 21-landmark hand observation contract, gesture candidate/event models, validated configuration, and temporal stability gate.
- Seven deterministic tests and Ruff lint in cross-platform CI.
- Beta CI run 53164071489 passed on Ubuntu and Windows. Run 53296053933 also passed after README refresh; the latest subsequent commits must be checked before claiming the branch tip is green.
- Legacy source retained separately with original MIT license and third-party notices.

## Legacy Windows package

- Run 53172706127 built the EXE but failed at packaging validation because the scanner searched the compiled PyInstaller bundle and rejected dependency-provided images.
- The scanner was corrected to inspect source inputs only, then verify the assembled executable and notices.
- Run 53295621847 succeeded end-to-end: Windows runner, source scan, Python setup, dependencies, PyInstaller, packaging, checksum, and artifact upload.
- Artifact ID: `18464362538`; artifact name: `ItsGiving-Legacy-Stable-Windows-x64`; size approximately 107 MB; Actions artifact expires 2027-02-01.
- The nested Windows ZIP is 107,879,283 bytes. SHA-256: `B1779074A577AE7A7A6764647AA89EC7DC11C8EE6DDA0FF4366D5B28AE49C141`. Independently recomputed checksum matches.
- Package inspection confirmed `ItsGiving-Legacy-Stable.exe`, `LICENSE`, `THIRD_PARTY_NOTICES.md`, and `README.txt`. No model-weight files were found. Bundled Matplotlib/Tk dependency resources include some PNG/JPG/GIF files; user reaction media was excluded from source inputs.
- The EXE has not been run on the user's Windows PC. Webcam, tray, inference, and OBS acceptance remain unverified.
- A follow-up workflow change adds exact installed dependency inventory and a gated release-publish job; it is under PR #8 and must be validated before using it for publication.

## Not implemented

- Clean-room Windows UI, preview, camera capture, OBS output, tray behavior, and reaction rendering.
- Clean-room Windows EXE and Android APK.
- End-to-end custom gesture calibration/manual priority and validated multi-hand tracking.
- WebP/GIF runtime handling and streaming performance benchmarks.
- Held-out accuracy evaluation and measured false-activation rate.
- Android physical-device prototype and lifecycle tests.

## Next milestones

1. Merge and validate PR #8, including dependency inventory and release workflow.
2. Publish the Legacy Stable Windows ZIP only after the dependency inventory is included and artifact inspection is repeated.
3. Implement Windows camera capture and preview in Beta.
4. Add OBS virtual-camera output and test on target Windows hardware.
5. Add reaction rendering, settings persistence, tray lifecycle and custom gesture flows.
6. Select and license-clear the inference runtime/model.
7. Prototype Android separately.
8. Measure gesture accuracy and performance with held-out data.
