# Legacy Stable

This directory contains the one-time original It's Giving application source and its Windows x64 packaging workflow. It is isolated from clean-room Beta/Stable.

- Source: `app/`
- Original application license: `LICENSE` (MIT)
- Dependency notices: `THIRD_PARTY_NOTICES.md`
- Build workflow: `.github/workflows/legacy-stable-windows.yml`

The hosted Windows build produced and verified an Actions artifact (run 53297265873). It has not yet been published as a permanent EXE release and has not been accepted on physical target hardware.

Do not add user reaction media, calibration/custom gesture data, local configuration, virtual environments, recordings or model weights. The app downloads MediaPipe task models at first launch.

The combined binary includes GPL-2.0 pyvirtualcam and LGPL-3.0 pystray. Keep the corresponding source and license materials with any binary distribution. Do not merge this source into clean-room Beta/Stable.
