# Research references and clean-room use policy

Research snapshot: 2027-01-01. These references inform technical choices only. We will not copy source code, model weights, datasets, UI assets, calibration data, or media from these projects into the clean-room implementation.

## Official MediaPipe documentation

- Gesture Recognizer: https://developers.google.com/edge/mediapipe/solutions/vision/gesture_recognizer
  - Useful for understanding real-time gesture categories, landmarks, handedness, and streaming modes.
- Hand Landmarker: https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker
  - Useful as a candidate runtime and data-contract reference for 21-point landmarks and multi-hand tracking.

Any chosen runtime/model must be separately checked for its version, license, telemetry/network behavior, supported OS/ABI, and redistribution terms before adoption.

## Independent project references

- Kazuhito00 hand gesture recognition: https://github.com/Kazuhito00/hand-gesture-recognition-using-mediapipe
  - Study the separation of normalized static keypoints and temporal point-history classification. No code or trained model will be copied.
- PINTO0309 ONNX hand gesture recognition: https://github.com/PINTO0309/hand-gesture-recognition-using-onnx
  - Study inference backend separation and conversion considerations. No code or model will be copied.
- Handy Android gesture app: https://github.com/Kush-8912/Handy
  - Study the CameraX/Kotlin lifecycle and temporal stability patterns. No code, model, or UI assets will be copied.
- [Virtual Hand Clone](https://github.com/trflorian/virtual-hand-clone) was supplied as a local archive and inspected as an MIT-licensed reference by Florian Trautweiler (2024). It tracks up to two hands with 21 normalized XYZ landmarks per hand and streams JSON over localhost UDP (port 4242) to a Godot 3D renderer. No code, model, or assets are imported into GestureVision Studio.
  - Useful design idea: keep camera inference and visualization decoupled through a compact, local landmark protocol.
  - Audit caveats in the supplied snapshot: OpenCV BGR frames are passed to MediaPipe as SRGB without an explicit BGR-to-RGB conversion; wall-clock timestamps are used for video inference; capture/socket cleanup is not protected by `finally`; and the Godot receiver assumes valid JSON and complete landmark arrays. These should be corrected in any independent implementation.
  - The archive contains duplicate Godot 4.6/4.7 project trees, generated `.godot` state, a `.git` directory, IDE metadata, and a 7.8 MB task model. Do not copy the archive wholesale into the product repository.

## Packaging references

- PyInstaller: https://pyinstaller.org/en/stable/ — candidate Windows packager; Windows package is built on Windows.
- GitHub-hosted runner documentation: https://docs.github.com/en/actions/reference/runners/github-hosted-runners — use Windows runners for EXE packaging and Linux runners for Android packaging.
- Android packaging stack will be selected after a small camera/inference prototype; avoid assuming desktop Python dependencies can be packaged unchanged into APK.

## Selection criteria

1. Supported Python/OS/ABI versions and active maintenance.
2. License and model/dataset redistribution terms.
3. Offline/local processing capability and transparent network behavior.
4. Performance on modest CPU/mobile hardware.
5. Reproducible installation and packaging.
6. Testability and ability to measure false activations, latency, and per-class performance.

## Third-party register

Before a dependency, model, dataset, or asset is added, record its name, version/commit, origin URL, copyright holder, license, redistribution status, required notices, checksum, and modifications. Release packaging must include corresponding notices and an SBOM.
