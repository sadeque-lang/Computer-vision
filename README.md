# GestureVision Studio

GestureVision Studio is a clean-room, open-source gesture-controlled camera and reaction-overlay application. The first product target is Windows with OBS Virtual Camera; Android is a separate, deliberately scoped follow-on target.

The repository contains two strictly separated tracks:

- **Clean-room implementation** — active development on `beta`, with governance and release policy on `main`. New code is authored independently under Apache-2.0.
- **It's Giving Legacy Stable** — a one-time preservation/build track on `legacy-stable`, retaining its original MIT license and third-party notices. It is not the clean-room product and must not be merged into it.

## Product goals

- Windows desktop application with configurable camera capture and fixed virtual-camera output resolution.
- Gesture detection that can be toggled without stopping virtual-camera output.
- Resizable UI/preview, tray minimization, and streaming/recording-friendly operation.
- Custom gesture calibration, manual gesture priority, multi-hand support, and configurable reaction mapping/delay.
- Broad image format support, including WebP; preserve animated GIF timing.
- A separately engineered Android V1 after camera/inference compatibility is proven.
- Local-first camera processing, visible camera state, clear stop controls, and no raw-frame storage by default.

The current clean-room Beta is only the platform-neutral domain core and tests. It is **not yet a complete Windows app**, does not yet provide OBS output, and has no Android APK.

## Release channels

- **Beta:** active development and test candidates.
- **Stable:** only after explicit user approval of the exact Beta tag and completion of platform acceptance tests.
- **Legacy Stable:** one-time separate preservation build, not a Beta-to-Stable promotion.

See [release policy](docs/RELEASES.md), [current status](docs/STATUS.md), and [fresh audit](docs/FRESH_AUDIT.md).

## Repository documents

- [Architecture](docs/ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)
- [Status](docs/STATUS.md)
- [Fresh audit and failure analysis](docs/FRESH_AUDIT.md)
- [Project history](docs/PROJECT_HISTORY.md)
- [Research and clean-room boundaries](docs/RESEARCH.md)
- [Repository structure](docs/GESTUREVISION_STUDIO_STRUCTURE.md)
- [Release policy](docs/RELEASES.md)
- [Security and privacy](SECURITY.md)
- [Contributing](CONTRIBUTING.md)

## Safety and accuracy

This software processes camera imagery and may infer hand gestures. It is for personal, consent-based use only. No covert monitoring, identification, tracking, authentication, or safety-critical control. Camera processing should remain local by default, with a visible camera-active indicator and obvious stop control.

Gesture recognition is probabilistic. No numerical accuracy or error-rate claim will be made without a documented, representative held-out evaluation, per-class metrics, and false-activation measurements.

## Licensing

Original clean-room code and documentation are licensed under Apache License 2.0. Third-party dependencies, model weights, and datasets retain their own licenses and notices. Legacy source retains its separate original MIT license on `legacy-stable`.
