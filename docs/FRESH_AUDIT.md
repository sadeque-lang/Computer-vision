# Fresh repository and release audit

Audit date: 2027-01-02  
Repository: `sadeque-lang/GestureVision-Studio`

## Scope

Checked live repository metadata, branch protection, recursive trees for `main`, `beta`, and `legacy-stable`, PRs, Actions runs/jobs/logs/artifacts, release metadata, workflow/source files, uploaded ZIP archives, and static legacy source paths/lifecycle.

## Repository state

- Default branch `main` is protected.
- `beta` holds the clean-room platform-neutral Python core and tests.
- `legacy-stable` holds the original app and isolated Windows packaging workflow.
- PRs #6–#9 are merged. PR #10 proposes license/source packaging corrections.
- The existing `Legacy-Stable` release contains only the source ZIP, not the Windows EXE.
- No clean-room Windows app, Android client, or product website source exists in this repository.

## What worked

- Repository rename, protected main, and clean-room/legacy branch separation.
- Beta CI on Ubuntu and Windows: Ruff and seven deterministic tests passed; later documentation-sync runs also passed.
- Legacy source checkout, dependency installation, PyInstaller build, source-only user-media/model scan, distribution assembly, dependency inventory, checksum generation, and artifact upload.
- The source audit confirmed existing legacy functionality for configurable output dimensions, gesture-detection toggle while virtual camera remains live, tray hiding, custom gesture calibration, manual priority, two-hand inference, image format handling, WebP optimization, GIF timing, and universal reaction delay.
- The package build's checksum was independently verified.

## What failed and why

### Scanner failure

Run 53172706127 failed after PyInstaller had succeeded because the scanner inspected dependency-bundled resources as if they were user reaction assets. The scanner now runs against source inputs and checks known private-data directories.

### Release-job failure

Run 53296288622 built and uploaded the package successfully, but the release job failed because the Ubuntu publish runner did not check out a local Git repository before `gh release create --target`. PR #9 adds checkout of the exact triggering commit. This was a release-job issue, not a Windows build failure.

### Frozen EXE preflight

Static inspection found that `preflight()` invoked `sys.executable -c`. In a PyInstaller-frozen application, `sys.executable` points to the packaged EXE, not `python.exe`; relaunching it with `-c` can fail argument parsing. The legacy source now skips the interpreter subprocess check when frozen. It also places config/models/calibration/user assets beside the EXE instead of in the internal bundle folder. This patch still requires packaged runtime testing.

### License error

The old third-party notice incorrectly called `pyvirtualcam` MIT. Upstream package metadata identifies it as GPL-2.0, and the maintainer explains that it includes GPL-licensed native virtual-camera code. `pystray` is LGPL-3.0. The Windows package must not be described as MIT-only. PR #10 pins pyvirtualcam v0.15.0, collects its full source recursively including submodules, includes GPL/LGPL license texts and a corresponding-source archive, and corrects notices. A build must validate these additions before release.

## Uploaded archive hygiene

### It's Giving archive

- Approx. 149.3 MB and 5,615 entries.
- 5,564 local `.venv` entries and 31 reaction asset entries.
- Do not commit wholesale.

### Virtual Hand Clone archive

- Approx. 116.8 MB and 3,483 entries.
- 3,290 local `.venv` entries, 66 generated `.godot` entries, 54 `.git` entries, and bundled model.
- Research only; do not copy wholesale.

Virtual Hand Clone's useful concept is a two-hand 21-point normalized XYZ landmark stream over localhost UDP JSON. Its supplied code needs explicit BGR/RGB review, monotonic timestamps, guaranteed cleanup, and packet/landmark validation if reimplemented.

## What not to repeat

- Do not commit complete development ZIPs, virtual environments, generated state, user media, calibration data, recordings, or model weights.
- Do not mix legacy app source into clean-room Beta/Stable.
- Do not scan compiled dependency bundles for user media.
- Do not call a PyInstaller build a release without artifact inspection and checksum verification.
- Do not treat a build as proof of webcam/OBS compatibility.
- Do not make accuracy claims without held-out measurement.
- Do not mislabel dependency licenses or publish a binary without corresponding source obligations satisfied.
- Do not call a release workflow green if the build job passed but the publish job failed.

## Priorities

| Priority | Finding | Action |
|---|---|---|
| P0 | License/source package not yet validated | Merge PR #10, build, inspect corresponding source and license files |
| P0 | Legacy binary not target-PC tested | Test app startup, webcam, tray, inference and OBS on Windows |
| P1 | Clean-room Windows app not implemented | Implement capture/UI/virtual-camera/reaction adapters in Beta |
| P1 | No gesture evaluation | Define held-out protocol and measure per-class/false-trigger metrics |
| P2 | No product website in this repository | Track site separately; do not claim it is live here |

## Evidence

- [Repository](https://github.com/sadeque-lang/GestureVision-Studio)
- [Beta CI](https://github.com/sadeque-lang/GestureVision-Studio/actions)
- [Legacy scanner failure](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53172706127)
- [Successful Windows package build](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53295621847)
- [Dependency-inventory build / release-job failure](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53296288622)
- [pyvirtualcam v0.15.0](https://github.com/letmaik/pyvirtualcam/tree/v0.15.0)
- [pyvirtualcam GPL rationale](https://github.com/letmaik/pyvirtualcam/issues/4)
- [PyInstaller license exception](https://www.pyinstaller.org/en/stable/license.html)
- [pystray license](https://github.com/moses-palmer/pystray)
