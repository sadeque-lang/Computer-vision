# Legacy Stable release checklist

## Build and publication

- [x] Original application source preserved under its original MIT notice.
- [x] Runtime and packaging dependencies pinned and built in a clean Python 3.12 environment.
- [x] Source tree checked for user media/model files and private calibration/configuration.
- [x] Dependency/version/license inventory generated.
- [x] pyvirtualcam v0.15.0 corresponding source and GPL-2.0 license included.
- [x] pystray LGPL-3.0 notice included.
- [x] Windows x64 EXE built and packaged by GitHub Actions.
- [x] User approved GPL-compatible binary distribution obligations.
- [x] Gated release workflow succeeded: [run 53299532220](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53299532220).
- [x] Permanent GitHub release published: [legacy-v1.0.0](https://github.com/sadeque-lang/GestureVision-Studio/releases/tag/legacy-v1.0.0).
- [x] Windows ZIP and SHA256SUMS attached to release.

## Remaining acceptance

- [ ] Install and launch on physical target Windows hardware.
- [ ] Verify webcam capture, inference/model download, tray behavior and recovery.
- [ ] Verify OBS Virtual Camera selection and output in target streaming/recording software.
- [ ] Record hardware test results before describing the build as production-accepted.

## Distribution rules

- Keep the EXE, corresponding source archive and all license notices together.
- Do not add reaction media, personal calibration data, model weights or local environments.
- The app downloads MediaPipe task models on first launch.
- Build/release success does not prove physical webcam/OBS compatibility.
