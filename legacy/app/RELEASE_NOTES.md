# GestureVision Studio — Legacy Stable (Windows x64)

This is a one-time packaged build of the original It's Giving Windows application. It is a legacy preservation release, not the clean-room Beta implementation.

## Installation

1. Download and extract the complete ZIP to a writable Windows folder.
2. Keep the full folder structure intact; do not move the EXE out of its runtime folder.
3. Run `ItsGiving-Legacy-Stable.exe`.
4. The app downloads its MediaPipe task models on first launch, so internet access is required for that initial model download.
5. Install OBS Studio and select **OBS Virtual Camera** in the target meeting/streaming application when using virtual-camera output.

## Included

- Windows x64 executable and bundled runtime dependencies.
- Original MIT license and third-party notices.
- Installed Python dependency version inventory and license table.
- This release note and a SHA-256 checksum file.

## Excluded

- User reaction images and GIFs.
- Personal calibration/custom-gesture data and local configuration.
- Local Python virtual environments and bundled MediaPipe task model weights.

Some image/GIF resources shipped by third-party runtime packages (for example, UI/library icons and sample resources) remain in the PyInstaller bundle. These are not user reaction assets.

## Licensing

The application source retains its original MIT notice. The packaged Windows executable also includes `pyvirtualcam 0.15.0` (GPL-2.0) and `pystray 0.19.5` (LGPL-3.0). The combined binary distribution must comply with those component licenses. The package includes the GPL-2.0 license, pyvirtualcam v0.15.0 corresponding source (including submodules), pystray LGPL text, and an application/dependency source archive. See `THIRD_PARTY_NOTICES.md`.

## Packaging fixes

- In frozen PyInstaller builds, the MediaPipe preflight no longer attempts to relaunch the EXE as if it were `python.exe`.
- Configuration, downloaded models, calibration data and user-added reaction assets are stored beside the EXE, outside the bundled `_internal` runtime folder.

## Known limitations

- This is the original legacy application, not the clean-room GestureVision Studio implementation.
- The build is produced on a hosted Windows x64 runner. It has not yet been accepted on the user's physical Windows PC.
- Webcam capture, tray behavior, MediaPipe inference, and OBS Virtual Camera interoperability require target-machine testing.
- No gesture accuracy/error-rate guarantee is made.
- The executable is not code-signed.

## Integrity

Verify the downloaded ZIP against `SHA256SUMS.txt` before extraction.


## Distribution approval

The repository owner approved publication of the Legacy Stable Windows binary with the GPL-2.0-compatible distribution obligations for pyvirtualcam and LGPL-3.0 obligations for pystray. The package includes the required notices, license texts and corresponding source archives. The application source retains its original MIT notice.
