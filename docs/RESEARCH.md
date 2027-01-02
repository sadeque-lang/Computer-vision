# Research references and clean-room use policy

Research snapshot: 2027-01-02. These sources inform requirements and technical choices only. No source code, model weights, datasets, UI assets, calibration data, or media from reference projects are copied into the clean-room implementation.

## Official runtime references

- MediaPipe Gesture Recognizer: https://developers.google.com/edge/mediapipe/solutions/vision/gesture_recognizer
- MediaPipe Hand Landmarker: https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker

Before adopting a runtime/model, verify exact version, OS/ABI support, license, model card/terms, telemetry/network behavior, and redistribution rights.

## Independent project references

- Kazuhito00 hand gesture recognition: https://github.com/Kazuhito00/hand-gesture-recognition-using-mediapipe — study static keypoints and temporal point-history classification; no code/model copied.
- PINTO0309 ONNX hand gesture recognition: https://github.com/PINTO0309/hand-gesture-recognition-using-onnx — study inference backend separation and conversion; no code/model copied.
- Handy Android gesture app: https://github.com/Kush-8912/Handy — study CameraX/Kotlin lifecycle patterns; no code/model/UI copied.
- Virtual Hand Clone: https://github.com/trflorian/virtual-hand-clone — supplied archive reviewed as an MIT-licensed research reference by Florian Trautweiler (2024). Useful concept: two-hand, 21-point normalized XYZ landmarks and decoupled local UDP JSON output. No source, model, or assets imported.

### Virtual Hand Clone audit notes

The supplied snapshot appears to pass OpenCV BGR frames to MediaPipe as SRGB without explicit BGR-to-RGB conversion, uses wall-clock timestamps for video inference, does not guard all capture/socket cleanup with `finally`, and assumes valid JSON/complete landmark arrays on the Godot receiver. Any independent implementation should explicitly convert color space, use monotonic timestamps, guarantee cleanup, validate packet schema/landmark counts, and handle malformed or stale packets.

The archive includes duplicate Godot 4.6/4.7 project trees, generated `.godot` state, a `.git` directory, IDE metadata, a local Python environment, and a bundled model. Do not copy it wholesale.

## Uploaded archive hygiene

- It's Giving archive: approximately 149.3 MB and 5,615 ZIP entries, including 5,564 local `.venv` entries and 31 reaction-asset entries.
- Virtual Hand Clone archive: approximately 116.8 MB and 3,483 entries, including 3,290 local `.venv` entries, 66 generated Godot `.godot` entries, and 54 `.git` entries.
- Both are development snapshots/research inputs, not source distributions to commit wholesale.

## Packaging references

- PyInstaller: https://pyinstaller.org/en/stable/
- GitHub-hosted runners: https://docs.github.com/en/actions/reference/runners/github-hosted-runners

## Selection criteria

1. Supported OS, Python/ABI/API versions, and active maintenance.
2. License and model/dataset redistribution terms.
3. Local/offline processing and transparent network behavior.
4. Performance on modest CPU/mobile hardware.
5. Reproducible installation and packaging.
6. Testability of false activations, latency, and per-class performance.

## Third-party register

Before a dependency, model, dataset, or asset is added, record name, exact version/commit, origin URL, copyright holder, license, redistribution status, notices, checksum, and modifications. Releases must include a dependency inventory/SBOM and all required notices.
