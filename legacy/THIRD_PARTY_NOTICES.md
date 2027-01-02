# Third-party notices — Legacy Stable

## Application source

The original It's Giving application source is retained under its original MIT license (`legacy/LICENSE`). That source license does not override licenses of third-party components bundled into the Windows executable.

## Components bundled in the Windows package

| Component | Version | License | Notes |
|---|---:|---|---|
| MediaPipe | 0.10.35 | Apache-2.0 | Task model weights are downloaded at first launch and are not bundled. |
| OpenCV contrib Python | 4.11.0.86 | Apache-2.0 | Includes upstream third-party notices. |
| NumPy | 1.26.4 | BSD | Numerical runtime. |
| protobuf | 5.29.6 | BSD-3-Clause | Serialization runtime. |
| Pillow | 13.1.0 | MIT-CMU | Image/GIF decoding and conversion. |
| pyvirtualcam | 0.15.0 | GPL-2.0 | Windows virtual-camera bridge; includes GPL-licensed native virtual-camera code. |
| pystray | 0.19.5 | LGPL-3.0 | Tray integration; unmodified Python source and LGPL notice are included in the onedir bundle and top-level license folder. |
| Matplotlib | 3.11.2 | PSF | Dependency runtime/resources. |
| PyInstaller | 6.22.3 | GPL-2.0 with bootloader exception | Build tool; its official exception permits generated bundles subject to dependency license compliance. |

The full installed dependency/version/license inventory is included as `THIRD_PARTY_DEPENDENCIES.md`; the exact installed environment is recorded in `PYTHON_DEPENDENCIES.txt`.

## GPL-2.0 corresponding source

The packaged executable includes `pyvirtualcam 0.15.0`, which is GPL-2.0. Its upstream maintainer explains that the package includes GPL code in its native Windows virtual-camera queue implementation. The binary package therefore includes:

- `THIRD_PARTY_LICENSES/pyvirtualcam-GPL-2.0.txt`
- `PYVIRTUALCAM-CORRESPONDING-SOURCE.zip`, cloned from upstream tag `v0.15.0` with submodules
- `PYVIRTUALCAM_SOURCE_COMMIT.txt`, recording the exact upstream commit
- `CORRESPONDING_SOURCE.zip`, containing this application's source, notices, dependency inventory, and the pyvirtualcam source archive

The legacy application source keeps its original MIT notice. The combined Windows distribution must also comply with the GPL-2.0 terms applicable to the bundled pyvirtualcam component. Do not redistribute the binary without the accompanying corresponding-source materials and license notices.

## LGPL-3.0 source

The package includes the unmodified pystray Python source files and its `COPYING.LGPL` notice. The standalone `THIRD_PARTY_LICENSES/pystray-LGPL-3.0.txt` copy is provided for convenience. Users modifying pystray should retain its license and make their modified library source available under its terms.

## Models and user media

The three MediaPipe `.task` model files are not bundled. `its_giving_v2.py` downloads them at runtime from Google-hosted MediaPipe model URLs. Model artifact licensing/terms are distinct from the MediaPipe Python package; verify the exact model cards and terms before separately redistributing downloaded weights.

No user reaction images or GIFs, personal calibration/custom-gesture data, local configuration, or local Python virtual environment are included. Some image/GIF resources from third-party runtime packages (for example, UI/library icons and sample resources) remain in the PyInstaller bundle; these are not user reaction assets.

## Upstream license references

- MediaPipe: https://github.com/google-ai-edge/mediapipe
- OpenCV: https://github.com/opencv/opencv
- NumPy: https://github.com/numpy/numpy
- protobuf: https://github.com/protocolbuffers/protobuf
- Pillow: https://github.com/python-pillow/Pillow
- pyvirtualcam v0.15.0: https://github.com/letmaik/pyvirtualcam/tree/v0.15.0
- pyvirtualcam license rationale: https://github.com/letmaik/pyvirtualcam/issues/4
- pystray: https://github.com/moses-palmer/pystray
- PyInstaller license exception: https://www.pyinstaller.org/en/stable/license.html
