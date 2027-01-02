# Fresh repository and release audit

Audit date: 2027-01-02  
Repository: `sadeque-lang/GestureVision-Studio`

## Scope and method

This audit checked the live GitHub repository metadata, branch list, protected status of `main`, recursive trees for `main`, `beta`, and `legacy-stable`, open PRs, recent Actions runs, the Legacy release metadata, current source/workflow files, and both uploaded ZIP archives. It distinguishes committed source, CI evidence, build artifacts, and real-device acceptance.

## Verified repository facts

- Default branch is `main`; it is protected.
- Branches include `main`, `beta`, and `legacy-stable`, plus several older work branches. The audit did not delete historical branches.
- `beta` contains the clean-room Python core and CI workflow.
- `legacy-stable` contains the original legacy Python app and its Windows build workflow.
- The GitHub release named `Legacy-Stable` currently contains the legacy source ZIP only. It is not the Windows executable release.
- No Windows clean-room application, Android client, or deployed website source was found in the repository tree.

## What worked

1. Repository rename and branch separation are in place.
2. Main branch protection is active.
3. The clean-room Beta core and cross-platform test workflow exist.
4. Beta CI run 53164071489 passed on Ubuntu and Windows, running Ruff and seven tests.
5. Legacy source checkout, required-file validation, Python 3.12 setup, dependency installation, and PyInstaller EXE creation succeeded in legacy run 53172706127.
6. The original legacy source was uploaded without the local virtual environment, reaction media, calibration/custom gesture data, or bundled model weights.

## What failed and why

### Legacy package scan — confirmed root cause

Run 53172706127 reached the packaging step. The EXE build itself completed successfully. The subsequent scanner searched every file inside the PyInstaller distribution and rejected image extensions. PyInstaller bundles runtime resources from dependencies; some dependencies legitimately contain icons or other image resources. Those are not user-provided reaction assets.

The scan was checking the wrong boundary. The correct boundary is the source input tree and known private-data locations before packaging. The corrected workflow now scans `legacy/app` for user media/model extensions and blocked data folders, then verifies the expected EXE and license files in the assembled output. It does not mistake dependency resources for user media.

The corrected workflow commit on `legacy-stable` is `0d4481d23a219baf4e2029faecb364446e02d061`; follow-up run 53295621847 must be checked for a final conclusion and artifact.

### Earlier workflow attempts

Earlier runs failed before allocating jobs. Those runs did not provide job logs, so their precise failure cause was not established. Do not retroactively attribute them to the later package scanner.

### Stale documentation

The main README and status documents still described the old repository name and/or old product label. Beta status also retained obsolete statements that no core source existed and that PR #5 was pending. This audit refresh updates the status to reflect the actual branch split and verified evidence.

## Uploaded archive hygiene findings

### It's Giving archive

- Approximate ZIP size: 149.3 MB.
- 5,615 archive entries.
- 5,564 entries under the local `.venv`.
- 31 entries under the reaction-assets directory.
- The archive is a development snapshot, not a safe GitHub source upload. Do not commit it wholesale.

### Virtual Hand Clone archive

- Approximate ZIP size: 116.8 MB.
- 3,483 archive entries.
- 3,290 entries under a local `.venv`.
- 66 generated Godot `.godot` entries and 54 `.git` entries.
- It also contains IDE/generated state and a bundled model. Treat it as research material only; do not copy it wholesale.

Useful research observations recorded separately: two-hand 21-point normalized XYZ landmarks and a local UDP JSON boundary. The supplied snapshot also needs explicit BGR-to-RGB conversion review, monotonic inference timestamps, guarded resource cleanup, and robust JSON/landmark validation in any independent implementation.

## What not to repeat

- Never commit complete user development ZIPs, virtual environments, generated Godot state, model weights, calibration data, recordings, or reaction media.
- Never mix the legacy app source into clean-room Beta or Stable.
- Never run a media scanner against compiled dependency bundles when the requirement is to exclude user-provided reaction media.
- Never call an EXE build a release until the ZIP exists, checksum is verified, artifact is inspected, and a release asset is uploaded.
- Never infer hardware compatibility from a successful PyInstaller build.
- Never claim a gesture error rate without a representative held-out evaluation.
- Never bypass protected-main PR flow or treat a failed external code-review service as a passing review.
- Never treat an empty/no-job workflow run as evidence that a build executed.

## Audit severity and priorities

| Priority | Finding | Required action |
|---|---|---|
| P0 | Legacy Windows artifact not yet confirmed | Verify follow-up run, download and inspect artifact, then publish only if clean |
| P1 | Clean-room Windows app does not exist yet | Implement capture, UI, virtual-camera and reaction adapters in Beta |
| P1 | No target-PC OBS acceptance | Test with Windows webcam and OBS Virtual Camera |
| P1 | No accuracy/performance evaluation | Define held-out protocol and measure per-class/false-trigger metrics |
| P2 | Beta package metadata still uses legacy internal name | Rename distribution metadata without breaking import namespace |
| P2 | Historical work branches remain | Review and prune only after confirming they are no longer needed |
| P2 | No product website exists in this repository | Treat website as a separate project/deployment, not as completed here |

## Evidence links

- [Repository](https://github.com/sadeque-lang/GestureVision-Studio)
- [Beta CI run 53164071489](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53164071489)
- [Legacy failed packaging run 53172706127](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53172706127)
- [Legacy follow-up run 53295621847](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53295621847)
- [Legacy source release](https://github.com/sadeque-lang/GestureVision-Studio/releases/tag/Legacy)
