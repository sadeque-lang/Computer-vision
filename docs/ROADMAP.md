# Project roadmap

## North-star outcome

A configurable personal computer-vision app that can be built as a Windows `.exe` and, where feature parity is technically realistic, an Android `.apk`.

**Primary app:** It's Giving.  
**Reference implementation:** existing Python/Windows build.  
**Hand-tracking donor/reference:** Virtual Hand Clone (full 21-landmark tracking concepts).

## 1. Product goals

- Personal-use-first, open-source project with clear warnings and consent-first defaults.
- Configurable camera source, output dimensions, preview dimensions, gesture thresholds, smoothing, cooldowns, reaction delay, assets, and gesture-to-reaction mapping.
- Custom gesture capture/calibration with examples, validation, and easy removal/export.
- Multiple hands, handedness, full landmark access, static poses, and eventually motion gestures.
- Stable Windows virtual-camera output for OBS and other compatible applications.
- Android camera-based experience with a mobile-appropriate UI and supported feature set.
- Reproducible packaging, dependency locks, automated tests, performance benchmarks, and signed release artifacts.

## 2. Work phases

### Phase 0 — Repository foundation
- [x] Create dedicated public repository.
- [x] Establish initial project purpose and safety warning.
- [ ] Merge foundational documentation through a reviewed PR.
- [ ] Import the existing It's Giving baseline and the Virtual Hand Clone reference selectively.
- [ ] Add license inventory, dependency inventory, and asset/model provenance.

### Phase 1 — Baseline audit and stabilization
- [ ] Run the existing app from a clean Windows environment.
- [ ] Inventory modules, dependencies, model files, assets, config, and build scripts.
- [ ] Reproduce webcam capture, tracking, gesture decisions, reaction rendering, and OBS output.
- [ ] Record known bugs and create a reproducible test checklist.
- [ ] Remove bundled virtual environments, caches, generated binaries, duplicate assets, and secrets from source control.
- [ ] Lock a compatible dependency set and test supported Python versions.

### Phase 2 — Modular core
- [ ] Separate camera input, landmark inference, gesture classification, temporal filtering, reaction routing, asset loading, output, and UI.
- [ ] Define typed data contracts for frames, landmarks, gestures, confidence, timestamps, and events.
- [ ] Keep platform-specific camera/output adapters outside the gesture engine.
- [ ] Make all user-facing behavior configurable with safe defaults.

### Phase 3 — Gesture system
- [ ] Preserve full 21-point landmarks and handedness for each detected hand.
- [ ] Add rotation/scale-normalized features and world-landmark support where useful.
- [ ] Add configurable static gestures and user-calibrated gesture prototypes.
- [ ] Add temporal smoothing, hysteresis, cooldowns, confidence thresholds, and false-trigger suppression.
- [ ] Add motion gestures using landmark histories and a lightweight temporal classifier.
- [ ] Build a consent-based local evaluation set and report per-class precision, recall, F1, false activations, and latency.

### Phase 4 — Windows desktop
- [ ] Preserve existing native-style app behavior and settings.
- [ ] Keep preview resizing independent from fixed virtual-camera output resolution.
- [ ] Support minimize-to-tray and pause/resume tracking without stopping output.
- [ ] Verify OBS and target applications can open the virtual camera.
- [ ] Build a clean installer/portable package and test on a second Windows machine.

### Phase 5 — Android feasibility and app
- [ ] Prototype camera capture and MediaPipe Tasks on a physical Android device.
- [ ] Choose the Android UI and packaging stack based on camera/inference compatibility, not familiarity alone.
- [ ] Implement mobile camera permissions, lifecycle, thermal/performance handling, and local settings.
- [ ] Decide whether to share Python modules, use a native Kotlin inference/UI layer, or combine them.
- [ ] Produce debug APK first; only then add release signing and reproducible builds.

### Phase 6 — Release quality
- [ ] CI for lint, unit tests, packaging smoke tests, and dependency/security checks.
- [ ] Windows release build on Windows CI runner; Android build on Linux runner.
- [ ] Software bill of materials and third-party license notices.
- [ ] Privacy/security review, threat model, and user-facing warnings.
- [ ] Versioned releases, changelog, rollback instructions, and crash diagnostics with privacy-safe defaults.

## 3. Definition of done

A release is not "done" merely because it starts. Each platform must pass:
- Clean install and first-run permission flow.
- Camera open/close and recovery after device loss.
- Stable inference under normal lighting and movement.
- No uncontrolled repeated gesture triggers.
- Config save/load and recovery from invalid config.
- Correct asset loading and graceful missing-asset behavior.
- Performance measurements on documented hardware.
- Windows: OBS virtual-camera interoperability.
- Android: lifecycle, rotation, background/foreground, thermal, and permission checks.
- Documentation, license notices, and safety warnings.

## 4. Explicit non-goals for the first release

- Facial identification or person tracking.
- Cloud upload of camera frames by default.
- Hidden/stealth recording or monitoring.
- Gesture-based security/authentication.
- Safety-critical device control.
- Claiming a 1–5% error rate without a statistically meaningful, documented evaluation.
