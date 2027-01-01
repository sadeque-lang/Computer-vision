# ADR 0001: Platform strategy

- Status: Proposed
- Date: 2027-01-01

## Context

The current primary application is a Python/Windows camera and gesture overlay application. The target distribution formats are Windows EXE and Android APK. Desktop camera/virtual-camera APIs, desktop UI frameworks, and Python packaging dependencies are not guaranteed to be available on Android.

## Decision

Keep the gesture feature model and domain logic as platform-neutral as practical. Treat Windows and Android as separate application shells with explicit adapters.

- Windows: retain Python initially and evaluate PyInstaller on Windows.
- Android: prototype native CameraX + MediaPipe Tasks first; evaluate Kivy/python-for-android only if dependency compatibility and UI requirements justify it.
- Share documented data contracts, gesture definitions, calibration formats, test vectors, and pure logic where feasible.
- Do not promise full feature parity until each feature is validated on the target device.

## Consequences

- Some code may be duplicated at the platform boundary.
- Android may require Kotlin for camera, lifecycle, inference, and UI integration.
- Build pipelines are platform-specific.
- This reduces the risk of forcing an unsuitable desktop stack into an APK.
