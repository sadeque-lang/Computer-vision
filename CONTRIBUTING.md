# Contributing

This is a personal-use-first open-source computer-vision project. Contributions should preserve privacy, reliability, and platform-specific correctness.

## Workflow

1. Open an issue for a substantial change or bug.
2. Create a focused branch from `main`.
3. Keep pull requests small and reviewable.
4. Add tests for behavior changes.
5. Update docs, configuration examples, and changelog where relevant.
6. Never commit secrets, private camera recordings, personal calibration samples, virtual environments, build outputs, or user-specific config.
7. Do not merge unreviewed changes that affect camera access, data storage, network behavior, permissions, or release signing.

## Local setup

The exact setup commands will be documented after the source baseline is imported and dependencies are reconciled. Do not install dependencies from the old project archive blindly; it contains historical environment state that must not be treated as a lockfile.

## Tests

- Pure geometry/classification logic should have deterministic unit tests.
- Camera/inference integration should have a separate test tier.
- Platform tests must run on the target operating system/device.
- Accuracy claims require a held-out evaluation set and published metrics.

## Third-party code and assets

Before adding third-party code, models, datasets, or images, record:
- Original URL and exact commit/tag.
- Author/maintainer.
- Source, model, and dataset license.
- Required attribution and notices.
- Local modifications.
- Whether redistribution is permitted.

## Safety

Do not add covert recording, identification, tracking, or safety-critical control features. Camera-related features must be visible, permission-based, and controllable by the user.
