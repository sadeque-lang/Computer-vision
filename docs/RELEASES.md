# Release channels and promotion policy

## Clean-room product

### Beta

- Branch: `beta`.
- Active implementation and test channel.
- Version tags use `vX.Y.Z-beta.N`.
- Beta artifacts may be unsigned and may contain known limitations; release notes must state them.
- The current Beta contains only the platform-neutral Python core and automated tests.

### Stable

- Version tags use `vX.Y.Z`.
- Stable requires explicit user approval of the exact tested Beta version tag.
- Freeze the exact commit, rerun CI and platform release checks, update notes, and create a separate immutable Stable tag.
- Never infer approval from a green CI run.
- Continue new work on Beta without rewriting a prior Stable tag.

## Separate Legacy Stable track

- Branch: `legacy-stable`.
- Preserves the original It's Giving application under its original MIT license and third-party notices.
- One-time Windows x64 package only; it is not the clean-room implementation or a Beta promotion.
- Build workflow: `.github/workflows/legacy-stable-windows.yml`.
- Workflow checks out `legacy-stable`, scans source inputs for excluded user media/model files and personal data, builds with PyInstaller on Windows, verifies required files, generates SHA-256, and uploads a temporary Actions artifact.
- The existing GitHub release named `Legacy-Stable` contains the legacy source ZIP only. It must not be described as the EXE release.
- Publish a Windows release asset only after a successful workflow, downloaded artifact inspection, checksum verification, and package-content review.
- No bundled reaction media, personal calibration data, local virtualenv, or model weights.

## GitHub Actions

- Beta CI: lint and core tests on Ubuntu and Windows.
- Legacy Windows build: isolated branch and hosted Windows runner.
- Clean-room Windows build: add after the clean-room Windows application entry point exists.
- Android build: add after mobile stack and app entry point are selected.
- Stable publishing: add only when the explicit Beta approval gate can be enforced.

## Signing and secrets

- Never commit signing keys, passwords, API tokens, camera samples, or private recordings.
- Keep workflow permissions least-privilege.
- Grant `contents: write` only to a dedicated release job that publishes releases.
- Keep build artifacts unsigned until signing is configured and tested.
