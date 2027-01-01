# GestureVision Studio repository layout

- `legacy/`: isolated one-time Legacy Stable source and packaging.
- `src/itsgiving/`: clean-room Beta implementation.
- `tests/`: clean-room automated tests.
- `docs/`: architecture, roadmap, release policy, and project history.
- `.github/workflows/`: CI and hosted build workflows.

## Legacy upload mapping

| Source archive file | Repository destination |
|---|---|
| `itsgiving/its_giving_v2.py` | `legacy/app/its_giving_v2.py` |
| `itsgiving/its_giving.py` | `legacy/app/its_giving.py` |
| `itsgiving/requirements.txt` | `legacy/app/requirements.txt` |
| `itsgiving/setup_windows.bat` | `legacy/app/setup_windows.bat` |
| `itsgiving/run_windows.bat` | `legacy/app/run_windows.bat` |
| `itsgiving/calibrate_windows.bat` | `legacy/app/calibrate_windows.bat` |
| `itsgiving/README.md` | `legacy/app/README.md` |
| `itsgiving/LICENSE` | `legacy/LICENSE` |
| `itsgiving/THIRD_PARTY_NOTICES.md` | `legacy/THIRD_PARTY_NOTICES.md` |

Do not upload reaction media/GIFs (including “Absolute Cinema”), personal calibration/custom-gesture data, virtual environments, bytecode, or bundled model weights.

Legacy Stable is a one-time exception and must not be merged into the clean-room Beta/Stable implementation. Clean-room Stable remains gated on explicit approval of a tested Beta version.
