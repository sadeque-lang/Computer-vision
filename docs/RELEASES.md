# Release channels and promotion policy

## Clean-room product

### Beta

- Branch: `beta`; active implementation and test channel.
- Tags use `vX.Y.Z-beta.N`.
- Current Beta is only the platform-neutral core and tests.

### Stable

- Tags use `vX.Y.Z`.
- Requires explicit user approval of the exact tested Beta tag, successful platform acceptance, dependency notices, and release review.
- A green CI run alone is not approval.

## Separate Legacy Stable track

- Branch: `legacy-stable`.
- Preserves the original It's Giving application source under its original MIT notice.
- One-time Windows x64 package; not the clean-room app or a Beta promotion.
- Workflow: `.github/workflows/legacy-stable-windows.yml`.
- Build uses Python 3.12 in an isolated virtual environment, pinned runtime dependencies, PyInstaller 6.22.3, and pip-licenses 5.5.5.
- Package includes dependency/version/license inventory, exact pyvirtualcam v0.15.0 source (including submodules), GPL-2.0 text, pystray LGPL-3.0 text, and a corresponding-source archive.
- `pyvirtualcam 0.15.0` is GPL-2.0; `pystray 0.19.5` is LGPL-3.0. The app source keeps its MIT notice, but the combined binary must comply with bundled component licenses.
- PyInstaller's GPL-2.0 license includes a bootloader exception for generated application bundles, subject to dependency license compliance.
- A separate publish job has `contents: write` permission only when a deliberate `release:` commit is pushed and the build job succeeds.
- Do not publish until the user explicitly approves the GPL-compatible binary distribution and the package has passed target-PC acceptance.
- The existing release named `Legacy-Stable` contains only the earlier source ZIP, not the Windows executable.

## Release safety

- No user reaction media, personal calibration data, local virtualenv, or bundled model weights.
- The app downloads MediaPipe task models at first launch; model terms are separate from package licensing.
- Target-PC webcam, tray, inference, and OBS behavior must be tested before calling the build hardware-accepted.
- Build permissions remain read-only; only the gated publish job gets `contents: write`.
