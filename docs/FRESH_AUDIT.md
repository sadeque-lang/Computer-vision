# Fresh repository and release audit

Audit date: 2027-01-02  
Repository: `sadeque-lang/GestureVision-Studio`

## Scope

Checked live repository metadata, branch list/protection, recursive trees for `main`, `beta`, and `legacy-stable`, open PRs, Actions runs/jobs/logs/artifacts, release metadata, workflow/source files, and both uploaded ZIP archives. The audit separates source state, CI, packaged artifacts, and real-device acceptance.

## Verified repository facts

- Default branch: `main`; branch protection is enabled.
- `beta` contains the clean-room Python core and CI.
- `legacy-stable` contains the original legacy app source and its Windows package workflow.
- PR #6 (workflow repair) and PR #7 (fresh documentation/audit) are merged.
- PR #8 is the follow-up workflow enhancement for dependency inventory and gated release publication.
- Existing GitHub release `Legacy-Stable` contains the legacy source ZIP only, not the Windows executable.
- No clean-room Windows app, Android client, or deployed website source exists in this repository.

## What worked

1. Repository rename, protected main, and separation of clean-room Beta from legacy source.
2. Beta CI run 53164071489 passed on Ubuntu and Windows with Ruff and seven tests.
3. Legacy Windows source checkout, validation, Python 3.12 setup, dependency installation, and PyInstaller build.
4. Corrected source-only scan and distribution assembly.
5. Legacy run 53295621847 completed successfully and uploaded artifact 18464362538.
6. Artifact was downloaded and inspected. It contains the expected executable and legal/README files; the nested ZIP checksum was independently verified.

## What failed and why

### Confirmed Legacy packaging failure

Run 53172706127 completed dependency installation and PyInstaller successfully, then failed at the post-build scan. The scan searched every file in the compiled PyInstaller folder and treated dependency-provided images as forbidden user media. This was a boundary error: dependencies legitimately include icons/sample images.

The correction scans the original `legacy/app` source inputs for user media/model files and blocked private folders before packaging. It then verifies the expected EXE and documentation in the output. It does not scan dependency-bundled resources as user reaction media.

### Earlier no-job runs

Several earlier runs failed before runner allocation and exposed no job logs. Their exact causes were not established; do not invent a cause.

### Documentation drift

Main and Beta contained stale product/repository naming and contradictory status statements. PR #7 refreshes canonical docs; Beta was also updated separately.

### Release metadata gap

The first successful artifact included direct third-party notices, but not an automatically generated full installed-package dependency/license inventory. PR #8 adds a pip freeze manifest and a pip-licenses table, and a separate least-privilege publish job.

## Artifact inspection

- Actions run: [53295621847](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53295621847)
- Artifact ID: `18464362538`.
- Artifact ZIP: approximately 107 MB.
- Inner product ZIP: 107,879,283 bytes.
- SHA-256: `B1779074A577AE7A7A6764647AA89EC7DC11C8EE6DDA0FF4366D5B28AE49C141`.
- Required files found: EXE, LICENSE, THIRD_PARTY_NOTICES.md, README.txt.
- Model-weight extensions (.task, .tflite, .onnx, .pt, .pth, .safetensors): none found.
- Image/GIF files in the compiled bundle are third-party dependency resources, including Matplotlib/Tk sample/icon resources. User reaction assets were excluded at source scan.
- The EXE has not been launched on a physical Windows desktop; webcam and OBS behavior are unverified.

## Uploaded archive hygiene

### It's Giving archive

- Approx. 149.3 MB, 5,615 ZIP entries.
- 5,564 entries under a local `.venv`.
- 31 entries under the reaction-assets directory.
- Do not commit the full archive.

### Virtual Hand Clone archive

- Approx. 116.8 MB, 3,483 ZIP entries.
- 3,290 entries under a local `.venv`.
- 66 generated Godot `.godot` entries and 54 `.git` entries.
- Contains generated/IDE state and a bundled model. Research reference only; do not copy wholesale.

Useful research observations: two-hand, 21-point normalized XYZ landmarks and a local UDP JSON boundary. The supplied snapshot also needs explicit BGR-to-RGB conversion review, monotonic inference timestamps, guaranteed resource cleanup, and robust JSON/landmark validation in any independent implementation.

## What not to repeat

- Do not commit complete development ZIPs, virtual environments, generated Godot state, user media, calibration data, recordings, or model weights.
- Do not mix legacy app source into clean-room Beta/Stable.
- Do not scan compiled dependency bundles for user media.
- Do not call a PyInstaller success a release until artifact contents and checksums are inspected.
- Do not infer webcam/OBS compatibility from a successful build.
- Do not promise accuracy without held-out evaluation.
- Do not bypass protected-main PR flow.
- Do not claim a workflow passed without checking its exact run and artifact.

## Priorities

| Priority | Finding | Action |
|---|---|---|
| P0 | Legacy release still needs a permanent GitHub Release asset | Validate PR #8, rebuild with dependency inventory, then publish via gated job |
| P1 | Clean-room Windows app not implemented | Build camera, UI, virtual-camera and reaction adapters in Beta |
| P1 | No physical OBS acceptance | Test on target Windows hardware |
| P1 | No gesture evaluation | Define held-out protocol and measure per-class/false-trigger metrics |
| P2 | Beta package metadata and docs | Keep project name consistent; preserve module namespace until migration is tested |
| P2 | Historical branches remain | Prune only after checking no work depends on them |
| P2 | No product website in this repo | Track site separately; do not claim it is live here |

## Evidence

- [Repository](https://github.com/sadeque-lang/GestureVision-Studio)
- [Beta CI](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53164071489)
- [Failed scanner run](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53172706127)
- [Successful Legacy build](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53295621847)
- [Existing source-only Legacy release](https://github.com/sadeque-lang/GestureVision-Studio/releases/tag/Legacy)
