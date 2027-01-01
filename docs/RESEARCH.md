# Related projects and what to learn from them

Research snapshot: 2027-01-01. This is an engineering review, not an endorsement or a recommendation to copy code. Check each repository's current license, model/data terms, dependency health, and provenance before reuse.

## 1. MediaPipe Gesture Recognizer (official)

- Project/docs: https://developers.google.com/edge/mediapipe/solutions/vision/gesture_recognizer
- What it provides: real-time gesture categories plus image/world landmarks and handedness; supports image and continuous-stream modes.
- What we can adopt: use the built-in recognizer as a baseline and fallback; preserve raw landmarks for custom gestures; compare built-in categories against our custom classifier.
- Caution: built-in categories are not a complete custom-gesture system. Model/runtime availability and supported tasks must be checked separately for each platform.

## 2. MediaPipe Hand Landmarker (official)

- Project/docs: https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker
- What it provides: multiple-hand tracking with 21 image landmarks, world landmarks, and handedness.
- What we can adopt: canonical landmark data contract, world-space features where useful, video/live-stream operation, and explicit detection/tracking thresholds.
- Caution: raw landmark geometry is not itself a gesture classifier; tracking quality varies with occlusion, lighting, camera angle, and hand size.

## 3. Kazuhito00 — hand-gesture-recognition-using-mediapipe

- Repository: https://github.com/Kazuhito00/hand-gesture-recognition-using-mediapipe
- What it provides: hand-sign classification from normalized keypoints using a small MLP/TFLite model, plus a separate temporal point-history classifier; includes data collection and training notebooks.
- What we can adopt: user-recorded samples, normalized landmark features, separate static and motion gesture models, confusion-matrix evaluation, and a simple model interface.
- Caution: README lists older pinned dependencies. Rebuild/validate against our supported runtime instead of copying its environment. README identifies Apache-2.0; verify the exact license file and any dataset/model terms before reuse.

## 4. PINTO0309 — hand-gesture-recognition-using-onnx

- Repository: https://github.com/PINTO0309/hand-gesture-recognition-using-onnx
- What it provides: an ONNX-based adaptation of the MediaPipe hand and gesture pipeline, with ONNX Runtime and model-conversion tooling.
- What we can adopt: evaluate ONNX Runtime as an optional inference backend, compare CPU/GPU performance, and separate inference backend from gesture feature logic.
- Caution: its README explicitly says it was only checked to the extent that it runs. Do not assume accuracy, compatibility, or model conversion reproducibility. Preserve attribution and inspect all upstream licenses.

## 5. Handy Android gesture app

- Repository: https://github.com/Kush-8912/Handy
- What it provides (as described in its README): Kotlin, Jetpack Compose, CameraX, MediaPipe Gesture Recognizer, custom landmark-based gestures, and a four-consecutive-frame stability gate.
- What we can adopt: Android architecture pattern, lifecycle-aware camera flow, live skeleton overlay, and temporal stability gating.
- Caution: this repository also includes an on-device LLM feature that is outside our initial scope. Do not copy code or model assets without confirming its license and third-party model terms.

## 6. Virtual Hand Clone (our supplied reference project)

- User-provided archive: `virtual-hand-clone.zip`.
- What we inspected: Python MediaPipe Tasks HandLandmarker in video mode, two-hand support, full 21-point landmarks and handedness, with UDP output to a Godot demo.
- What we can adopt: full landmark preservation and the clean separation between hand detection and downstream consumers.
- Caution: inspect the source repository's license and the hand-landmarker model terms before redistributing source or weights. Keep the Godot demo optional; it is not the main product.

## 7. Packaging references

- PyInstaller: https://pyinstaller.org/en/stable/
  - Suitable candidate for Windows executable packaging.
  - It is not a cross-compiler: build Windows packages on Windows.
- Kivy Android packaging: https://kivy.org/doc/stable/guide/packaging-android.html
  - Buildozer/python-for-android can create APK/AAB packages; the Android toolchain runs on Linux/macOS (Windows users can use WSL).
  - Consider only if the app's UI and dependencies fit Kivy/python-for-android.
- Buildozer docs: https://buildozer.readthedocs.io/en/stable/

## Priority recommendations

1. **Adopt the MediaPipe data contract first:** retain 21 landmarks, handedness, timestamp, and confidence.
2. **Build a data-driven gesture trainer:** collect labeled examples from multiple angles, distances, hands, and lighting conditions; train a compact classifier only when data supports it.
3. **Separate static and dynamic gestures:** keypoint MLP/classifier for static poses; point-history/temporal model for swipes and motion.
4. **Add temporal commit logic:** stable frames + hysteresis + cooldown; evaluate the Handy four-frame idea against measured false activations and responsiveness.
5. **Benchmark an ONNX backend:** only keep it if it improves packaging/performance without unacceptable model/runtime complexity.
6. **Prototype Android independently:** use CameraX + MediaPipe Tasks as the baseline, then decide whether Kivy/python-for-android or a native Kotlin shell is more practical.

## Reuse policy

- Prefer learning from architecture and published techniques over copying source wholesale.
- Record source URL, author, exact commit/tag, license, model license, dataset license, and modifications for every reused component.
- Keep third-party code in clearly attributed directories with its original license notices.
- Do not redistribute assets, datasets, or weights until their terms are verified.
