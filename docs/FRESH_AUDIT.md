# Fresh repository and release audit

Audit date: 2027-01-02  
Repository: `sadeque-lang/GestureVision-Studio`

## Scope

Checked live repository metadata, branch protection, recursive trees for `main`, `beta`, and `legacy-stable`, PRs, Actions runs/jobs/logs/artifacts, release metadata, workflows, legacy source, and both uploaded ZIP archives. Downloaded and inspected the final Windows Actions artifact and its nested product/source ZIPs.

## Repository state

- Default branch `main` is protected.
- `beta` contains the clean-room platform-neutral Python core and tests.
- `legacy-stable` contains the original app and isolated Windows packaging workflow.
- PRs #6–#11 are merged; main remains protected.
- The existing release `Legacy-Stable` contains only the earlier source ZIP, not the Windows EXE.
- No clean-room Windows app, Android client, or product website source exists in this repository.

## What worked

1. Repository rename, protected main, and separation of clean-room Beta from legacy source.
2. Beta CI on Ubuntu and Windows: Ruff and seven deterministic tests passed; later documentation-sync CI runs passed.
3. Legacy source checkout, pinned Python dependencies, clean build virtual environment, dependency/license inventory, and exact pyvirtualcam source retrieval.
4. PyInstaller Windows x64 build and package assembly.
5. Artifact 18465666495 downloaded and inspected; required EXE, license texts, dependency inventory, and corresponding-source archives were present.
6. Product ZIP SHA-256 independently recomputed and matched.

## What failed and why

### Scanner failure

Run 53172706127 failed after PyInstaller had succeeded because the scanner inspected dependency-bundled resources as if they were user reaction assets. The corrected workflow scans source inputs and blocked private-data folders before packaging.

### Release-job failure

Run 53296288622 passed the Windows build and artifact upload, but the separate release job failed because `gh release create --target` ran without a local Git checkout. PR #9 added checkout of the exact triggering commit. A later run verified the updated build path; the final run skipped release publishing because it was not a release-prefixed push.

### Frozen EXE preflight

Static inspection found that `preflight()` invoked `sys.executable -c`. In a PyInstaller-frozen application, `sys.executable` points to the packaged EXE; relaunching it with `-c` can fail argument parsing. The legacy source now skips that subprocess preflight when frozen and stores configuration/models/calibration/user assets beside the EXE instead of inside `_internal`. The final build compiles this patch, but runtime acceptance still requires a real Windows test.

### License error

The old notice incorrectly labelled `pyvirtualcam` MIT. Upstream metadata identifies pyvirtualcam 0.15.0 as GPL-2.0; its maintainer explains that it includes GPL-licensed native virtual-camera code. `pystray` is LGPL-3.0. PR #10 corrected the notices and added GPL/LGPL license texts, exact pyvirtualcam v0.15.0 source with submodules, and a corresponding-source archive. The app's own source retains MIT; the combined binary must comply with the bundled component licenses.

### Build environment contamination

The first dependency inventory included runner-global packages. PR #11 moved the build into a clean venv and pinned PyInstaller/pip-licenses. The final dependency inventory contains 32 packages and excludes unrelated runner packages such as pipx.

## Final artifact inspection

- Workflow run: [53297265873](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53297265873)
- Artifact ID: `18465666495`, name `ItsGiving-Legacy-Stable-Windows-x64`.
- Actions artifact: 113,643,904 bytes; expires 2027-02-01.
- Product ZIP: 114,444,943 bytes.
- SHA-256: `51982A5489432136B38646BF7C4C5DE7FC0F718F63E9792E65D0A96B36F19888`.
- Required EXE and documentation/license files: present.
- `CORRESPONDING_SOURCE.zip`: present; contains application source, exact pyvirtualcam v0.15.0 source archive, GPL license and dependency inventory.
- pyvirtualcam source commit: `dbac4732168c21f1337e30182957130f678aa058`.
- pystray LGPL text and pyvirtualcam GPL text: present.
- Model-weight extensions (.task, .tflite, .onnx, .pt, .pth, .safetensors): none found.
- No user reaction collection or personal calibration/configuration data found.
- Some image/GIF resources from third-party dependencies remain in the PyInstaller bundle; these are not user reaction assets.
- The EXE has not been launched on a physical Windows desktop; webcam, tray, inference and OBS acceptance remain unverified.
- The publish job was skipped; no permanent Windows GitHub Release exists yet.

## Uploaded archive hygiene

### It's Giving archive

- Approx. 149.3 MB and 5,615 entries.
- 5,564 local `.venv` entries and 31 reaction-asset entries.
- Do not commit wholesale.

### Virtual Hand Clone archive

- Approx. 116.8 MB and 3,483 entries.
- 3,290 local `.venv` entries, 66 generated `.godot` entries, 54 `.git` entries, and a bundled model.
- Research only; do not copy wholesale.

Virtual Hand Clone's useful concept is a two-hand 21-point normalized XYZ landmark stream over localhost UDP JSON. The supplied snapshot also needs explicit BGR/RGB conversion review, monotonic timestamps, guaranteed cleanup, and packet/landmark validation if reimplemented.

## What not to repeat

- Do not commit complete development ZIPs, virtual environments, generated state, user media, calibration data, recordings, or model weights.
- Do not mix legacy app source into clean-room Beta/Stable.
- Do not scan compiled dependency bundles for user media.
- Do not build in the hosted runner's global Python environment.
- Do not leave dependency versions floating when source/license compliance depends on an exact version.
- Do not mislabel dependency licenses or distribute a binary without corresponding source and notices.
- Do not call a PyInstaller build a release until the artifact is inspected and the checksum verified.
- Do not infer webcam/OBS compatibility from a successful build.
- Do not publish the GPL-compatible binary without explicit user approval.
- Do not make accuracy claims without held-out measurement.

## Priorities

| Priority | Finding | Action |
|---|---|---|
| P0 | Permanent Legacy release awaits license approval | Ask user to approve GPL-2.0-compatible distribution or choose dependency replacement |
| P0 | Legacy EXE lacks target-PC acceptance | Test startup, webcam, tray, inference and OBS on Windows |
| P1 | Clean-room Windows app not implemented | Implement capture/UI/virtual-camera/reaction adapters in Beta |
| P1 | No gesture evaluation | Define held-out protocol and measure per-class/false-trigger metrics |
| P2 | No product website in this repository | Track site separately; do not claim it is live here |

## Evidence

- [Repository](https://github.com/sadeque-lang/GestureVision-Studio)
- [Latest Beta CI run 53297848822](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53297848822)
- [Legacy scanner failure](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53172706127)
- [Legacy build and release-job failure](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53296288622)
- [Final Windows build and artifact](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53297265873)
- [pyvirtualcam v0.15.0](https://github.com/letmaik/pyvirtualcam/tree/v0.15.0)
- [pyvirtualcam GPL rationale](https://github.com/letmaik/pyvirtualcam/issues/4)
- [PyInstaller license exception](https://www.pyinstaller.org/en/stable/license.html)
- [pystray license](https://github.com/moses-palmer/pystray)
