# GestureVision Studio — Legacy Stable

This directory contains the one-time legacy application release, isolated from the clean-room Beta implementation.

## Required upload locations

Upload these files from the media-free source archive:

- `app/its_giving_v2.py`
- `app/its_giving.py`
- `app/requirements.txt`
- `app/setup_windows.bat`
- `app/run_windows.bat`
- `app/calibrate_windows.bat`
- `app/README.md`
- `LICENSE`
- `THIRD_PARTY_NOTICES.md`

Do not upload reaction images or GIFs, including “Absolute Cinema”; personal calibration/custom-gesture data; virtual environments; bytecode; or bundled model weights.

The GitHub Actions workflow `.github/workflows/legacy-stable-windows.yml` builds the Windows x64 package after the required files are committed.
