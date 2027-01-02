# Project status

Last audited: 2027-01-02  
Repository: `sadeque-lang/GestureVision-Studio`  
Default branch: `main` (protected)

## Snapshot

| Area | Current state |
|---|---|
| Main | Governance, architecture, release policy and audit docs |
| Beta | Clean-room Python core and tests; no desktop application yet |
| Legacy Stable | Original app isolated; Windows x64 package built and artifact inspected |
| Windows clean-room app | Not implemented |
| Android | Not implemented |
| Product website | Not present in this repository |

## What is working

- Main branch protection and separation of clean-room Beta from legacy source.
- Beta core: 21-landmark observation contract, gesture candidate/event models, validated configuration, temporal stability gate.
- Ruff and seven deterministic tests pass on Python 3.12, Ubuntu and Windows. Latest recorded Beta CI: [53297848822](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53297848822).
- Legacy Windows x64 build: [run 53297265873](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53297265873).
- Legacy artifact downloaded, inspected and checksum-verified. Artifact ID `18465666495`; ZIP SHA-256 `51982A5489432136B38646BF7C4C5DE7FC0F718F63E9792E65D0A96B36F19888`.
- Legacy package includes the EXE, dependency inventory, correct license notices, GPL/LGPL license texts, pyvirtualcam v0.15.0 corresponding source and application source archive.

## What is not done

- No physical Windows PC acceptance of Legacy EXE (webcam, tray, inference, OBS).
- No permanent Legacy binary GitHub Release; publishing is gated on explicit GPL-compatible distribution approval.
- No clean-room Windows UI, webcam capture, OBS adapter, tray lifecycle, reaction renderer or clean-room EXE.
- No Android client/APK.
- No held-out gesture accuracy/performance benchmark.
- No live product website in this repository.

## Lessons

- Scan source inputs for user media; do not scan dependency-bundled resources after PyInstaller.
- Use a clean build venv and pinned dependencies/tools.
- A successful build is not a runtime/OBS acceptance test.
- Include accurate third-party licenses and corresponding source before binary distribution.
- Keep legacy source and clean-room implementation isolated.

## Next actions

1. Obtain approval for GPL-2.0-compatible Legacy binary distribution, or replace the GPL virtual-camera dependency before release.
2. Run the packaged EXE on target Windows hardware and record webcam, tray, inference and OBS results.
3. Continue clean-room Beta: define camera/frame/output interfaces, then implement Windows capture and OBS adapter with tests.
4. Add gesture evaluation protocol before setting accuracy targets.
5. Build Android only after the Windows pipeline is stable and the mobile stack is validated.
