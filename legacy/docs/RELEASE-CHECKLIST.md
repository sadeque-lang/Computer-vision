# Legacy Stable release checklist

## Build/package

- [x] Original source preserved under its original MIT notice.
- [x] Runtime and packaging dependencies pinned.
- [x] Build isolated in a clean Python 3.12 virtual environment.
- [x] Source inputs checked for private media/model data.
- [x] Dependency/version/license inventory generated.
- [x] pyvirtualcam v0.15.0 corresponding source and GPL-2.0 license included.
- [x] pystray LGPL-3.0 notice included.
- [x] Windows x64 EXE and package built by GitHub Actions.
- [x] Package contents inspected and SHA-256 verified.
- [ ] Physical Windows startup, webcam, tray and inference test.
- [ ] OBS Virtual Camera acceptance on target hardware.
- [ ] User approval for GPL-2.0-compatible binary distribution.
- [ ] Permanent GitHub EXE release.

## Before publication

- Keep the EXE, corresponding source archive and all license notices together.
- Attach the SHA-256 file and verify it against the exact ZIP.
- Do not add reaction media, personal calibration data, model weights or local environments.
- Do not describe CI build success as physical hardware acceptance.
- Do not publish until user approval and target-PC acceptance are complete.
