# Third-party notices — Legacy Stable

The application installs third-party software from `requirements.txt`. The app's MIT license does not relicense these components. Review the exact installed versions and their own notices before redistribution.

| Component | Project / license reference |
|---|---|
| MediaPipe | https://github.com/google-ai-edge/mediapipe — Apache-2.0 project licensing; verify the exact distribution notices. |
| OpenCV contrib Python | https://github.com/opencv/opencv — Apache-2.0; contrib modules can include additional third-party notices. |
| NumPy | https://github.com/numpy/numpy — BSD 3-Clause. |
| protobuf | https://github.com/protocolbuffers/protobuf — BSD 3-Clause. |
| pyvirtualcam | https://github.com/letmaik/pyvirtualcam — MIT. |
| Pillow | https://github.com/python-pillow/Pillow — HPND. |
| pystray | https://github.com/moses-palmer/pystray — LGPL-3.0. |

The three MediaPipe `.task` model files are not bundled. The application downloads them from Google-hosted MediaPipe model URLs at runtime. Model artifact terms are separate from the MediaPipe Python package; verify the exact model cards/terms before redistributing downloaded weights.

No reaction images or GIFs are included. “Absolute Cinema” is excluded.
