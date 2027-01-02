# Release channels and promotion policy

## Clean-room product

### Beta

- Branch: `beta`.
- Active implementation and test channel.
- Version tags use `vX.Y.Z-beta.N`.
- Beta artifacts may be unsigned and may contain known limitations; release notes must state them.
- Current Beta contains only the platform-neutral Python core and automated tests.

### Stable

- Version tags use `vX.Y.Z`.
- Stable requires explicit user approval of the exact tested Beta version tag.
- Freeze the exact commit, rerun CI and platform release checks, update notes, and create a separate immutable Stable tag.
- Never infer approval from a green CI run.

## Separate Legacy Stable track

- Branch: `legacy-stable`.
- Preserves the original It's Giving app under its original MIT license and third-party notices.
- One-time Windows x64 package only; not the clean-room implementation or a Beta promotion.
- Build workflow: `.github/workflows/legacy-stable-windows.yml`.
- Workflow checks out `legacy-stable`, scans source inputs for user media/model files and private data, builds with PyInstaller on Windows, generates a dependency version/license inventory, verifies expected package files, generates SHA-256, and uploads an Actions artifact.
- A separate release job has `contents: write` permission only when the pushed commit message begins `release:`. It creates or updates the one-time `legacy-v1.0.0` GitHub Release after the build job succeeds.
- The existing release named `Legacy-Stable` contains only the source ZIP; it is not the Windows EXE release.
- No user reaction media, personal calibration data, local virtualenv, or model weights are included.
- Target-PC webcam, tray, inference, and OBS behavior still require validation.

## GitHub Actions

- Beta CI: lint and core tests on Ubuntu and Windows.
- Legacy Windows build: isolated branch and hosted Windows runner.
- Clean-room Windows build: add after the Windows app entry point exists.
- Android build: add after mobile stack and app entry point are selected.
- Stable publishing: only after explicit approval of a specific tested Beta tag.

## Signing and secrets

- Never commit signing keys, passwords, API tokens, camera samples, or private recordings.
- Keep workflow permissions least-privilege.
- Grant `contents: write` only to the gated release job.
