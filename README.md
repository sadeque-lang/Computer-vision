# Computer Vision Lab

A clean-room, open-source workspace for computer-vision applications, reusable components, and platform builds.

## Primary product: It's Giving (reimplementation)

The first product is a customizable real-time camera and gesture-reaction application. We are rebuilding it independently from a written requirements specification. Existing uploaded applications and similar public projects are reference material only: their source code, models, calibration data, and media assets will not be copied into this implementation.

## End goal

Deliver a configurable application with:
- A Windows desktop build (`.exe`).
- An Android build (`.apk`) with a deliberately scoped, reliable V1 feature set.
- Custom gestures, calibration, reaction mapping, camera controls, and performance settings.
- Reproducible builds, automated tests, dependency notices, and documented privacy/security behavior.

A shared, platform-neutral domain model is preferred, not an assumption that desktop Python dependencies will run on Android. Windows and Android may use different application shells and inference adapters.

## Release channels

- **Beta:** active development and user testing. Beta version tags identify immutable test candidates, for example `v0.3.0-beta.1`.
- **Stable:** published only after the user explicitly confirms that the corresponding Beta candidate is usable. Stable tags are separate immutable version tags, for example `v0.3.0`.
- Stable receives only a reviewed, tested commit that has already passed the Beta acceptance gate. New work continues on Beta without changing an existing Stable tag.

See [release and CI policy](docs/RELEASES.md).

## GitHub Actions builds

Builds will run on GitHub-hosted Windows and Linux runners. No personal PC or self-hosted VM is required for compilation/package generation. Hardware-specific acceptance (camera, OBS, Android device behavior) still requires a real device before Stable promotion.

## Project documents

- [Roadmap](docs/ROADMAP.md)
- [Status](docs/STATUS.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Research references](docs/RESEARCH.md)
- [Release channels and CI](docs/RELEASES.md)
- [Security and privacy](SECURITY.md)
- [Contributing](CONTRIBUTING.md)

## Safety

This software processes camera imagery and may infer gestures. It is intended for personal, consent-based use. No covert monitoring, identification, tracking, authentication, or safety-critical control. Camera processing should be local by default, raw frames should not be stored by default, and the UI must provide a visible camera-active state and obvious stop control.

Gesture recognition is probabilistic. No accuracy percentage will be advertised without a documented, representative held-out evaluation.

## License

Original code and documentation created for this clean-room implementation are licensed under Apache License 2.0. Third-party dependencies and any separately licensed model/runtime assets retain their own licenses; their notices will be generated and shipped with releases. We will not import source, model weights, datasets, or image assets from the prior archives into this new implementation.
