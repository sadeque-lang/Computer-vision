# Fresh audit — 2027-01-02

Repository: `sadeque-lang/GestureVision-Studio`

## Scope and branch snapshot

Audited the live `main`, `beta`, and `legacy-stable` trees; latest Actions runs; open PRs; releases; workflows; uploaded archives; legacy source and final Windows artifact.

- `main` is protected.
- `beta` contains the clean-room platform-neutral Python core and tests.
- `legacy-stable` contains the original It's Giving source and isolated Windows packaging workflow.
- PRs #6–#18 are merged; no open PRs remain. Seventeen older topic branches remain beyond main/beta/legacy-stable; most correspond to squash-merged PRs and are candidates for pruning after owner review.
- Several old topic branches remain after their PRs were squash-merged. They are candidates for deletion after a final uniqueness check; branch deletion is not exposed by the connected GitHub actions used here.
- The only existing GitHub Release is the earlier source-only `Legacy-Stable` release. The new EXE is an Actions artifact, not a permanent release.
- No clean-room Windows app, Android client, or product website source exists in this repository.

## Latest clean-room Beta increment

- Added immutable `FramePacket`, `FrameSource`/`FrameSink` adapter protocols, and a thread-safe single-slot `LatestFrameBuffer` that replaces stale unread frames and rejects out-of-order sequence/timestamp values.
- Added `ReactionRouter` with manual priority/confidence tie-break and `ReactionScheduler` with 250 ms default delay (0–5000 ms configurable).
- Hardened committed gesture-event validation. The core now has 21 deterministic tests.
- [Beta CI run 53298939261](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53298939261) passed Ruff and all 21 tests on Ubuntu and Windows.

## What worked

- Repository rename, protected main, and separation of legacy and clean-room tracks.
- Beta lint and seven deterministic tests on Ubuntu and Windows; latest recorded Beta CI run 53297848822 passed.
- Legacy Windows x64 PyInstaller build in isolated Python 3.12 venv.
- Pinned runtime/build dependencies and installed dependency/license inventory.
- Exact pyvirtualcam v0.15.0 source and submodules collected and verified against commit `dbac4732168c21f1337e30182957130f678aa058`.
- Artifact 18465666495 downloaded and inspected. Required EXE, license texts, dependency inventory and corresponding-source archives were present.
- Product ZIP SHA-256 independently recomputed and matched: `51982A5489432136B38646BF7C4C5DE7FC0F718F63E9792E65D0A96B36F19888`.

## What failed and why

- **Early workflow runs:** failed before runner allocation; exact cause was not exposed by job logs.
- **Scanner:** initial post-PyInstaller scan rejected dependency-bundled resources. Fixed by scanning source inputs and known private-data paths before bundling.
- **Release job:** a previous publish job lacked a local Git checkout. Added checkout of the exact triggering commit. The final successful build was an ordinary build, so publishing was skipped.
- **Frozen runtime:** static audit found `sys.executable -c` would invoke the frozen EXE rather than Python. The frozen path now skips that subprocess; packaged runtime still needs a real PC test.
- **License inventory:** old notice incorrectly called pyvirtualcam MIT. It is GPL-2.0; pystray is LGPL-3.0. Notices and corresponding-source materials were added.
- **Build contamination:** runner-global packages appeared in the first inventory. Build moved to a clean venv with pinned packaging tools.

## What not to repeat

- Do not commit complete uploaded ZIPs, `.venv`, generated state, reaction media, recordings, calibration/custom gesture data, or model weights.
- Do not mix legacy source into clean-room Beta/Stable.
- Do not scan the compiled dependency bundle as if all its resources were user media.
- Do not build from the runner's global Python environment.
- Do not float versions when corresponding-source obligations depend on an exact dependency release.
- Do not mislabel licenses or publish binaries without required source and notices.
- Do not equate CI success with physical webcam/OBS acceptance.
- Do not claim a 1–5% error rate without held-out evaluation.
- Do not call an Actions artifact a permanent GitHub Release.

## Legacy artifact

- Run: [53297265873](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53297265873)
- Artifact ID: `18465666495`
- Artifact size: 113,643,904 bytes; retention expires 2027-02-01.
- Product ZIP: 114,444,943 bytes.
- SHA-256: `51982A5489432136B38646BF7C4C5DE7FC0F718F63E9792E65D0A96B36F19888`.
- Includes EXE, MIT app notice, corrected third-party notices, GPL-2.0/LGPL-3.0 license texts, dependency inventory, pyvirtualcam source including submodules, and `CORRESPONDING_SOURCE.zip`.
- No user reaction media, personal calibration/configuration or model-weight files found. Third-party library resources remain in the runtime bundle.
- No physical Windows launch/OBS acceptance yet. Publish job skipped; no permanent EXE release.

## Uploaded archive hygiene

- It's Giving archive: approx. 149.3 MB / 5,615 entries, including 5,564 local venv entries and 31 reaction assets. Never commit wholesale.
- Virtual Hand Clone: approx. 116.8 MB / 3,483 entries, including 3,290 venv entries, generated Godot files, Git metadata and a bundled model. Research reference only; do not copy wholesale.
- Useful research concept: two-hand 21-point normalized XYZ stream over localhost UDP JSON. Reimplementation must explicitly validate BGR/RGB conversion, monotonic timestamps, cleanup and packet/landmark shape.

## Next actions

1. Decide whether to distribute the Legacy binary under GPL-2.0-compatible terms or replace the GPL virtual-camera dependency.
2. Perform physical Windows/OBS acceptance and capture results.
3. Implement clean-room Windows capture/output interfaces and adapters in Beta.
4. Define held-out gesture evaluation and resource/latency benchmarks.
5. Keep Android and website work separate until their actual implementation/deployment targets are established.

## Evidence

- [Repository](https://github.com/sadeque-lang/GestureVision-Studio)
- [Latest Beta CI](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53297848822)
- [Final Legacy Windows build](https://github.com/sadeque-lang/GestureVision-Studio/actions/runs/53297265873)
- [pyvirtualcam v0.15.0](https://github.com/letmaik/pyvirtualcam/tree/v0.15.0)
- [pyvirtualcam GPL rationale](https://github.com/letmaik/pyvirtualcam/issues/4)
- [PyInstaller license exception](https://www.pyinstaller.org/en/stable/license.html)
- [pystray](https://github.com/moses-palmer/pystray)
