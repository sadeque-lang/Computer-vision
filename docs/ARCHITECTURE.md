# Target architecture

## Guiding principle

Keep the gesture engine reusable; isolate operating-system and camera-specific behavior behind adapters. The Windows app remains the first production target. Android is a separate delivery target with its own camera, lifecycle, and possibly native inference/UI implementation.

## Proposed layers

```
Application UI
  ├── Settings + profiles + gesture calibration
  ├── Asset/reaction manager
  └── Diagnostics and privacy controls
          |
Application coordinator / event bus
          |
Reusable core
  ├── Frame and landmark data contracts
  ├── Hand/pose/face inference interfaces
  ├── Feature normalization
  ├── Static gesture classifier
  ├── Temporal gesture classifier
  ├── Confidence + smoothing + debounce
  ├── Gesture priority and mapping
  └── Reaction scheduler / cooldown
          |
Platform adapters
  ├── Windows: OpenCV capture, pyvirtualcam, tray, desktop UI
  └── Android: CameraX or supported camera API, Android lifecycle, mobile UI
          |
Assets / models / config / logs
```

## Core data contracts

A hand observation should preserve:
- Timestamp and frame ID.
- Stable track identifier where the backend supports it.
- Handedness and handedness confidence.
- 21 normalized image landmarks.
- 21 world landmarks when available.
- Detection/tracking confidence.
- Source frame dimensions and orientation.

A gesture event should include:
- Gesture ID and display name.
- Hand/track ID.
- Confidence or calibrated score.
- Start/end timestamps and duration.
- Static/dynamic classification type.
- Whether the event is provisional, committed, or cancelled.

## Gesture pipeline

1. Capture frame.
2. Apply orientation/mirroring metadata consistently.
3. Run hand landmark inference.
4. Normalize coordinates relative to wrist/palm scale and orientation.
5. Generate static features and temporal history.
6. Classify gesture candidates.
7. Apply temporal stability, hysteresis, cooldown, and priority rules.
8. Emit one committed event.
9. Resolve user-configured reaction mapping.
10. Schedule/render reaction with configured delay and output constraints.

Do not conflate a per-frame prediction with a committed gesture event. This separation prevents repeated popups from noisy frame-level classifications.

## Platform strategy

### Windows
- Keep existing Python/OpenCV/MediaPipe/pyvirtualcam architecture initially.
- Use PyInstaller for Windows packaging, built on a GitHub-hosted Windows runner.
- Test the exact combination of Python, NumPy, OpenCV, MediaPipe, and virtual-camera dependencies.
- Treat camera capture and virtual-camera output as independent adapters.
- Package on CI; validate camera and OBS interoperability on actual Windows hardware before Stable release.

### Android
- First validate MediaPipe Tasks and camera inference on a physical device.
- CameraX + Kotlin is a strong candidate for the mobile camera/lifecycle/UI layer.
- A shared Python core may be possible for some pure logic, but native Android integration may be more reliable for camera, model execution, and UI.
- Buildozer/python-for-android is an alternative if a Kivy-based Python UI is selected; it is not automatically compatible with every native dependency in the desktop app.
- Decide after a prototype, not by assuming one packaging tool can turn the existing Windows app into an APK.
- Package on a GitHub-hosted Linux runner after the Android project is established.

## Configuration

Use a versioned schema with:
- Defaults in code.
- User overrides in a user config directory.
- Validation and migration between schema versions.
- Atomic writes and backup recovery.
- No secrets or private camera frames in config/logs.

## CI and release boundary

- Pull requests run unit tests, static checks, dependency checks, and packaging smoke tests where applicable.
- Stable builds are tagged, reviewed releases; Beta builds are clearly marked prereleases.
- CI artifacts are not considered validated releases until platform-specific acceptance checks pass.
- Build credentials, signing keys, and publishing tokens belong in GitHub Actions secrets or environments, never in source files or logs.

## Performance and reliability

Measure separately:
- Camera capture FPS.
- Inference latency (p50/p95).
- Classification latency.
- End-to-end reaction latency.
- Dropped frames and queue depth.
- CPU/GPU/memory usage.
- Startup and model-load time.

Prefer bounded queues and caches. Drop stale frames rather than allowing latency to grow without bound.
