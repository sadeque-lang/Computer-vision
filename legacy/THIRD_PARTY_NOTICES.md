# Third-party notices — Legacy Stable

The application uses third-party software installed from `requirements.txt`. These dependencies are not relicensed by the application's MIT license. Review the license text and notices distributed by each project/version before redistribution.

| Component | Project / license reference |
|---|---|
| MediaPipe | https://github.com/google-ai-edge/mediapipe — Apache-2.0 project licensing; check the exact installed distribution and bundled notices. |
| OpenCV contrib Python | https://github.com/opencv/opencv — Apache-2.0; contrib modules may have additional third-party notices. |
| NumPy | https://github.com/numpy/numpy — BSD 3-Clause. |
| protobuf | https://github.com/protocolbuffers/protobuf — BSD 3-Clause. |
| pyvirtualcam | https://github.com/letmaik/pyvirtualcam — MIT. |
| Pillow | https://github.com/python-pillow/Pillow — HPND. |
| pystray | https://github.com/moses-palmer/pystray — LGPL-3.0. |

The three MediaPipe `.task` model files are not bundled. `its_giving_v2.py` downloads them at runtime from Google-hosted MediaPipe model URLs. Model artifact licensing/terms are distinct from the MediaPipe Python package; verify the exact model cards and terms before separately redistributing downloaded weights.

No reaction images or GIFs are included in this release. “Absolute Cinema” is also excluded.
