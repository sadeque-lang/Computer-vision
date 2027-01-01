# Release channels and promotion policy

## Beta is the active development channel

- Branch: `beta`.
- Version tags: `vX.Y.Z-beta.N`, for example `v0.3.0-beta.1`.
- Each tag is immutable and produces named Windows and Android artifacts where those platform builds are ready.
- Beta builds are for user testing and may contain regressions.
- New work continues on Beta after each candidate; do not rewrite old tags.

## Stable requires explicit user approval

- Stable tags use `vX.Y.Z` without a prerelease suffix.
- A Stable release must be built from the exact commit of a Beta candidate that the user has explicitly confirmed as usable.
- After confirmation: freeze the commit, rerun CI and platform release checks, update release notes, then create the Stable tag/release.
- Do not merge/push an unconfirmed Beta candidate to Stable.
- Do not create a Stable tag merely because CI passed.
- The user may continue requesting changes on Beta after a Stable release; Stable remains unchanged until a later Beta is confirmed.

## GitHub Actions

Planned workflows:
- `.github/workflows/ci.yml`: pull-request checks and unit tests.
- `.github/workflows/beta.yml`: build artifacts for Beta tags/branch updates.
- `.github/workflows/stable.yml`: build and publish only after an approved Stable tag.
- Windows EXE: GitHub-hosted Windows runner.
- Android APK: GitHub-hosted Linux runner with pinned JDK/Android SDK/Gradle.

Workflows will be added once the independent application entry points and packaging configuration exist. No workflow should guess paths or package the legacy archive.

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
6. User explicitly approves the exact Beta tag before Stable promotion.
