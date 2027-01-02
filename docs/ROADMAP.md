# GestureVision Studio roadmap

## Product target

Windows desktop + OBS Virtual Camera first. Android V1 follows only after the desktop pipeline and mobile compatibility are proven.

## Requirements

- Local camera processing, visible active state and obvious stop control.
- Configurable camera source, output dimensions/FPS, inference size, confidence, smoothing, cooldown and reaction delay.
- Fixed virtual-camera output independent of resizable app/preview.
- Detection toggle without stopping camera output.
- Tray minimization and low-overhead minimized mode.
- Custom gesture calibration, manual priority, multi-hand support.
- Reaction mapping; PNG/JPEG/WebP/GIF; preserve GIF timing.
- Bounded queues, stale-frame dropping and streaming/recording performance tests.
- Reproducible builds, license inventory, privacy docs and release gates.

## Phase 0 — governance and audit

- [x] Repository renamed and main protected.
- [x] Clean-room Beta separated from legacy source.
- [x] Apache-2.0 governance and legacy MIT preservation recorded.
- [x] Uploaded archive hygiene documented.
- [x] Platform-neutral gesture core and cross-platform CI added.
- [x] Legacy Windows x64 artifact built, inspected and checksum-verified.
- [x] Main audit/history/release docs refreshed.
- [ ] Physical Windows/OBS acceptance of Legacy artifact.
- [ ] Remove obsolete remote branches after checking for unique commits.

## Phase 1 — Windows Beta foundation

- [x] Define immutable frame packet and source/sink adapter contracts.
- [x] Add bounded latest-frame buffer with stale-frame dropping and out-of-order rejection.
- [x] Add priority-based reaction routing and universal-delay scheduler core.
- [ ] Implement Windows camera capture and preview.
- [ ] Implement OBS virtual-camera adapter with fixed output resolution.
- [ ] Decouple UI/preview resizing from output dimensions.
- [ ] Implement detection toggle, tray lifecycle and minimized output path.
- [ ] Connect reaction scheduler to a renderer and user-configurable asset mappings.
- [ ] Add image format and GIF timing tests.
- [ ] Add calibration, gesture mapping and manual priority UI after baseline detection is measurable.
- [ ] Build clean-room Windows Beta package on hosted CI.

## Phase 2 — inference and evaluation

- [ ] Select/license-clear inference runtime and model.
- [ ] Add color-space conversion and monotonic timestamps.
- [ ] Add track-aware multi-hand processing and static gesture classification.
- [ ] Add temporal stability, hysteresis, cooldown and re-arm tests.
- [ ] Define held-out evaluation protocol.
- [ ] Measure per-class precision/recall/F1, false activations, latency, CPU and memory.
- [ ] Do not claim a 1–5% error range unless results support it.

## Phase 3 — Android V1

- [ ] Validate native camera and inference stack on real devices.
- [ ] Select CameraX/Kotlin or another compatible stack.
- [ ] Implement a reliable scoped V1.
- [ ] Test permissions, rotation, lifecycle, thermal behavior and device matrix.
- [ ] Add Android CI and debug APK build.

## Phase 4 — release hardening

- [ ] Clean install, camera recovery, OBS selection, tray, settings persistence and media-format tests.
- [ ] Stress-test latency, memory, CPU and queue behavior.
- [ ] Generate SBOM/dependency notices and complete privacy/security review.
- [ ] Publish versioned Beta artifacts.
- [ ] Promote only an explicitly approved, tested Beta tag to Stable.

## Definition of done

Windows release requires reproducible build, clean install, real webcam, OBS output, settings persistence, no uncontrolled repeated triggers, format tests, performance measurements and correct notices. Android requires equivalent camera lifecycle, permission, rotation, background/foreground, thermal and device testing.

## Non-goals

No covert monitoring, facial identification, person tracking, cloud frame upload by default, gesture authentication or safety-critical control.
