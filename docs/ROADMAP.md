# GestureVision Studio roadmap

## North-star outcome

Deliver a reliable, configurable Windows gesture-controlled camera/reaction application with OBS Virtual Camera support, then a separately engineered Android V1. Prioritize reliability, predictable latency, user control, and measurable behavior over premature feature parity.

## Product requirements

- Consent-first local camera processing with visible camera-active state and an obvious stop control.
- Configurable camera source, output dimensions/FPS, inference dimensions, confidence thresholds, smoothing, cooldown, and reaction delay.
- Fixed virtual-camera output dimensions independent of resizable app/preview windows.
- Gesture detection toggle that does not stop camera output.
- Minimize-to-tray behavior and low-overhead minimized operation.
- Custom gesture/image calibration with user-controlled priority, export, and deletion.
- Multi-hand support where validated; static gestures before motion gestures.
- Reaction mapping, broad image format support including WebP, and preserved animated GIF timing.
- Streaming/recording-friendly bounded queues and stale-frame dropping.
- Reproducible CI/builds, tests, dependency notices, privacy documentation, and release gates.

## Phase 0 — governance and audit

- [x] Rename repository to GestureVision-Studio.
- [x] Protect `main`.
- [x] Separate clean-room Beta and Legacy Stable tracks.
- [x] Establish Apache-2.0 clean-room governance and legacy MIT preservation.
- [x] Record archive hygiene and clean-room restrictions.
- [x] Add initial platform-neutral core and cross-platform CI.
- [ ] Complete and inspect the Legacy Stable Windows artifact.
- [ ] Review and prune obsolete work branches after verifying no open work depends on them.

## Phase 1 — Windows Beta foundation

- [ ] Define and test camera, frame, output, reaction, and settings interfaces.
- [ ] Implement Windows camera capture and preview.
- [ ] Implement OBS virtual-camera adapter with fixed output resolution.
- [ ] Implement UI/preview resizing independently from output resolution.
- [ ] Implement detection toggle, tray lifecycle, and minimized output path.
- [ ] Implement reaction rendering/scheduling and universal delay.
- [ ] Add format handling (PNG/JPEG/WebP/GIF and supported Pillow formats) and GIF timing tests.
- [ ] Add custom gesture calibration, mapping, and manual priority after baseline detection is measurable.
- [ ] Package the clean-room app on hosted Windows CI.

## Phase 2 — gesture inference and evaluation

- [ ] Select and license-clear the inference runtime and model.
- [ ] Add capture/inference adapter with correct color-space conversion and monotonic timestamps.
- [ ] Add track-aware multi-hand processing.
- [ ] Add static gesture classification and temporal gesture support.
- [ ] Add confidence, smoothing, hysteresis, cooldown, and release/re-arm tests.
- [ ] Create a representative held-out evaluation protocol.
- [ ] Measure per-gesture precision/recall/F1, false activations, latency, and resource use.
- [ ] Do not publish an accuracy target until results support it.

## Phase 3 — Android V1

- [ ] Prototype native camera lifecycle and inference on real Android devices.
- [ ] Select CameraX/Kotlin or another validated stack based on compatibility.
- [ ] Implement a reliable smaller V1 subset rather than assuming desktop parity.
- [ ] Test rotation, permissions, lifecycle, thermal behavior, and supported device matrix.
- [ ] Build a debug APK on hosted Linux CI.

## Phase 4 — release hardening

- [ ] Test clean install, camera open/close/recovery, OBS selection, tray behavior, and settings persistence.
- [ ] Stress test frame queues, latency, memory, and CPU.
- [ ] Generate dependency inventory/SBOM and third-party notices.
- [ ] Complete privacy/security review and release notes.
- [ ] Publish versioned Beta artifacts.
- [ ] Promote only the exact Beta tag explicitly approved by the user to Stable.

## Definition of done

Windows release requires a reproducible build, clean install, real webcam test, OBS Virtual Camera selection/output test, no uncontrolled repeated triggers, settings save/load/recovery, media-format tests, performance measurements, and correct notices. Android release requires equivalent camera lifecycle, permissions, rotation, background/foreground, thermal, and device tests.

## Explicit non-goals

No covert monitoring, facial identification, person tracking, cloud upload of frames by default, gesture-based authentication, safety-critical control, or unsupported accuracy claims.
