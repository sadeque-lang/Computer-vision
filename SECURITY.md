# Security, privacy, and responsible-use warning

## Personal-use scope

This project is intended for personal, consent-based use. It processes camera imagery and may infer hand poses or gestures. A camera feed can contain faces, surroundings, bystanders, screens, documents, and other sensitive information.

## Required user precautions

- Obtain informed consent from people who may be captured or analyzed.
- Do not use the software for covert monitoring, stalking, identification, or tracking.
- Do not use gesture recognition as authentication or access control.
- Do not connect gesture output to dangerous machinery, vehicles, weapons, or safety-critical systems.
- Keep camera processing local by default; any future network feature must be opt-in, documented, and disabled by default.
- Do not store raw frames or calibration recordings unless the user explicitly chooses to.
- Provide a clear camera-active indicator and an obvious stop control.
- Keep logs free of raw images, face data, and unnecessary personal information.
- Protect exported calibration samples and custom model files as potentially sensitive data.

## Technical limitations

Gesture recognition can be wrong. Performance changes with lighting, camera quality, occlusion, hand orientation, skin/background contrast, distance, motion blur, and device load. A confidence score is not a guarantee of correctness.

The project must not advertise a numerical accuracy rate until it has a documented test protocol, representative consent-based data, held-out evaluation samples, per-gesture metrics, and false-activation measurements.

## Threat model to maintain

- Accidental capture of bystanders or sensitive surroundings.
- Malicious or untrusted model/config/asset files.
- Dependency supply-chain compromise.
- Insecure update or release artifacts.
- Debug logs exposing local paths or private content.
- Gesture spoofing or accidental activation.
- Excessive permissions and unexpected network behavior.

## Reporting security issues

Until a private security contact is configured, do not publish sensitive exploit details in public issues. For ordinary bugs, use GitHub Issues. Before public releases, add a dedicated security reporting channel and a dependency vulnerability review process.

## Open-source warning

Open source does not guarantee that software is safe, accurate, private, or suitable for every environment. Users are responsible for reviewing permissions, source code, dependencies, model licenses, and local laws before use.
