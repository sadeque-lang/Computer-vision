# Project status

Last reviewed: 2027-01-01

## Repository and release decisions

- Repository: `sadeque-lang/GestureVision-Studio` (public; default branch `main`).
- Product: GestureVision Studio (clean-room implementation), with a separately isolated one-time It's Giving Legacy Stable package.
- License for original clean-room code/docs: Apache-2.0.
- Release channels: Beta and Stable.
- Stable promotion requires explicit user confirmation of the exact Beta version tag.
- Build system: GitHub Actions hosted Windows/Linux runners; no self-hosted PC/VM.

## Clean-room boundary

The uploaded It's Giving and Virtual Hand Clone archives were inspected only to understand desired behavior, identify technical constraints, and derive requirements. Their source code, model files, calibration data, virtual environments, and media assets are excluded from the new implementation. Public projects are research references only; we will implement independently and record external dependencies/models separately.

The prior It's Giving archive contains an MIT license naming Gazi (2026), and Virtual Hand Clone contains its own license. Those licenses are not being used as the license basis for our new code because we are not importing those projects. The prior app's image assets and bundled model files also have not been cleared for redistribution and will not be carried forward.

## What is completed

- Repository created and connected.
- Initial architecture and platform research documented.
- Product requirements and safety boundaries captured.
- Prior archive statically inspected for behavior requirements.
- Prior archive compile/unit checks were historical checks on that separate codebase only; they are not tests of this new implementation.
- No new application source has yet been written or imported.
- No EXE/APK build or Stable release exists yet.

## Immediate next steps

1. Consolidate and merge the clean-room foundation documentation.
2. Create independent specifications for V1 Windows and Android.
3. Add the initial testable core (data contracts, gesture event state machine, configuration validation).
4. Add CI for lint/tests, then platform package workflows as source entry points are implemented.
5. Publish the first Beta artifact; gather device testing feedback.
6. Promote to Stable only after explicit user approval of the tested Beta tag.


## Beta branch implementation started

- Long-lived `beta` branch created from the merged clean-room foundation.
- Added initial platform-neutral Python package under `src/itsgiving/core`.
- Added validated hand/gesture data contracts, basic app configuration validation, and a temporal gesture stability gate with release/re-arm behavior.
- Added six deterministic unit tests covering landmark count, stability, confidence reset, cooldown, held-gesture suppression, and config validation.
- Added cross-platform GitHub Actions CI for Python 3.12 on Ubuntu and Windows.
- These are initial domain-core tests only; camera inference, UI, OBS, EXE packaging, and Android are not implemented yet.
- GitHub Actions CI is verified green on both `ubuntu-latest` and `windows-latest` (Ruff lint + 7 pytest cases; run `53163973873`, commit `d448d3e`).


## Legacy Stable upload and packaging status

- The original Windows app source files are now present under `legacy/app/` on the separate `legacy-stable` branch.
- The source was uploaded without its local virtual environment, reaction media, calibration/custom-gesture data, or bundled MediaPipe task weights. The full local ZIP contains those items and must not be committed wholesale.
- The Windows packaging workflow is configured to build on source changes and to reject runtime/personal data folders and files.
- The legacy Windows workflow is present on `legacy-stable` and is proposed for registration on the protected default branch in PR #5. Earlier runs ended without job records; no EXE or release artifact exists yet. After PR #5 is merged, verify the workflow is registered and obtain a successful hosted Windows build before creating the one-time release.
- Legacy Stable retains its separate MIT license and third-party notices. It is not part of the clean-room source tree and is not a Stable promotion of Beta.
