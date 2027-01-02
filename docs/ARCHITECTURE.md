# Target architecture

## Guiding principle

Keep gesture and frame pipeline contracts reusable; isolate operating-system and camera-specific behavior behind adapters. The clean-room Windows app is the first production target. Android is a separate delivery target with its own camera, lifecycle and potentially native inference/UI implementation. No legacy application source or assets are imported.

## Layers

```
Application UI
  ├── Settings + profiles + gesture calibration
  ├── Asset/reaction manager
  └── Diagnostics and privacy controls
          |
Application coordinator / event bus
          |
Reusable core
  ├── FramePacket + FrameSource/FrameSink contracts
  ├── Bounded latest-frame buffer
  ├── Hand/landmark data contracts
  ├── Gesture classifier and temporal gate
  ├── Gesture priority and mapping
  └── Reaction scheduler
          |
Platform adapters
  ├── Windows: camera capture, virtual-camera output, tray, desktop UI
  └── Android: supported camera API, mobile lifecycle and UI
```

## Frame pipeline contract

- `FramePacket` carries sequence, monotonic timestamp (nanoseconds), dimensions, pixel-format label and immutable pixel bytes.
- `FrameSource` defines start/read/stop; `FrameSink` defines start/write/stop. Platform adapters own camera APIs, stride handling and pixel conversion.
- `LatestFrameBuffer` is a thread-safe single-slot producer/consumer buffer. A new frame replaces an unread stale frame, preventing unbounded latency growth. Out-of-order sequence/timestamp values are rejected and counted.
- Capture adapters must use a monotonic clock, make color-space conversion explicit, and stop/release resources in guaranteed cleanup paths.
- Output adapters must keep output dimensions/FPS fixed independently of UI preview dimensions.

## Gesture data contracts

A hand observation preserves timestamp, track identifier, handedness/confidence, 21 normalized image landmarks and detection confidence. World landmarks and source frame metadata can be added by adapters when supported.

A gesture event includes gesture ID, track ID, confidence and timestamp. Do not conflate per-frame predictions with committed events; temporal stability, hysteresis, cooldown and release/re-arm prevent repeated triggers.

## Pipeline

1. Capture frame and assign monotonic timestamp/sequence.
2. Publish to bounded latest-frame buffer; discard stale frames under load.
3. Apply orientation/mirroring and explicit color-space conversion.
4. Run landmark inference and normalize coordinates.
5. Generate gesture candidates and temporal history.
6. Apply stability, confidence, hysteresis, cooldown and priority.
7. Resolve user-configured reaction mapping.
8. Schedule/render reaction with configured delay and output constraints.

## Platform strategy

### Windows
- Initially use Python/OpenCV/MediaPipe and evaluate a virtual-camera adapter.
- Keep capture and virtual-camera output independent.
- Package with PyInstaller on Windows CI.
- Validate exact Python, NumPy, OpenCV, MediaPipe and camera dependency combination.

### Android
- Validate the selected, license-cleared inference runtime and camera pipeline on a physical device first.
- CameraX + Kotlin is a candidate for camera/lifecycle/UI.
- Do not assume the Python desktop app can be repackaged directly as an APK.

## Performance and reliability

Measure capture FPS, inference p50/p95, end-to-end reaction latency, dropped frames, queue depth, CPU/GPU/memory, startup and model-load time. Prefer bounded queues and drop stale frames rather than allowing latency to grow.
