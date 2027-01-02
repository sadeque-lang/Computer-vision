# Legacy Stable application source

This directory contains the original, media-free It's Giving application source used by the isolated Windows x64 preservation build.

## Files

- `its_giving_v2.py` — primary application entry point.
- `its_giving.py` — original application module.
- `requirements.txt` — pinned Python 3.12 runtime dependencies.
- `setup_windows.bat`, `run_windows.bat`, `calibrate_windows.bat` — Windows helper scripts.
- `README-ORIGINAL.md` — original usage and limitations.
- `RELEASE_NOTES.md` — packaged build notes and known limitations.

## Build

GitHub Actions workflow: `.github/workflows/legacy-stable-windows.yml`.

The workflow builds a PyInstaller onedir package in an isolated Python 3.12 environment, inventories dependencies/licenses, includes corresponding-source materials for GPL-2.0 pyvirtualcam, verifies required files, and uploads the Windows x64 ZIP plus SHA-256 file.

## Data hygiene

Do not commit user reaction media, personal calibration/custom gesture data, local configuration, virtual environments, recordings, or model weights. The application downloads MediaPipe task models on first launch. Add personal reaction media locally after extracting the package.

## Separation

This is legacy source, not clean-room GestureVision Studio. Do not merge it into `main` or `beta`.
