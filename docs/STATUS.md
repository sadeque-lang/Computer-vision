# Current status and completed work

Last reviewed: 2027-01-01

## Repository state

- Dedicated repository: `sadeque-lang/Computer-vision`.
- Public repository, default branch `main`.
- Foundation PR #1 is open as a draft and has not been merged.
- The repository is being built around the primary application, It's Giving.
- Original code archives are available in the working session; source import is still pending review and a dedicated PR.
- **Selected license:** Apache License 2.0 for original project code and documentation. Third-party code, model weights, datasets, and assets require separate provenance/license review.
- **Release channels:** Stable and Beta.
- **Build system:** GitHub Actions on hosted runners; no user-managed PC or VM is required for CI packaging.

## Existing application work (from prior project audit)

| Component | What exists | Validation status |
|---|---|---|
| It's Giving | Python desktop application, intended as the primary product | Source archive available; clean-machine acceptance test pending |
| Hand inference | MediaPipe Tasks hand tracking, configured for up to two hands | Existing code inspected |
| Landmark data | Full 21-point hand landmarks and handedness | Confirmed in reference integration |
| Static gesture classifier | Geometry-based classifier in a local working copy | Four synthetic tests and Python compilation passed; webcam robustness not measured |
| Reaction mapping | Configurable gesture-to-reaction mapping in local working copy | Code path implemented; full UI/config acceptance pending |
| Custom gesture calibration | Existing custom gesture flow and prototype data in prior app | Needs end-to-end regression testing |
| Camera/OBS output | Existing pyvirtualcam/OpenCV path | Must verify on Windows and in OBS/target apps |
| Tray and preview behavior | Requested behaviors in baseline | Must verify after import |
| Image handling | Pillow formats and WebP optimization in prior work | Re-audit actual source and asset pipeline |
| Android | No validated Android build | Not started |

## License and provenance

- **Repository-authored foundation/docs:** Apache License 2.0.
- **Existing It's Giving application source:** the uploaded source archive contains an MIT license naming Gazi (2026). That license and attribution must be preserved with the imported application source; it must not be silently relicensed as Apache-2.0.
- **Bundled MediaPipe task models and any external assets:** provenance and redistribution terms still require individual verification before they are included in a public release.
- A repository-wide license label does not override file- or directory-specific licenses.

## Release policy decisions

- Stable and Beta are separate channels with separate version labels and release notes.
- Stable builds are produced from reviewed version tags only.
- Beta builds are produced from an explicit beta branch or prerelease tag.
- Pull requests run automated checks; packaging runs only when the relevant platform source and packaging configuration are present.
- Windows EXE packaging runs on a GitHub-hosted Windows runner.
- Android APK packaging runs on a GitHub-hosted Linux runner.
- Unsigned CI artifacts are acceptable for early testing. Public Android release signing and Windows code signing will be configured only when release requirements are finalized.
- Hardware-dependent camera/OBS/device acceptance is recorded separately; CI success is not proof of camera compatibility.

## Prior hand-classifier test results

The local working copy had four synthetic tests:
- Peace sign.
- Pointing gesture.
- Open palm.
- Invalid landmark count.

These are geometry/unit tests only. They do **not** demonstrate camera accuracy, robust rotation invariance, low false-positive rates, or the previously discussed 1–5% error objective.

## Immediate next actions

1. Import a clean source snapshot of It's Giving without virtual environments, caches, generated files, secrets, or personal recordings.
2. Review the existing app's bundled models and assets for licensing/provenance before committing them.
3. Import only the relevant Virtual Hand Clone reference code/model after its own license and model checks.
4. Reconcile package versions and establish clean install instructions.
5. Add CI tests and platform packaging workflows against the real app entry points.
6. Start an Android proof of concept on a physical device and select the stack based on verified camera/inference compatibility.


## Uploaded archive verification (2027-01-01)

- The merged It's Giving source archive was extracted in the audit workspace.
- `python -m compileall` completed successfully for the extracted app tree.
- The four included hand-gesture unit tests passed (peace, point, open palm, invalid landmark count).
- These checks do not exercise a webcam, MediaPipe model inference, the Windows GUI/tray, OBS virtual-camera output, or Android.
- The app archive contains its own MIT license (Copyright (c) 2026 Gazi); preserve it with the app source.
- The separate Virtual Hand Clone archive contains an MIT license (Copyright (c) 2024 Florian Trautweiler). Its Python hand-tracking code can be used as a reference with attribution; its bundled virtual environment, caches, Godot generated files, and packaged dependencies must not be imported.
- Model and media files need individual redistribution/provenance review. In particular, do not publish task-model binaries or custom calibration data until their origin and redistribution terms are confirmed.
