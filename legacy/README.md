# Legacy Stable — It's Giving

This directory documents the one-time legacy distribution of the supplied Windows app. It is intentionally separate from the clean-room rebuild and does not change the clean-room Beta/Stable promotion gate.

## Package scope

- Windows Python application source, launchers, dependency list, and original MIT license.
- No reaction images or GIFs are included. **“Absolute Cinema” is excluded too.**
- No calibration/custom-gesture data, virtual environment, cached bytecode, or bundled MediaPipe model weights.
- Users supply their own images/GIFs through the app's Reaction Assets settings or the generated `config.json`.
- The app downloads MediaPipe task models on first launch from the URLs in `its_giving_v2.py`.

## Legacy status and limitations

This is a preservation release, not the clean-room product. Static Python compilation checks passed while preparing the archive. Windows webcam capture, GUI/tray behavior, MediaPipe inference, and OBS Virtual Camera operation have not been validated on the user's hardware. No numerical gesture-accuracy guarantee is made.

## Licensing

The included application source retains its original MIT license and copyright notice. Dependencies and model artifacts have separate licenses/terms; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Reaction-media rights were not verified, so no reaction media is redistributed.
