# Project status

Last reviewed: 2027-01-02

## Repository and branch boundaries

- Repository: `sadeque-lang/GestureVision-Studio`, public, default branch `main` (protected).
- `main`: governance, architecture, release policy, and reviewed repository structure.
- `beta`: clean-room application implementation and tests.
- `legacy-stable`: isolated original app source and one-time Windows package workflow.
- Original clean-room code/docs: Apache-2.0.
- Legacy source: original MIT license plus third-party notices.
- Stable promotion requires explicit user confirmation of the exact tested Beta tag.

## Verified completed work

- Repository rename and protected main branch.
- Clean-room governance, architecture, roadmap, security and release policy.
- Platform-neutral Python core under `src/itsgiving/core`:
  - 21-landmark hand observation data contract.
  - Gesture candidate/event data contracts.
  - Validated application configuration.
  - Temporal stability gate with confidence threshold, cooldown, release/re-arm and held-gesture suppression.
- Cross-platform CI on Python 3.12, Ubuntu and Windows.
- Beta CI run 53164071489 completed successfully with Ruff and seven pytest cases.
- Legacy source preserved separately with personal media, calibration/custom gesture data, virtual environment and bundled model weights excluded.

## Legacy Windows build status

- Run 53172706127 built the executable successfully but failed because a post-build scanner rejected image resources bundled by third-party dependencies.
- The scanner was corrected to inspect source inputs before PyInstaller, while the packaged output is checked for expected executable and license files.
- Follow-up run 53295621847 completed successfully. It built and uploaded artifact `ItsGiving-Legacy-Stable-Windows-x64` (about 107 MB).
- The artifact includes the EXE, bundled runtime dependencies, license, third-party notices, README and SHA-256 file.
- The checksum was independently recomputed and matched.
- Some image/GIF resources from third-party packages are present in the PyInstaller bundle; no user reaction collection or model-weight file was found.
- The package has not yet been tested on the user's Windows PC with webcam and OBS. Build success is not hardware acceptance.

## Not implemented

- Clean-room Windows UI, preview, camera capture, virtual-camera output, tray behavior, and reaction rendering.
- Clean-room Windows EXE and Android APK.
- End-to-end custom gesture calibration, manual priority UI, and validated multi-hand tracking.
- GIF/WebP runtime handling and streaming performance benchmarks.
- Held-out accuracy evaluation or measured false-activation rate.
- Android physical-device prototype and lifecycle testing.

## Next steps

1. Finish Legacy Stable release publication only after the artifact review and checksum record are complete.
2. Implement Windows camera capture and preview in Beta.
3. Add OBS virtual-camera output and test on target Windows hardware.
4. Add reaction rendering, settings persistence, tray lifecycle and custom gesture flows.
5. Evaluate inference runtime/model licenses before integrating.
6. Prototype Android separately.
7. Define held-out gesture accuracy and performance evaluation before making claims.
