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

## Project status

The repository was created as an empty repository and is being initialized. Previous work exists in separate uploaded project archives and earlier development branches; it will be imported deliberately after an inventory and license/dependency review.

See:
- [Project roadmap](docs/ROADMAP.md)
- [Completed work and baseline](docs/STATUS.md)
- [Architecture and implementation plan](docs/ARCHITECTURE.md)
- [Similar projects and technical research](docs/RESEARCH.md)
- [Security, privacy, and responsible-use warning](SECURITY.md)
- [Contribution and development workflow](CONTRIBUTING.md)

## Safety and personal-use notice

This software processes camera imagery and may react to gestures. It is intended for personal, consent-based use. Do not use it to monitor, identify, track, record, or infer information about people without their informed consent. Camera access, stored images, logs, custom gesture samples, and model files can expose sensitive information.

Gesture recognition is probabilistic and can fail. Do not rely on it for safety-critical control, access control, medical decisions, or other high-impact decisions. Users must review permissions, secure their devices and data, and understand the limitations before use.

Open source does not mean risk-free. See [SECURITY.md](SECURITY.md).

## License

A repository-wide license has not yet been selected. Existing third-party code, model weights, datasets, and assets must be checked individually before redistribution. Do not assume that all materials can be relicensed under one license.
