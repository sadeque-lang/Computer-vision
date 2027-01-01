# Release channels and promotion policy

## Beta is the active clean-room development channel

- Branch: `beta`.
- Version tags: `vX.Y.Z-beta.N`, for example `v0.3.0-beta.1`.
- Beta builds are for user testing and may contain regressions.
- Clean-room Stable requires explicit user confirmation of the exact Beta tag.
- Do not merge/push an unconfirmed Beta candidate to clean-room Stable.

## One-time Legacy Stable exception

- Branch: `legacy-stable`.
- This is a preservation release of the uploaded legacy Windows application, not the clean-room rebuild.
- The package must retain the application's original MIT license and include third-party notices.
- No reaction images or GIFs may be included until redistribution rights are verified. “Absolute Cinema” is explicitly excluded.
- No calibration/custom-gesture data, virtual environment, cached bytecode, or bundled model weights.
- Users may add their own image/GIF assets.
- The legacy package is not a guarantee of hardware-tested compatibility; Windows webcam, GUI/tray, MediaPipe inference, and OBS Virtual Camera acceptance remain unverified.
- Legacy Stable must never be used as the source of clean-room Beta or Stable code.

## GitHub Actions and platform builds

Planned workflows:
- `.github/workflows/ci.yml`: pull-request checks and unit tests.
- `.github/workflows/beta.yml`: build clean-room artifacts for Beta tags/branch updates.
- `.github/workflows/stable.yml`: publish clean-room artifacts only after an approved Stable tag.
- Windows EXE: GitHub-hosted Windows runner.
- Android APK: GitHub-hosted Linux runner with pinned JDK/Android SDK/Gradle.

## Signing and secrets

- Early Beta builds can be unsigned.
- Android public release signing needs a release keystore and credentials in GitHub Actions secrets/environments.
- Windows code signing is optional and needs a certificate plus protected secrets.
- Never commit signing keys, passwords, API tokens, camera samples, or private recordings.
- Keep workflow permissions least-privilege; grant `contents: write` only to release jobs that publish GitHub Releases.

## Required release gates

1. Automated tests and static checks pass.
2. Windows and/or Android packaging succeeds on hosted runners.
3. Third-party license inventory and notices are complete.
4. Privacy/security review and release notes are current.
5. Device acceptance is recorded (Windows camera/OBS, Android camera lifecycle).
6. User explicitly approves the exact clean-room Beta tag before clean-room Stable promotion.
