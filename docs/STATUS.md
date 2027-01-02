# Project status

Last audited: 2027-01-02  
Repository: `sadeque-lang/GestureVision-Studio`  
Default branch: `main` (protected)

## Snapshot

| Area | Current state |
|---|---|
| Main | Governance, architecture, release policy and audit docs |
| Beta | Clean-room platform-neutral core, tests, wheel and source distribution |
| Legacy Stable | Windows x64 binary published as `legacy-v1.0.0` |
| Clean-room Windows app | Not implemented |
| Android | Not implemented |
| Product website | Not present in this repository |

## Verified

- Main protected; legacy and clean-room tracks remain isolated.
- Beta: frame pipeline, temporal gesture gate, manual-priority reaction router, delayed scheduler.
- Latest Beta CI [run 53299627694](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53299627694): Ruff and 22 tests passed on Ubuntu and Windows.
- Clean Beta package [run 53299627743](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53299627743) succeeded; wheel and sdist artifact ID `18466421823`, SHA-256 `72e0e54df3954fbe956646154c76f3ec03fe8d5ebcd61b408207d2d7d3379c62`.
- Legacy release [`legacy-v1.0.0`](https://github.com/sadeque-lang/GestureVision-Studio/releases/tag/legacy-v1.0.0) published successfully. It includes the Windows x64 ZIP and SHA256SUMS.
- Legacy release workflow [run 53299532220](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53299532220) succeeded. Build, packaging, artifact download and release publication passed.

## Still outstanding

- Physical Windows acceptance of Legacy EXE: webcam, inference, tray, OBS.
- Clean-room Windows UI, capture, OBS adapter, tray, renderer and EXE.
- Android client/APK.
- Held-out gesture accuracy and performance benchmarks.
- Product website source/deployment.
- Review and prune 17 obsolete remote topic branches.

## Lessons / do not repeat

- Scan source inputs for private media; do not scan dependency-bundled resources after PyInstaller.
- Use isolated build environments and pinned dependencies.
- Include accurate third-party licenses and corresponding source.
- A successful build/release is not physical hardware acceptance.
- Keep legacy source separate from clean-room implementation.
- Never claim a numerical gesture error rate without held-out evaluation.

## Next actions

1. Test Legacy release on physical Windows hardware and OBS.
2. Implement clean-room Windows camera capture and OBS output against the frame contracts.
3. Connect reaction scheduling to asset loading and rendering.
4. Add UI, tray lifecycle, configuration persistence and format/GIF tests.
5. Evaluate gesture accuracy and latency on held-out recordings.
6. Start Android V1 after Windows pipeline stability.
