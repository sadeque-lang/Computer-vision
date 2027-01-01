# Legacy application source upload

Upload the media-free source files from `itsgiving-legacy-stable-source.zip` into this directory. The build workflow expects:

- `its_giving_v2.py`
- `its_giving.py`
- `requirements.txt`
- `setup_windows.bat`
- `run_windows.bat`
- `calibrate_windows.bat`

Keep the original MIT license and third-party notices at `legacy/LICENSE` and `legacy/THIRD_PARTY_NOTICES.md`. Do not upload reaction media or model files. The build workflow will not pass its required-file check until the actual source files are uploaded.
