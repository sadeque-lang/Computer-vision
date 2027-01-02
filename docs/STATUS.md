# Project status

Last audited: 2027-01-02  
Repository: `sadeque-lang/GestureVision-Studio`  
Default branch: `main` (protected)

## Current state

| Track | Branch | State | Evidence |
|---|---|---|---|
| Governance/docs | `main` | Fresh audit, release policy, history and workflow docs maintained | PRs #6–#12 merged |
| Clean-room core | `beta` | Platform-neutral core only | Latest Beta CI run 53297848822 passed |
| Legacy app | `legacy-stable` | Source preserved; Windows package built and inspected | Run 53297265873 |
| Clean-room Windows | `beta` | Not implemented | No desktop UI, camera adapter, OBS adapter, or clean-room EXE |
| Android | planned | Not implemented | No Android client/APK |
| Product website | separate/not found here | Not part of this repository | No web app/site project in repository tree |

## Clean-room Beta

- 21-landmark hand observation contract and gesture candidate/event models.
- Validated configuration and temporal stability gate.
- Seven deterministic tests and Ruff lint on Python 3.12, Ubuntu and Windows.
- Distribution metadata renamed to `gesturevision-studio-core`; internal `itsgiving` module namespace remains temporarily to avoid a risky untested migration.
- Beta CI run 53296068986 passed after metadata/workflow updates; all documentation-sync CI runs through 53296385052 also passed.

## Legacy Stable Windows package

- Original app source remains isolated on `legacy-stable`; the source itself retains its original MIT license.
- Runtime requirements are pinned: MediaPipe 0.10.35, OpenCV contrib 4.11.0.86, NumPy 1.26.4, protobuf 5.29.6, pyvirtualcam 0.15.0, Pillow 13.1.0, and pystray 0.19.5.
- Build uses a clean Python 3.12 virtual environment, pinned PyInstaller 6.22.3 and pip-licenses 5.5.5.
- Run 53297265873 completed successfully: source/private-data validation, dependency/license inventory, exact pyvirtualcam source clone and revision check, PyInstaller build, package verification, SHA-256, and artifact upload all passed.
- Artifact ID: `18465666495`; name: `ItsGiving-Legacy-Stable-Windows-x64`; Actions artifact size: 113,643,904 bytes; retention expires 2027-02-01.
- Product ZIP: 114,444,943 bytes. SHA-256: `51982A5489432136B38646BF7C4C5DE7FC0F718F63E9792E65D0A96B36F19888`. Independently recomputed checksum matches.
- Package includes `ItsGiving-Legacy-Stable.exe`, MIT app notice, corrected third-party notices, GPL-2.0 and LGPL-3.0 license texts, dependency inventory, exact pyvirtualcam v0.15.0 source including submodules, and `CORRESPONDING_SOURCE.zip`.
- No user reaction media, personal calibration/configuration, or model-weight files were found. Third-party dependency image/GIF resources remain in the PyInstaller bundle and are documented.
- Release-publish job was skipped for this ordinary build. No permanent GitHub EXE release has been published.
- Because the bundle includes GPL-2.0 pyvirtualcam and LGPL-3.0 pystray, the user must explicitly approve the GPL-compatible binary distribution before the permanent release is triggered.
- The EXE has not been accepted on the user's physical Windows PC. Webcam, tray, inference, and OBS behavior remain unverified.

## Not implemented or not accepted

- Clean-room Windows UI, webcam capture, OBS output, tray lifecycle, and reaction rendering.
- Clean-room Windows EXE and Android APK.
- Real Windows PC webcam/OBS acceptance for Legacy Stable.
- Gesture accuracy/performance evaluation.
- Custom gesture calibration and manual priority in the clean-room implementation.

## Next steps

1. Obtain approval for the GPL-2.0-compatible Legacy binary release, or choose to remove/replace the GPL virtual-camera dependency.
2. If approved, trigger the gated `legacy-v1.0.0` publish job; otherwise keep the verified Actions artifact unpublished.
3. Test Legacy EXE startup, webcam, tray, MediaPipe inference and OBS Virtual Camera on target Windows hardware.
4. Continue clean-room Windows implementation on Beta.
5. Define held-out gesture evaluation before making accuracy claims.
