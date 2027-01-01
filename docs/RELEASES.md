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

## Licensing boundary

The repository's Apache-2.0 license covers the original foundation/documentation and files without a more specific notice. The existing It's Giving source archive carries a separate MIT license and copyright notice; preserve it when importing that source. Model files, datasets, and bundled assets need a per-item provenance/license review before public redistribution.
