# Computer Vision Lab

A personal, open-source workspace for computer-vision applications, experiments, reusable components, and platform builds.

## Primary application: It's Giving

The first priority is **It's Giving**, a customizable real-time camera and gesture-reaction application. The existing Python/Windows application remains the reference implementation while we separate reusable computer-vision logic from platform-specific camera, UI, and packaging layers.

## End goal

Deliver a highly configurable application with:
- A Windows desktop build (`.exe`).
- An Android build (`.apk`) for features that can be supported reliably on Android.
- Custom gestures, calibration, image/reaction mapping, camera controls, and performance settings.
- Reproducible builds, tests, clear setup instructions, and a documented security/privacy model.

A shared Python core is the preferred starting point, not an assumption that every desktop dependency will run on Android. Platform-specific adapters may be required.

## Release channels

This project maintains two intentionally separate release tracks:

- **Stable** — reviewed, tested, versioned releases. Only approved code is published here.
- **Beta** — opt-in preview builds for testing newer features and fixes. Beta may contain regressions and must not be treated as production-ready.

GitHub Actions is the planned build and delivery system. Windows packaging runs on GitHub-hosted Windows runners; Android packaging runs on GitHub-hosted Linux runners. Build artifacts and release publication are automated. Local hardware testing remains necessary for camera, OBS, and device-specific acceptance.

See [release and CI policy](docs/RELEASES.md).

## Project status

The repository foundation and initial architecture/research documents are under review. The existing app source has not yet been imported into this repository; it will be imported after an inventory and license/dependency review.

See:
- [Project roadmap](docs/ROADMAP.md)
- [Completed work and baseline](docs/STATUS.md)
- [Architecture and implementation plan](docs/ARCHITECTURE.md)
- [Similar projects and technical research](docs/RESEARCH.md)
- [Release tracks and GitHub Actions](docs/RELEASES.md)
- [Security, privacy, and responsible-use warning](SECURITY.md)
- [Contribution and development workflow](CONTRIBUTING.md)

## Safety and personal-use notice

This software processes camera imagery and may react to gestures. It is intended for personal, consent-based use. Do not use it to monitor, identify, track, record, or infer information about people without their informed consent. Camera access, stored images, logs, custom gesture samples, and model files can expose sensitive information.

Gesture recognition is probabilistic and can fail. Do not rely on it for safety-critical control, access control, medical decisions, or other high-impact decisions. Users must review permissions, secure their devices and data, and understand the limitations before use.

Open source does not mean risk-free. See [SECURITY.md](SECURITY.md).

## License

The repository-level Apache License 2.0 applies to original project documentation and files that do not carry a more specific license notice. The imported It's Giving application source retains its existing MIT license and copyright attribution in its own directory. Third-party code, model weights, datasets, fonts, and assets retain their respective licenses; each must be reviewed individually before redistribution. See the third-party notices/provenance records before using bundled material.
