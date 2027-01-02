# GestureVision Studio — project history

Last updated: 2027-01-02

## Goal

Build a reliable, configurable gesture-controlled camera/reaction application for Windows OBS Virtual Camera first, with a separately scoped Android V1. Keep the new implementation clean-room and maintain a separate one-time preservation track for the original It's Giving app.

## Timeline

### 2026-10 to 2026-11 — original app requirements and audit

Requirements included configurable camera/output dimensions, resizable UI/preview, gesture detection toggle without stopping virtual camera, automatic tray minimization, custom gesture/image calibration, manual gesture priority, multi-hand support, broad image formats, GIF timing, compressed assets, and universal reaction delay. Streaming/recording performance was prioritized over a single-file executable.

The supplied Windows source ZIP contained a local virtual environment and reaction assets, so the entire archive was not suitable for GitHub upload.

### 2027-01-01 — repository and clean-room foundation

- Repository renamed to `sadeque-lang/GestureVision-Studio`.
- Protected `main` established.
- Clean-room governance, Apache-2.0 policy, safety boundaries, architecture, research, release policy, and directory scaffold added.
- `beta` branch created for active clean-room implementation.
- Platform-neutral core added: 21-landmark data contract, gesture candidate/event models, validated config, and temporal gesture gate.
- Cross-platform CI added for Python 3.12 on Ubuntu and Windows.
- Beta CI run 53164071489 passed Ruff and seven pytest cases.
- Original legacy app source added to `legacy-stable` with its original MIT license and third-party notices.
- Source-only Legacy release uploaded; it does not contain the Windows EXE.
- Virtual Hand Clone reviewed as a research reference; no code/model imported.

### 2027-01-02 — audit, packaging repair, and docs

- Rechecked repository branches, PRs, Actions runs, releases, and recursive file trees.
- Run 53172706127 confirmed that dependency installation and PyInstaller EXE creation succeeded, but the distribution scan failed because it rejected third-party dependency images.
- Moved the exclusion scan to source inputs; run 53295621847 then passed all build/package/upload steps.
- Downloaded and inspected artifact 18464362538; verified EXE and legal/README files and independently recomputed SHA-256.
- Refreshed README, status, roadmap, research, release policy, project history, and audit documentation.
- Renamed Beta distribution metadata to `gesturevision-studio-core` while retaining the existing internal `itsgiving` import namespace for now.
- Updated CI actions to current major versions.
- Added a follow-up workflow proposal for installed dependency inventory and gated release publishing.

## What worked

- Branch isolation and protected main.
- Clean-room core CI.
- Legacy dependency installation and PyInstaller on hosted Windows.
- Source-only user media/model scan.
- Artifact packaging, upload, download, and checksum verification.

## What failed and why

- Early legacy runs failed before runner allocation; logs were unavailable, so no exact cause was established.
- Run 53172706127 failed because a scanner checked compiled dependencies rather than source inputs.
- Docs drifted across branches and retained old product/repository names; a canonical audit refresh corrected this.
- The first successful package did not yet include a full generated transitive dependency/license table; PR #8 adds that before permanent publication.

## Decisions to preserve

- Legacy Stable remains separate and one-time.
- Clean-room Beta is the only active product-development branch.
- Clean-room Stable requires explicit user approval of an exact Beta version.
- No full archive uploads or private user data in Git.
- No accuracy promises without held-out measurement.
- No release claim without artifact inspection, checksum, legal inventory, and platform acceptance.
