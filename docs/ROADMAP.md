# Project roadmap

## North-star outcome

A reliable, configurable computer-vision application distributed as a Windows `.exe` and an Android `.apk`. V1 prioritizes a dependable subset of features over desktop/mobile feature parity.

**Product:** It's Giving — clean-room reimplementation.  
**Source policy:** prior archives and public projects are requirements/research references only. No source code, model files, calibration data, or media assets will be copied from them.

## Product goals

- Consent-first local camera processing with a visible active indicator and stop control.
- Configurable camera source, preview/output dimensions, thresholds, smoothing, cooldowns, reaction delay, and gesture-to-reaction mapping.
- Custom gesture capture/calibration with validation and user-controlled deletion/export.
- Multi-hand landmark support where validated; static gestures first, motion gestures after evaluation.
- Windows OBS virtual-camera output.
- Android camera app with a smaller, validated V1 scope.
- Reproducible GitHub Actions builds, automated tests, third-party notices, and documented release gates.

## Phases

### Phase 0 — Governance and clean-room foundation
- [x] Create dedicated public repository.
- [x] Establish product purpose and safety scope.
- [x] Select Apache-2.0 for original clean-room project code/docs.
- [x] Define Beta-first and user-approved Stable promotion policy.
- [ ] Merge reviewed foundation docs.
- [ ] Add clean-room development log and feature acceptance specifications.
- [ ] Establish third-party dependency/model/asset approval register.

### Phase 1 — Requirements and architecture
- [ ] Convert prior product behavior into independent, testable requirements.
- [ ] Define platform-neutral frame, landmark, gesture, reaction, and configuration contracts.
- [ ] Choose Windows UI/camera/inference stack based on compatibility tests.
- [ ] Prototype Android camera/inference on a supported API level and device matrix.
- [ ] Define privacy, performance, and accuracy measurement protocols.

### Phase 2 — Windows Beta foundation
- [ ] Build camera capture and preview pipeline.
- [ ] Implement platform-neutral gesture/event pipeline.
- [ ] Implement virtual-camera adapter and validate OBS interoperability.
- [ ] Implement configurable reaction rendering and scheduling.
- [ ] Add settings validation, migrations, and recovery.
- [ ] Add custom gesture capture only after baseline gesture stability is measured.
- [ ] Package EXE on a GitHub-hosted Windows runner.

### Phase 3 — Android Beta foundation
- [ ] Build a native or otherwise proven camera lifecycle and inference prototype.
- [ ] Implement the reliable V1 subset (camera, landmark inference, core gestures, reactions, settings).
- [ ] Test orientation, rotation, permissions, foreground/background, thermal behavior, and supported devices.
- [ ] Package debug APK on a GitHub-hosted Linux runner.

### Phase 4 — Reliability and evaluation
- [ ] Unit tests for geometry, normalization, event state machine, scheduling, and config.
- [ ] Recorded test vectors that contain no identifiable people, or consented and locally retained samples.
- [ ] Held-out evaluation with per-class precision, recall, F1, false activations, and latency.
- [ ] Stress tests for frame drops, bounded queues, and resource use.
- [ ] Dependency/license/SBOM checks and privacy review.

### Phase 5 — Beta acceptance and Stable promotion
- [ ] Publish versioned Beta artifacts and notes.
- [ ] Collect user testing feedback and fix blocking defects.
- [ ] User confirms a specific Beta version tag is usable.
- [ ] Freeze that exact source commit for Stable; rerun all release checks.
- [ ] Publish a separate Stable version tag and release.
- [ ] Continue new development on Beta; never silently move or overwrite a Stable tag.

## Definition of done

A platform release must pass clean install, permissions, camera open/close/recovery, normal lighting/movement tests, no uncontrolled repeated triggers, settings save/load/recovery, asset failure handling, performance measurements, and documentation/license notices. Windows additionally requires OBS virtual-camera validation; Android requires lifecycle/rotation/background/thermal tests.

## Explicit non-goals

- Facial identification or person tracking.
- Cloud upload of camera frames by default.
- Hidden/stealth recording or monitoring.
- Gesture-based authentication/access control.
- Safety-critical control.
- Numerical accuracy claims without a representative, documented evaluation.
