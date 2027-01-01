# It's Giving — Legacy Stable (media-free package)

This is a one-time legacy distribution of the supplied Windows application. It is separate from the clean-room Computer Vision Lab rebuild.

## Included / excluded

- Includes the Python application, Windows setup/run/calibration launchers, requirements, and the original MIT license.
- Excludes every bundled reaction image and GIF, including “Absolute Cinema”. No reaction-media files are included.
- Excludes personal calibration/custom-gesture data, cached bytecode, virtual environments, and bundled model weights.
- The app creates a default configuration on first launch. Missing built-in reaction images display placeholders. Add your own images/GIFs in the Settings window or configure paths in `config.json`.
- MediaPipe task models are downloaded by the application on first run from the URLs declared in `its_giving_v2.py`; they are not included in this archive. Review the model provider's current terms before redistributing those model files separately.

## Windows setup

1. Install 64-bit Python 3.12 and OBS Studio.
2. Extract this archive to a writable folder.
3. Run `setup_windows.bat`.
4. Run `calibrate_windows.bat` once, then `run_windows.bat`.
5. In your meeting/streaming application, select **OBS Virtual Camera**.

For preview without virtual-camera output, run `run_windows.bat --no-vcam`.

## Add your own reactions

Open the Settings window and use the Reaction Assets tab to select your own image/GIF for each reaction, or edit the `assets` map in the generated `config.json`. Supported formats depend on the installed Pillow decoders. Animated GIFs retain their animation.

## Important limitations

- This is a legacy build, not the clean-room Beta or a newly validated Stable release.
- Static checks only; physical webcam, Windows GUI/tray behavior, MediaPipe inference, and OBS virtual-camera interoperability must be tested on the target PC.
- Gesture accuracy is environment-dependent; no 1–5% error guarantee is made.
- Camera processing is local in this app; model downloads require internet access on first run.

## Licensing

The application source is distributed under the included MIT license, retaining its original copyright notice. Third-party Python packages and MediaPipe task models are separate works governed by their respective licenses and terms. See `THIRD_PARTY_NOTICES.md`. Reaction media is intentionally not included because its redistribution rights have not been verified.
