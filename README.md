# GestureVision Studio

GestureVision Studio is a clean-room, open-source gesture-controlled camera and reaction-overlay application. Windows with OBS Virtual Camera is the first production target; Android is a separately engineered follow-on.

## Product tracks

- **Clean-room implementation:** active work on `beta`, governed by `main`, with original code licensed Apache-2.0.
- **It's Giving Legacy Stable:** one-time preservation/build track on `legacy-stable`, retaining its original MIT license and notices. It is not the clean-room product.

## Product goals

- Configurable Windows camera capture and fixed virtual-camera output resolution.
- Gesture detection toggle without stopping camera output.
- Resizable app/preview, tray minimization, and streaming/recording-friendly performance.
- Custom gesture calibration, manual gesture priority, multi-hand support, and configurable reaction mapping/delay.
- Broad image format support including WebP and preserved animated GIF timing.
- A separately scoped Android V1 after camera/inference compatibility is proven.
- Local-first camera processing, visible camera state, clear stop controls, and no raw-frame storage by default.

## Current implementation

The Beta branch currently contains a platform-neutral Python core only: hand/gesture data contracts, validated configuration, a temporal stability gate, and seven deterministic tests. It does not yet contain a Windows UI, webcam adapter, OBS virtual-camera adapter, reaction renderer, or Android client.

See [status](docs/STATUS.md), [roadmap](docs/ROADMAP.md), [architecture](docs/ARCHITECTURE.md), [release policy](docs/RELEASES.md), and [clean-room protocol](docs/CLEAN_ROOM.md).

## Safety and accuracy

Use only with informed consent. No covert monitoring, identification, tracking, authentication, or safety-critical control. Camera processing should be local by default, with a visible active indicator and obvious stop control.

No numerical accuracy or error-rate claim will be made without a documented representative held-out evaluation and false-activation measurements.

## License

New clean-room code and documentation are Apache-2.0. Third-party dependencies/models retain their own licenses and notices. The separate legacy branch retains its original MIT license.
