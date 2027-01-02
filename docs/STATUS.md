# Project status

Last audited: 2027-01-02  
Repository: `sadeque-lang/GestureVision-Studio`  
Default branch: `main` (protected)

## Current state

| Track | Branch | State | Evidence |
|---|---|---|---|
| Governance/docs | `main` | Fresh audit/history/release docs merged | PRs #6–#9 merged |
| Clean-room core | `beta` | Platform-neutral core only | Latest docs-sync CI runs passed on Ubuntu/Windows |
| Legacy app | `legacy-stable` | Source preserved; packaging fixes in progress | Hosted Windows builds |
| Clean-room Windows | `beta` | Not implemented | No UI, camera adapter, OBS adapter, or EXE |
| Android | planned | Not implemented | No Android client/APK |
| Product website | separate/not found here | Not part of this repository | No web app/site project in repository tree |

## Implemented clean-room Beta

- 21-landmark hand observation contract and gesture candidate/event models.
- Validated config and temporal stability gate.
- Seven deterministic tests and Ruff lint on Python 3.12, Ubuntu and Windows.
- Distribution metadata renamed to `gesturevision-studio-core`; internal `itsgiving` module namespace is retained temporarily to avoid a risky rename without migration tests.

## Legacy build evidence

- Run 53172706127: PyInstaller built the EXE, but the post-build scanner incorrectly rejected dependency-bundled images.
- Run 53295621847: corrected source-only scan passed; artifact built and uploaded.
- Run 53296288622: Windows build, dependency inventory, PyInstaller, package verification, checksum, and artifact upload all passed. The separate release job failed because it attempted `gh release create --target` without checking out a local Git repository. PR #9 adds that checkout.
- Static source audit then found a frozen-runtime issue: `preflight()` used `sys.executable -c`, but in a frozen PyInstaller build `sys.executable` is the app EXE. The source now skips that subprocess preflight when frozen and stores user state beside the EXE rather than inside `_internal`.
- Dependency inventory revealed the old notice incorrectly labelled `pyvirtualcam` as MIT. It is GPL-2.0; `pystray` is LGPL-3.0. PR #10 adds corresponding source, accurate license texts, and a source archive to the package.
- No permanent Windows EXE release has been published. Do not describe the earlier successful artifact as the final release.

## Not implemented or not accepted

- Clean-room Windows UI, webcam capture, OBS output, tray lifecycle, reaction renderer.
- Clean-room EXE and Android APK.
- Real Windows PC webcam/OBS acceptance for Legacy Stable.
- Gesture accuracy/performance evaluation.
- Custom gesture calibration and manual priority in the clean-room implementation.

## Next steps

1. Validate PR #10 and the updated license/source packaging build.
2. Confirm the packaged app starts correctly on a Windows target machine.
3. Obtain explicit user approval for the GPL-2.0-compatible Legacy binary distribution before publishing its permanent GitHub Release.
4. Continue clean-room Windows implementation on Beta.
