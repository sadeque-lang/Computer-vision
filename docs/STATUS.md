# Project status

Last audited: 2027-01-02  
Repository: `sadeque-lang/GestureVision-Studio`  
Default branch: `main` (protected)

## Snapshot

| Area | Current state |
|---|---|
| Main | Governance, architecture, release policy and audit docs |
| Beta | Clean-room Python core, frame pipeline contracts and tests |
| Legacy Stable | Original app isolated; Windows x64 package built and artifact inspected |
| Windows clean-room app | Not implemented |
| Android | Not implemented |
| Product website | Not present in this repository |

## What is working

- Main branch protection and separation of clean-room Beta from legacy source.
- Beta core: 21-landmark observation contract, gesture candidate/event models, validated configuration, temporal stability gate, immutable frame packet contract, camera/output adapter protocols, and bounded latest-frame buffer.
- Ruff and 13 deterministic tests pass on Python 3.12, Ubuntu and Windows. Latest code/test CI: [53298370935](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53298370935); subsequent docs-sync CI: [53298528463](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53298528463).
- Legacy Windows x64 build: [run 53297265873](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53297265873).
- Legacy artifact ID `18465666495`; ZIP SHA-256 `51982A5489432136B38646BF7C4C5DE7FC0F718F63E9792E65D0A96B36F19888`.
- Legacy package includes EXE, dependency inventory, corrected license notices, GPL/LGPL license texts, pyvirtualcam v0.15.0 corresponding source and application source archive.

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
3. Implement Windows capture and OBS adapters against the new platform-neutral frame contracts.
4. Add UI, tray and reaction scheduling after capture/output adapters are validated.
5. Add held-out gesture evaluation before setting accuracy targets; start Android after Windows pipeline stability.
