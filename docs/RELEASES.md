# Release channels and GitHub Actions

## Channels

### Stable
- Source: protected `main` after reviewed pull requests.
- Trigger: manually approved version tag, for example `v1.0.0`.
- Output: versioned Windows EXE package and Android APK when each platform passes its release gate.
- GitHub Release: normal release, not marked prerelease.
- No experimental features or unreviewed model changes.

### Beta
- Source: dedicated `beta` branch or beta prerelease tags, for example `v1.1.0-beta.1`.
- Trigger: push/merge to beta or an explicit beta tag.
- Output: clearly named beta artifacts and prerelease notes.
- GitHub Release: marked prerelease.
- Beta users should expect regressions and should not overwrite Stable installations without a backup.

## Build infrastructure

Use GitHub-hosted runners only:
- Windows packaging: `windows-latest`.
- Android packaging: `ubuntu-latest` with a pinned JDK, Android SDK/NDK as required, Gradle wrapper, and dependency caching.

No local PC, self-hosted runner, or separately managed VM is part of the planned build pipeline.

## Planned workflow layout

- `.github/workflows/ci.yml` — PR checks, Python tests, lint/type checks, dependency/security checks.
- `.github/workflows/build-windows.yml` — Windows EXE packaging and artifact upload.
- `.github/workflows/build-android.yml` — Android APK packaging and artifact upload.
- `.github/workflows/release.yml` — attach validated artifacts to Stable or Beta GitHub Releases.

Workflows will be implemented against the actual imported app structure and packaging configuration. We should not invent entry-point paths or Android project paths before inspecting the source and selecting the Android stack.

## Signing and secrets

Early builds can be unsigned:
- Windows EXE: unsigned builds are sufficient for internal CI testing. Public code signing is optional and requires a certificate plus protected GitHub secrets.
- Android: debug APKs can be built without a private release keystore. A distributable signed release APK requires a keystore and credentials stored as GitHub Actions secrets/environment secrets.

Never commit signing keys, passwords, API tokens, camera samples, or personal recordings.

## Reliability gates

Before a Stable tag is accepted:
1. CI tests pass.
2. Windows packaging succeeds on hosted Windows runner.
3. Android packaging succeeds on hosted Linux runner, if that platform is included in the release.
4. Dependency and third-party license inventory is current.
5. Release notes and known issues are documented.
6. Device acceptance checklist is completed for camera/OBS or Android camera lifecycle.
7. No unverified accuracy claims are made.

CI proves that code builds and automated tests pass; it does not prove hardware camera compatibility.
