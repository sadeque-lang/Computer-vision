# Current status and completed work

Last reviewed: 2027-01-01

## Repository state

- Dedicated repository: `sadeque-lang/Computer-vision`.
- Public repository, default branch `main`.
- The repository was empty at first connection. A minimal project README has been committed to initialize it.
- Foundational documentation is being prepared on `docs/project-foundation` for review before merging.
- Earlier project work lives in separate archives and an earlier repository/workstream. It is not yet imported into this repository.

## Existing application work (from prior project audit)

| Component | What exists | Validation status |
|---|---|---|
| It's Giving | Python desktop application, intended as the primary product | Source archive inspected; full clean-machine acceptance test pending |
| Hand inference | MediaPipe Tasks hand tracking, configured for up to two hands | Existing code inspected |
| Landmark data | MediaPipe provides full 21-point hand landmarks and handedness | Confirmed in the reference integration |
| Static gesture classifier | First geometry-based classifier added in a local working copy | Synthetic unit tests passed; webcam robustness not measured |
| Reaction mapping | Configurable gesture-to-existing-reaction mapping in local working copy | Code path implemented; full UI/config acceptance pending |
| Custom gesture calibration | Existing custom gesture flow and prototype data in the prior app | Needs end-to-end regression testing |
| Camera/OBS output | Existing pyvirtualcam/OpenCV path | Must verify on Windows and in OBS/target apps |
| Tray and preview behavior | Existing requested behaviors are part of the baseline | Must verify after import |
| Image handling | Broad Pillow formats and WebP asset optimization were part of previous work | Re-audit actual source and asset pipeline |
| Android | No validated Android build | Not started |

## Prior hand-classifier test results

The local working copy had four synthetic tests:
- Peace sign.
- Pointing gesture.
- Open palm.
- Invalid landmark count.

The tests passed and Python compilation passed. These are geometry/unit tests only. They do **not** demonstrate camera accuracy, robust rotation invariance, low false-positive rates, or the previously discussed 1–5% error objective.

## External integration status

A previous integration branch and draft PR were created in the broader AI-optimization repository. That work is separate from this dedicated repository. We should import reviewed source and documentation here, not make this new repo depend on the old repo remaining the canonical home.

## Immediate next actions

1. Import a clean source snapshot of It's Giving without `.venv`, `.git`, caches, generated files, or personal data.
2. Import only the relevant Virtual Hand Clone Python reference code/model after license and model provenance checks.
3. Reconcile package versions and create clean install instructions.
4. Add tests around landmark normalization, hand orientation, two-hand identity, debounce, and custom calibration.
5. Establish a Windows acceptance-test checklist before claiming the EXE path is ready.
6. Start a small Android proof of concept to test actual MediaPipe camera inference and packaging constraints.
