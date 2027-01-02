#!/usr/bin/env python3
"""
its_giving_v2.py — meme reactions on top of your face, live in Zoom / Meet.

Same as its_giving.py, but expression thresholds are measured in standard
deviations above your own resting face rather than against fixed constants.
Seven seconds of calibration; see README.md.

  python its_giving_v2.py --calibrate
  python its_giving_v2.py [--camera 1] [--no-vcam] [--size 640x480] [--no-flip]

Keys:  q quit   d toggle HUD   c recalibrate   1-9 0 - = [ ] force-show a pose
"""
import argparse
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import threading
import urllib.request
import math

import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python as mp_tasks
from mediapipe.tasks.python import vision

POSES = ["time_out", "heart", "cover_nose", "crashing_out", "dance", "nose_closed", "flirty", "hand_up",
         "tongue_out", "open_mouth", "disgusted", "suspicious", "spin"]
BUILTIN_POSES = tuple(POSES)
TEST_KEYS = "1234567890-=[]"
CONFIG_FILE = "config.json"
CONFIG = {}

FACE_SCALE = 2.0
HOLD_FRAMES = 10
ARM = {
    "spin": 15, "suspicious": 8, "dance": 6, "crashing_out": 4,
    "open_mouth": 4, "tongue_out": 5, "disgusted": 5,
}

Z = dict(
    jaw_open=6.0,
    scream_jaw=3.5,
    tongue_jaw=3.5,
    sneer=4.5,
    disgust=14.0,
    squint=4.0,
)
Z_CAP = 8.0
FLOOR = dict(
    jaw_open=0.30,
    scream_jaw=0.18,
    tongue_jaw=0.18,
    sneer=0.06,
    squint=0.18,
)
T = dict(
    tongue=0.5,
    head_turn=0.15,
    gesture=0.035,
)

CALIB_FILE = "calibration.json"
CALIB_SECONDS = 7.0
CALIB_WARMUP = 1.5
CALIB_MIN_SAMPLES = 30
SIGMA_FLOOR = 0.015
SIGMA_CEIL = 0.080
CALIB_VERSION = 1

GENERIC_SIGMA = 0.035
GENERIC_MEAN = {
    "jawOpen": 0.08, "eyeSquintLeft": 0.10, "eyeSquintRight": 0.10,
    "eyeBlinkLeft": 0.10, "eyeBlinkRight": 0.10, "noseSneerLeft": 0.03, "noseSneerRight": 0.03,
    "browDownLeft": 0.06, "browDownRight": 0.06, "mouthFrownLeft": 0.05, "mouthFrownRight": 0.05,
    "mouthUpperUpLeft": 0.05, "mouthUpperUpRight": 0.05,
}

INNER_LIPS = [78, 95, 88, 178, 87, 14, 317, 402, 318, 324, 308, 415, 310, 311, 312, 13, 82, 81, 80, 191]

MODELS = {
    "face_landmarker.task": "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task",
    "hand_landmarker.task": "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task",
    "pose_landmarker_lite.task": "https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task",
}
# In a PyInstaller onedir build, keep user-writable state beside the EXE,
# not inside the bundled _internal runtime directory.
if getattr(sys, "frozen", False):
    HERE = os.path.dirname(os.path.abspath(sys.executable))
else:
    HERE = os.path.dirname(os.path.abspath(__file__))


def ensure_models():
    mdir = os.path.join(HERE, "models")
    os.makedirs(mdir, exist_ok=True)
    paths = {}
    for name, url in MODELS.items():
        path = os.path.join(mdir, name)
        if not os.path.exists(path):
            print(f"Downloading {name} ...")
            urllib.request.urlretrieve(url, path)
        paths[name] = path
    return paths


def preflight(model_path):
    """Check source-mode interpreter startup; frozen bundles initialize detectors in-process."""
    if getattr(sys, "frozen", False):
        # In a PyInstaller build sys.executable is this application, not python.exe.
        # Spawning it with -c would relaunch the app and fail argument parsing.
        return
    code = (
        "import sys\n"
        "from mediapipe.tasks import python as t\n"
        "from mediapipe.tasks.python import vision\n"
        "vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(\n"
        "    base_options=t.BaseOptions(model_asset_path=sys.argv[1]),\n"
        "    running_mode=vision.RunningMode.VIDEO, num_faces=1,\n"
        "    output_face_blendshapes=True)).close()\n"
    )
    proc = subprocess.run([sys.executable, "-c", code, model_path], capture_output=True, text=True)
    if proc.returncode == 0:
        return
    err = (proc.stderr or "") + (proc.stdout or "")
    print(f"\nMediaPipe cannot start a detector here (python {platform.python_version()}, "
          f"mediapipe {getattr(mp, '__version__', '?')}, exit {proc.returncode}).\n")
    print("Check that you are using the project's virtual environment and that\n"
          "requirements.txt installed cleanly. On Windows, use 64-bit Python 3.12\n"
          "or newer and reinstall with: python -m pip install -r requirements.txt\n")
    if err:
        print(err[-2000:])
    sys.exit(1)


def build_detectors(model_paths):
    face = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
        base_options=mp_tasks.BaseOptions(model_asset_path=model_paths["face_landmarker.task"]),
        running_mode=vision.RunningMode.VIDEO, num_faces=1, output_face_blendshapes=True))
    hand = vision.HandLandmarker.create_from_options(vision.HandLandmarkerOptions(
        base_options=mp_tasks.BaseOptions(model_asset_path=model_paths["hand_landmarker.task"]),
        running_mode=vision.RunningMode.VIDEO, num_hands=2))
    pose = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(
        base_options=mp_tasks.BaseOptions(model_asset_path=model_paths["pose_landmarker_lite.task"]),
        running_mode=vision.RunningMode.VIDEO, num_poses=1))
    return face, hand, pose


class Clock:
    """Strictly increasing timestamps for the life of a detector, recalibrations included."""

    def __init__(self):
        self.t0, self.last = time.monotonic(), -1

    def next(self):
        self.last = max(int((time.monotonic() - self.t0) * 1000), self.last + 1)
        return self.last


class Baseline:
    """Your resting face: a mean and a wobble for every channel."""

    def __init__(self, mean=None, sigma=None, samples=0, made=None):
        self.mean = mean or {}
        self.sigma = sigma or {}
        self.samples = samples
        self.made = made
        self.generic = not self.mean

    def z(self, name, value):
        """How far above your neutral this channel is, in standard deviations."""
        if self.generic:
            return (value - GENERIC_MEAN.get(name, 0.02)) / GENERIC_SIGMA
        m = self.mean.get(name)
        if m is None:
            return (value - GENERIC_MEAN.get(name, 0.02)) / GENERIC_SIGMA
        return (value - m) / self.sigma.get(name, SIGMA_CEIL)

    @property
    def neutral_turn(self):
        return self.mean.get("turn_signed", 0.0) if not self.generic else 0.0

    def save(self, path):
        with open(path, "w") as fh:
            json.dump({"version": CALIB_VERSION, "made": self.made, "samples": self.samples,
                       "mean": self.mean, "sigma": self.sigma}, fh, indent=1, sort_keys=True)

    @staticmethod
    def load(path):
        try:
            with open(path) as fh:
                data = json.load(fh)
        except (OSError, ValueError):
            return Baseline()
        if data.get("version") != CALIB_VERSION or not data.get("mean"):
            return Baseline()
        return Baseline(data["mean"], data.get("sigma", {}), data.get("samples", 0), data.get("made"))


class Collector:
    """Running mean and standard deviation per channel, over the calibration window."""

    def __init__(self):
        self.n, self.s, self.ss = 0, {}, {}

    def add(self, face):
        self.n += 1
        for name, v in list(face.bs.items()) + [("turn_signed", face.turn_signed)]:
            self.s[name] = self.s.get(name, 0.0) + v
            self.ss[name] = self.ss.get(name, 0.0) + v * v

    def finish(self):
        mean, sigma = {}, {}
        for name, total in self.s.items():
            m = total / self.n
            var = max(self.ss[name] / self.n - m * m, 0.0)
            mean[name] = round(m, 5)
            sigma[name] = round(min(max(var ** 0.5, SIGMA_FLOOR), SIGMA_CEIL), 5)
        sigma["turn_signed"] = min(max(sigma.get("turn_signed", 0.02), 0.01), 0.10)
        return Baseline(mean, sigma, self.n, time.strftime("%Y-%m-%d %H:%M"))


def calibration_warnings(base):
    """Catch the two ways a calibration goes wrong: mid-expression, or fidgeting."""
    out = []
    if base.mean.get("jawOpen", 0) > 0.30:
        out.append("your mouth looks like it was open — don't talk during calibration")
    if max(base.mean.get("noseSneerLeft", 0), base.mean.get("noseSneerRight", 0)) > 0.15:
        out.append("your nose was scrunched — hold a bored face, not a reaction")
    if max(base.mean.get("browInnerUp", 0), base.mean.get("browOuterUpLeft", 0)) > 0.35:
        out.append("your eyebrows were up — relax them")
    pinned = sum(1 for k, v in base.sigma.items() if v >= SIGMA_CEIL)
    if pinned > 12:
        out.append("you moved a lot — sit still and try again for a tighter baseline")
    return out


def run_calibration(cap, face_det, clock, args, W, H, window):
    """Watch a bored face for CALIB_SECONDS and learn what its channels rest at."""
    print(f"\nCalibrating for {CALIB_SECONDS:.0f}s. Sit how you normally sit, look at the "
          "camera, hold a bored face.\nBlinking is fine. Don't talk, smile or raise your eyebrows.")
    col, start, seen_face = Collector(), time.monotonic(), 0
    while True:
        elapsed = time.monotonic() - start
        if elapsed > CALIB_SECONDS:
            break
        ok, frame = cap.read()
        if not ok:
            break
        if frame.shape[0] != H or frame.shape[1] != W:
            frame = cv2.resize(frame, (W, H))
        if not args.no_flip:
            frame = cv2.flip(frame, 1)
        mp_img = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        fr = face_det.detect_for_video(mp_img, clock.next())
        face = Face(fr.face_landmarks[0], fr.face_blendshapes[0] if fr.face_blendshapes else None, W, H) \
            if fr.face_landmarks else None
        if face is not None:
            seen_face += 1
            if elapsed > CALIB_WARMUP and face.bs:
                col.add(face)
        draw_calibration(frame, elapsed, col.n, face)
        cv2.imshow(window, frame)
        if (cv2.waitKey(1) & 0xFF) == ord("q"):
            print("Calibration cancelled.")
            return None

    if col.n < CALIB_MIN_SAMPLES:
        print(f"Calibration failed: only {col.n} usable frames"
              f"{' — your face was never detected' if not seen_face else ''}.\n"
              "  - light your face from the front, sit head-and-shoulders in frame, and try again")
        return None
    base = col.finish()
    print(f"Calibrated on {base.samples} frames. Your neutral face:")
    for name in ("jawOpen", "noseSneerLeft", "browDownLeft", "mouthFrownLeft", "eyeSquintLeft"):
        if name in base.mean:
            print(f"  {name:16s} {base.mean[name]:.3f} ± {base.sigma[name]:.3f}")
    for w in calibration_warnings(base):
        print(f"  ! {w}")
    return base


def draw_calibration(img, elapsed, samples, face):
    H, W = img.shape[:2]
    left = max(0.0, CALIB_SECONDS - elapsed)
    cv2.rectangle(img, (0, 0), (W, 96), (0, 0, 0), -1)
    cv2.putText(img, "CALIBRATING - hold a bored face", (16, 34), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (255, 255, 255), 2)
    cv2.putText(img, f"{left:0.1f}s   {samples} frames" + ("" if face is not None else "   NO FACE"),
                (16, 64), cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                (255, 255, 255) if face is not None else (0, 140, 255), 2)
    done = int(W * min(elapsed / CALIB_SECONDS, 1.0))
    cv2.rectangle(img, (0, 84), (done, 96), (0, 220, 0), -1)
    if face is not None:
        x0, y0, x1, y1 = face.box
        cv2.rectangle(img, (x0, y0), (x1, y1), (0, 220, 0), 1)


class Asset:
    """One reaction: a list of BGRA frames plus per-frame durations (ms) for GIFs."""

    def __init__(self, frames, durations):
        self.frames = frames
        self.durations = durations
        self.cum = np.cumsum(durations)
        self.total = int(self.cum[-1])
        h, w = frames[0].shape[:2]
        self.aspect = w / h
        self._cache = {}

    def frame_at(self, ms):
        if len(self.frames) == 1:
            return 0
        return int(np.searchsorted(self.cum, ms % self.total, side="right"))

    def scaled(self, idx, height):
        key = (idx, height)
        if key not in self._cache:
            if len(self._cache) > 24:
                self._cache.clear()
            w = max(1, int(round(height * self.aspect)))
            self._cache[key] = cv2.resize(self.frames[idx], (w, height), interpolation=cv2.INTER_AREA)
        return self._cache[key]


def to_bgra(img):
    if img.ndim == 2:
        return cv2.cvtColor(img, cv2.COLOR_GRAY2BGRA)
    if img.shape[2] == 3:
        return cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    return img


def placeholder(label):
    img = np.zeros((300, 300, 4), np.uint8)
    cv2.circle(img, (150, 150), 140, (0, 0, 255, 220), -1)
    cv2.putText(img, label, (12, 160), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255, 255), 2)
    return Asset([img], [100])


def supported_image_extensions():
    """Return formats the installed Pillow build can actually decode."""
    try:
        from PIL import Image
        return {ext.lower() for ext in Image.registered_extensions().keys()}
    except Exception:
        return {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".tif", ".tiff"}


def load_image_frames(path, max_frames=300, max_dimension=1600):
    """Decode static or animated Pillow-supported formats into cached BGRA frames."""
    from PIL import Image
    frames, durations = [], []
    with Image.open(path) as im:
        count = max(1, int(getattr(im, "n_frames", 1)))
        # Keep the decoded animation under roughly 60 million source pixels.
        max_dimension = min(max_dimension, max(128, int(math.sqrt(60_000_000 / count))))
        stride = max(1, int(math.ceil(count / max_frames)))
        pending_duration = 0
        for i in range(count):
            im.seek(i)
            pending_duration += max(20, int(im.info.get("duration", 100) or 100))
            if i % stride != 0 and i != count - 1:
                continue
            frame = im.convert("RGBA")
            frame.thumbnail((max_dimension, max_dimension), Image.Resampling.LANCZOS)
            frames.append(cv2.cvtColor(np.asarray(frame), cv2.COLOR_RGBA2BGRA))
            durations.append(max(20, pending_duration))
            pending_duration = 0
    return frames, durations


def optimize_asset_to_webp(source, target_dir, key):
    """Compress static imports to WebP; keep animations in their source format.

    Some Pillow builds do not expose WebP frame timing consistently. Keeping
    animated originals avoids silently changing GIF/WebP animation speed.
    """
    from PIL import Image
    os.makedirs(target_dir, exist_ok=True)
    with Image.open(source) as im:
        count = max(1, int(getattr(im, "n_frames", 1)))
        if count > 1:
            ext = os.path.splitext(source)[1].lower()
            fallback = os.path.join(target_dir, key + ext)
            shutil.copy2(source, fallback)
            return fallback
        frame = im.convert("RGBA" if ("A" in im.getbands() or "transparency" in im.info) else "RGB")
        frame.thumbnail((2400, 2400), Image.Resampling.LANCZOS)
    target = os.path.join(target_dir, key + ".webp")
    try:
        frame.save(target, format="WEBP", quality=84, method=6, lossless=(frame.mode == "RGBA"))
        return target
    except Exception:
        try:
            if os.path.exists(target):
                os.remove(target)
        except OSError:
            pass
        ext = os.path.splitext(source)[1].lower()
        fallback = os.path.join(target_dir, key + ext)
        shutil.copy2(source, fallback)
        return fallback


def find_asset_file(pose, configured_path=None):
    if configured_path:
        path = os.path.abspath(os.path.join(HERE, configured_path))
        return path if os.path.isfile(path) else None
    adir = os.path.join(HERE, "assets")
    if not os.path.isdir(adir):
        return None
    exts = supported_image_extensions()
    for fn in sorted(os.listdir(adir)):
        stem, ext = os.path.splitext(fn)
        if ext.lower() in exts and (stem == pose or stem.endswith("_" + pose)):
            return os.path.join(adir, fn)
    return None


def load_asset(pose, configured_path=None):
    path = find_asset_file(pose, configured_path)
    if path is None:
        print(f"  {pose:16s} missing -> placeholder")
        return placeholder(pose)
    try:
        frames, durations = load_image_frames(path)
    except Exception as exc:
        print(f"  {pose:16s} could not read {os.path.basename(path)} ({exc}) -> placeholder")
        return placeholder(pose)
    if not frames:
        print(f"  {pose:16s} could not read {os.path.basename(path)} -> placeholder")
        return placeholder(pose)
    print(f"  {pose:16s} {os.path.basename(path)}  ({len(frames)} frame{'s' if len(frames) > 1 else ''})")
    return Asset(frames, durations)

def overlay(frame, sprite, x, y):
    """Alpha-composite BGRA sprite onto BGR frame at top-left (x, y), clipped to the frame."""
    H, W = frame.shape[:2]
    h, w = sprite.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x0 >= x1 or y0 >= y1:
        return frame
    s = sprite[y0 - y:y1 - y, x0 - x:x1 - x]
    a = s[:, :, 3:4].astype(np.float32) / 255.0
    roi = frame[y0:y1, x0:x1].astype(np.float32)
    frame[y0:y1, x0:x1] = (a * s[:, :, :3] + (1 - a) * roi).astype(np.uint8)
    return frame


def dist(a, b):
    return float(np.hypot(a[0] - b[0], a[1] - b[1]))


class Face:
    def __init__(self, lms, blendshapes, W, H):
        p = np.array([[l.x * W, l.y * H] for l in lms], np.float32)
        self.pts = p
        x0, y0 = p.min(0)
        x1, y1 = p.max(0)
        self.box = (int(x0), int(y0), int(x1), int(y1))
        self.w, self.h = float(x1 - x0), float(y1 - y0)
        self.center = ((x0 + x1) / 2, (y0 + y1) / 2)
        self.nose, self.chin, self.top = p[1], p[152], p[10]
        self.mouth = (p[13] + p[14]) / 2
        self.eye_y = float((p[33][1] + p[263][1]) / 2)
        cl, cr = p[234], p[454]
        self.turn_signed = float((self.nose[0] - cl[0]) / max(cr[0] - cl[0], 1e-3) - 0.5)
        self.bs = {c.category_name: c.score for c in (blendshapes or [])}

    def b(self, name):
        return self.bs.get(name, 0.0)


class Hand:
    def __init__(self, lms, W, H):
        p = np.array([[l.x * W, l.y * H] for l in lms], np.float32)
        self.palm = p[[0, 5, 9, 13, 17]].mean(0)
        self.thumb, self.index, self.middle = p[4], p[8], p[12]
        d = p[9] - p[0]
        self.horizontal = abs(d[0]) > 1.5 * abs(d[1])
        self.vertical = abs(d[1]) > 1.5 * abs(d[0])
        ext = [dist(p[0], p[t]) > 1.2 * dist(p[0], p[t - 2]) for t in (8, 12, 16, 20)]
        self.open = sum(ext) >= 3


class Body:
    """Upper-body pose: shoulders 11/12, elbows 13/14, wrists 15/16."""

    def __init__(self, lms, W, H):
        p = np.array([[l.x * W, l.y * H] for l in lms], np.float32)
        self.shoulders, self.elbows, self.wrists = p[[11, 12]], p[[13, 14]], p[[15, 16]]
        vis = [getattr(lms[i], "visibility", 1.0) for i in (11, 12, 13, 14)]
        self.seen = min(vis) > 0.5
        shoulder_y = float(self.shoulders[:, 1].mean())
        self.elbows_up = self.seen and bool((self.elbows[:, 1] < shoulder_y).all())


def tongue_score(frame, face, hands, jaw_ready):
    """Fraction of the mouth opening that reads pink: saturated and lit, unlike teeth or throat."""
    if not jaw_ready:
        return 0.0
    if any(dist(h.palm, face.mouth) < 0.7 * face.w for h in hands):
        return 0.0
    poly = face.pts[INNER_LIPS].astype(np.int32)
    x0, y0 = poly.min(0)
    x1, y1 = poly.max(0)
    if x1 - x0 < 8 or y1 - y0 < 8:
        return 0.0
    x0, y0 = max(x0, 0), max(y0, 0)
    roi = frame[y0:y1 + 1, x0:x1 + 1]
    if roi.size == 0:
        return 0.0
    mask = np.zeros(roi.shape[:2], np.uint8)
    cv2.fillPoly(mask, [poly - [x0, y0]], 255)
    k = max(3, int(0.15 * (y1 - y0)))
    mask = cv2.erode(mask, np.ones((k, k), np.uint8))
    n = int(np.count_nonzero(mask))
    if n < 40:
        return 0.0
    h, s, v = cv2.split(cv2.cvtColor(roi, cv2.COLOR_BGR2HSV))
    pink = ((h < 12) | (h > 160)) & (s > 70) & (v > 110)
    return float(np.count_nonzero(pink & (mask > 0)) / n)


class Motion:
    """Smoothed hand speed across frames, in face-widths per frame."""

    def __init__(self):
        self.prev, self.energy, self.fw = [], 0.0, 200.0

    def update(self, hands, face):
        if face is not None:
            self.fw = max(face.w, 1.0)
        cur = [h.palm for h in hands]
        speed = 0.0
        if cur and self.prev:
            moved = [min(dist(c, p) for p in self.prev) for c in cur]
            moved = [m for m in moved if m < self.fw]
            if moved:
                speed = max(moved) / self.fw
        self.energy = 0.8 * self.energy + 0.2 * speed
        self.prev = cur
        return self.energy


def measure(face, base):
    """Every expression channel, raw and in sigma above your own neutral."""
    zpair = lambda n: (base.z(n + "Left", face.b(n + "Left")) + base.z(n + "Right", face.b(n + "Right"))) / 2
    pair = lambda n: (face.b(n + "Left") + face.b(n + "Right")) / 2
    m = {
        "jaw": face.b("jawOpen"), "z_jaw": base.z("jawOpen", face.b("jawOpen")),
        "sneer": pair("noseSneer"), "z_sneer": zpair("noseSneer"),
        "z_brow": zpair("browDown"), "z_frown": zpair("mouthFrown"), "z_lip": zpair("mouthUpperUp"),
        "squint": max(pair("eyeSquint"), pair("eyeBlink")),
        "z_squint": max(zpair("eyeSquint"), zpair("eyeBlink")),
        "turn": abs(face.turn_signed - base.neutral_turn),
    }
    cap = lambda v: min(v, Z_CAP)
    m["z_disgust"] = 2 * cap(m["z_sneer"]) + cap(m["z_brow"]) + cap(m["z_frown"]) + cap(m["z_lip"])
    return m


def over(key, m, zkey, rawkey):
    """Sigma above your neutral AND a raw floor, so a tiny sigma can't become a hair trigger."""
    return m[zkey] >= Z[key] and m[rawkey] >= FLOOR[key]


def decide(face, hands, body, tongue, gesture, m, priorities=None):
    """Return (pose or None, debug dict)."""
    d = {"hands": len(hands)}
    if face is None:
        gone = not hands and (body is None or not body.seen)
        return ("spin" if gone else None), d

    priorities = priorities or {}
    candidates = []
    fw = face.w
    near = lambda a, b, k: dist(a, b) < k * fw
    elbows_up = bool(body and body.elbows_up)
    d.update(m, gesture=gesture, tongue=tongue, elbows_up=elbows_up)
    screaming = over("scream_jaw", m, "z_jaw", "jaw")

    if len(hands) >= 2:
        a, b = hands[0], hands[1]
        for top, under in ((a, b), (b, a)):
            if top.horizontal and under.vertical and top.palm[1] < under.palm[1] \
                    and near(under.middle, top.palm, 0.6):
                candidates.append("time_out")
        if near(a.index, b.index, 0.3) and near(a.thumb, b.thumb, 0.3) \
                and (a.index[1] + b.index[1]) < (a.thumb[1] + b.thumb[1]):
            candidates.append("heart")
        if near(a.palm, face.mouth, 0.6) and near(b.palm, face.mouth, 0.6):
            candidates.append("cover_nose")
        on_head = lambda h: (h.palm[1] < face.eye_y and abs(h.palm[0] - face.nose[0]) < 1.1 * fw
                             and h.palm[1] > face.top[1] - 0.8 * face.h)
        if on_head(a) and on_head(b) and screaming:
            candidates.append("crashing_out")

    near_head = lambda h: abs(h.palm[0] - face.nose[0]) < 1.3 * fw and h.palm[1] < face.eye_y + 0.3 * face.h
    if elbows_up and all(near_head(h) for h in hands):
        candidates.append("crashing_out" if screaming else "dance")

    for h in hands:
        if near(h.thumb, face.nose, 0.35) and near(h.index, face.nose, 0.35) and near(h.thumb, h.index, 0.3):
            candidates.append("nose_closed")
        if near(h.index, face.mouth, 0.22) and not near(h.palm, face.mouth, 0.3):
            candidates.append("flirty")
        if h.open and h.palm[1] < face.nose[1] and abs(h.palm[0] - face.nose[0]) > 0.8 * fw:
            candidates.append("hand_up")

    if tongue > T["tongue"]:
        candidates.append("tongue_out")
    if over("jaw_open", m, "z_jaw", "jaw"):
        candidates.append("open_mouth")
    if over("sneer", m, "z_sneer", "sneer") or m["z_disgust"] >= Z["disgust"]:
        candidates.append("disgusted")
    if m["turn"] > T["head_turn"] and over("squint", m, "z_squint", "squint"):
        candidates.append("suspicious")
    if candidates:
        # Stable tie-break: preserve the original detector order unless a user raises priority.
        return max(candidates, key=lambda pose: int(priorities.get(pose, 50))), d
    return None, d


def draw_hud(img, shown, raw, d, face, hands, body, base):
    if face:
        x0, y0, x1, y1 = face.box
        cv2.rectangle(img, (x0, y0), (x1, y1), (0, 255, 0), 1)
    for h in hands:
        cv2.circle(img, (int(h.palm[0]), int(h.palm[1])), 6, (0, 200, 255), -1)
    if body and body.seen:
        for pt in np.vstack([body.shoulders, body.elbows]):
            cv2.circle(img, (int(pt[0]), int(pt[1])), 6, (255, 120, 0), -1)
    g = d.get
    lines = [
        (f"showing: {shown or '-'}   raw: {raw or '-'}   hands: {g('hands', 0)}"
         f"   elbows up: {'Y' if g('elbows_up') else 'n'}", (0, 255, 0)),
        (f"jaw {g('jaw', 0):.2f} = {g('z_jaw', 0):+.1f}s/{Z['jaw_open']:.0f}   "
         f"squint {g('squint', 0):.2f} = {g('z_squint', 0):+.1f}s/{Z['squint']:.0f}   "
         f"tongue {g('tongue', 0):.2f}   turn {g('turn', 0):.2f}   gesture {g('gesture', 0):.3f}", (0, 255, 0)),
        (f"disgust {g('z_disgust', 0):+.1f}s/{Z['disgust']:.0f} = 2x sneer {g('z_sneer', 0):+.1f} "
         f"+ brow {g('z_brow', 0):+.1f} + frown {g('z_frown', 0):+.1f} + lip {g('z_lip', 0):+.1f}", (0, 255, 0)),
        (("NOT CALIBRATED - generic baseline, everything is harder to trigger. press 'c'"
          if base.generic else
          f"calibrated {base.made} on {base.samples} frames   (s = sigma above your neutral)"),
         (0, 140, 255) if base.generic else (200, 200, 200)),
        ("keys: q quit  d hud  g detection  h hide  c recalibrate", (0, 255, 0)),
    ]
    for i, (t, colour) in enumerate(lines):
        y = 24 + 22 * i
        cv2.putText(img, t, (10, y), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 3)
        cv2.putText(img, t, (10, y), cv2.FONT_HERSHEY_SIMPLEX, 0.55, colour, 1)


CUSTOM_GESTURES_FILE = "custom_gestures.json"


def custom_feature(hand_landmarks, pose_landmarks, face_blendshapes, W, H):
    """Fixed-size feature vector: normalized hand shapes/positions, body pose, face blendshapes."""
    hand_values = []
    hands = list(hand_landmarks or [])[:2]
    # Sort hands left-to-right so the feature layout is stable across detections.
    hands.sort(key=lambda h: float(np.mean([lm.x for lm in h])))
    for slot in range(2):
        if slot < len(hands):
            lm = hands[slot]
            pts = np.array([[v.x, v.y, v.z] for v in lm], dtype=np.float32)
            wrist = pts[0].copy()
            scale = max(float(np.linalg.norm(pts[9, :2] - pts[0, :2])), 0.035)
            local = (pts - wrist) / scale
            hand_values.extend(local.reshape(-1).tolist())
            if pose_landmarks:
                pose_pts = np.array([[v.x, v.y, v.z] for v in pose_landmarks[0]], dtype=np.float32)
                shoulder_center = (pose_pts[11, :2] + pose_pts[12, :2]) / 2
                shoulder_scale = max(float(np.linalg.norm(pose_pts[11, :2] - pose_pts[12, :2])), 0.05)
                wrist_position = (wrist[:2] - shoulder_center) / shoulder_scale
            else:
                wrist_position = (wrist[:2] - np.array([0.5, 0.5], dtype=np.float32)) / 0.35
            hand_values.extend(wrist_position.astype(float).tolist())
        else:
            hand_values.extend([0.0] * (21 * 3 + 2))
    has_pose = bool(pose_landmarks)
    pose_values = []
    if has_pose:
        pts = np.array([[v.x, v.y, v.z] for v in pose_landmarks[0]], dtype=np.float32)
        center = (pts[11, :2] + pts[12, :2]) / 2
        scale = max(float(np.linalg.norm(pts[11, :2] - pts[12, :2])), 0.05)
        normalized = pts.copy()
        normalized[:, :2] = (pts[:, :2] - center) / scale
        normalized[:, 2] = (pts[:, 2] - pts[11, 2]) / scale
        pose_values = normalized.reshape(-1).tolist()
    else:
        pose_values = [0.0] * (33 * 3)
    bs = list(face_blendshapes or [])
    face_map = {c.category_name: float(c.score) for c in bs}
    # Stable alphabetical order avoids dependence on task output ordering.
    face_values = [face_map[k] for k in sorted(face_map)]
    face_values = (face_values + [0.0] * 52)[:52]
    has_hands = len(hands) > 0
    has_face = bool(face_blendshapes)
    return hand_values + pose_values + face_values, {"hands": has_hands, "pose": has_pose, "face": has_face}


def custom_gesture_distance(current, template, modalities):
    """Weighted mean absolute distance over modalities captured during setup."""
    weights = []
    # 2 hand blocks of 65 values, body pose 99 values, face blendshapes 52 values.
    if modalities.get("hands"):
        weights.extend([1.0] * 130)
    else:
        weights.extend([0.0] * 130)
    if modalities.get("pose"):
        weights.extend([0.55] * 99)
    else:
        weights.extend([0.0] * 99)
    if modalities.get("face"):
        weights.extend([0.7] * 52)
    else:
        weights.extend([0.0] * 52)
    # If a modality used for calibration is absent now, don't match this frame.
    if modalities.get("hands") and not current[1].get("hands"):
        return 999.0
    if modalities.get("pose") and not current[1].get("pose"):
        return 999.0
    if modalities.get("face") and not current[1].get("face"):
        return 999.0
    a = np.asarray(current[0], dtype=np.float32)
    b = np.asarray(template, dtype=np.float32)
    w = np.asarray(weights, dtype=np.float32)
    active = w > 0
    if not np.any(active):
        return 999.0
    return float(np.mean(np.abs(a[active] - b[active]) * w[active]))


def load_custom_gestures():
    path = os.path.join(HERE, CUSTOM_GESTURES_FILE)
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return [g for g in data if g.get("key") and g.get("template") and g.get("asset")]
    except (OSError, ValueError, TypeError):
        return []


def save_custom_gestures(gestures):
    path = os.path.join(HERE, CUSTOM_GESTURES_FILE)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(gestures, f, indent=2, ensure_ascii=False)


def record_custom_gesture(cfg, key, display_name, asset_relative):
    """Record a 3-second live template using the same camera and MediaPipe tasks as runtime."""
    model_paths = ensure_models()
    cam_cfg = cfg["camera"]
    idx, width, height = int(cam_cfg.get("index", 0)), int(cam_cfg.get("width", 1280)), int(cam_cfg.get("height", 720))
    if os.name == "nt":
        backend = str(cam_cfg.get("backend", "auto")).lower()
        cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW if backend in ("auto", "dshow") else cv2.CAP_MSMF if backend == "msmf" else 0)
        if not cap.isOpened() and backend == "auto":
            cap.release(); cap = cv2.VideoCapture(idx, cv2.CAP_MSMF)
    else:
        cap = cv2.VideoCapture(idx)
    if not cap.isOpened():
        raise RuntimeError(f"Could not open camera {idx}. Close other camera apps and try again.")
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width); cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    face_det = hand_det = pose_det = None
    window = "Add gesture — hold your gesture in view"
    samples, sample_modalities, modality_counts = [], [], {"hands": 0, "pose": 0, "face": 0}
    clock = Clock()
    start = time.monotonic()
    try:
        face_det, hand_det, pose_det = build_detectors(model_paths)
        cv2.namedWindow(window, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(window, min(width, 960), min(height, 600))
        while time.monotonic() - start < 3.5:
            ok, frame = cap.read()
            if not ok:
                continue
            if frame.shape[:2] != (height, width): frame = cv2.resize(frame, (width, height))
            if bool(cam_cfg.get("mirror", True)): frame = cv2.flip(frame, 1)
            mp_img = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            ts = clock.next()
            fr = face_det.detect_for_video(mp_img, ts)
            hr = hand_det.detect_for_video(mp_img, ts)
            pr = pose_det.detect_for_video(mp_img, ts)
            blend = fr.face_blendshapes[0] if fr.face_blendshapes else None
            vector, mods = custom_feature(hr.hand_landmarks, pr.pose_landmarks, blend, width, height)
            elapsed = time.monotonic() - start
            if elapsed > 0.5 and (mods["hands"] or mods["pose"] or mods["face"]):
                samples.append(vector)
                sample_modalities.append(dict(mods))
                for name, active in mods.items():
                    if active: modality_counts[name] += 1
            label = "Hold the gesture steadily — recording..." if elapsed > 0.5 else "Get ready — show the gesture to the camera"
            cv2.rectangle(frame, (0, 0), (width, 64), (30, 30, 30), -1)
            cv2.putText(frame, label, (16, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2, cv2.LINE_AA)
            cv2.putText(frame, f"{max(0, 3.5-elapsed):.1f}s remaining | samples: {len(samples)}", (16, 52), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (180,230,190), 1, cv2.LINE_AA)
            cv2.imshow(window, frame)
            if (cv2.waitKey(1) & 0xFF) == ord("q"):
                break
        if len(samples) < 10:
            raise RuntimeError("Not enough tracking samples were captured. Keep your gesture clearly visible and try again.")
        # Use the modalities present in enough frames and several temporal prototypes
        # so matching does not hinge on one median frame.
        modalities = {k: (v >= max(5, len(samples) // 4)) for k, v in modality_counts.items()}
        if not any(modalities.values()):
            raise RuntimeError("No usable gesture landmarks were detected. Try again with better lighting.")
        usable = [v for v, m in zip(samples, sample_modalities)
                  if all(not active or m.get(name, False) for name, active in modalities.items())]
        if len(usable) < 5:
            usable = samples
        sample_array = np.asarray(usable, dtype=np.float32)
        template = np.median(sample_array, axis=0).tolist()
        chunks = [chunk for chunk in np.array_split(sample_array, min(5, len(sample_array))) if len(chunk)]
        templates = [np.median(chunk, axis=0).astype(float).tolist() for chunk in chunks]
        within_distances = []
        for vec in usable:
            d = min(custom_gesture_distance((vec, modalities), t, modalities) for t in templates)
            if np.isfinite(d) and d < 999:
                within_distances.append(d)
        spread = float(np.percentile(within_distances, 95)) if within_distances else 0.04
        threshold = float(np.clip(spread * 2.2 + 0.035, 0.12, 0.30))
        return {"key": key, "name": display_name, "asset": asset_relative, "template": template,
                "templates": templates, "modalities": modalities, "threshold": threshold,
                "sample_count": len(samples), "calibration_spread": spread}
    finally:
        cap.release()
        for detector in (face_det, hand_det, pose_det):
            if detector:
                detector.close()
        try:
            cv2.destroyWindow(window)
        except cv2.error:
            pass


DEFAULT_CONFIG = {
    "camera": {"index": 0, "width": 1280, "height": 720, "fps": 30, "backend": "auto", "mirror": True},
    "virtual_camera": {"enabled": True, "fps": 30, "device": "OBS Virtual Camera"},
    "preview": {"show_hud": True, "window_title": "its giving - OBS Virtual Camera", "resizable": True, "start_hidden": False},
    "runtime": {"gesture_detection_enabled": True, "tray_enabled": True},
    "gesture_priorities": {"time_out": 50, "heart": 50, "cover_nose": 50, "crashing_out": 50, "dance": 50, "nose_closed": 50, "flirty": 50, "hand_up": 50, "tongue_out": 50, "open_mouth": 50, "disgusted": 50, "suspicious": 50, "spin": 50},
    "tracking": {"face_scale": 2.0, "hold_frames": 10, "force_test_seconds": 2.0,
                 "reaction_delay_ms": 250, "inference_width": 640,
                 "center_smoothing": 0.30, "height_smoothing": 0.30,
                 "max_overlay_height_fraction": 0.98, "max_overlay_width_fraction": 0.98,
                 "overlay_center_y_offset": -0.05},
    "pose_arm_frames": {"spin": 15, "suspicious": 8, "dance": 6,
                         "crashing_out": 4, "open_mouth": 4, "tongue_out": 5, "disgusted": 5},
    "thresholds_z": {"jaw_open": 6.0, "scream_jaw": 3.5, "tongue_jaw": 3.5, "sneer": 4.5,
                      "disgust": 14.0, "squint": 4.0},
    "threshold_floors": {"jaw_open": 0.30, "scream_jaw": 0.18, "tongue_jaw": 0.18,
                          "sneer": 0.06, "squint": 0.18},
    "thresholds": {"tongue": 0.5, "head_turn": 0.15, "gesture": 0.035},
    "calibration": {"file": "calibration.json", "seconds": 7.0, "warmup_seconds": 1.5,
                    "min_samples": 30, "sigma_floor": 0.015, "sigma_ceiling": 0.080,
                    "generic_sigma": 0.035},
    "assets": {
        "time_out": "assets/time_out.webp", "heart": "assets/heart.webp",
        "cover_nose": "assets/cover_nose.webp", "crashing_out": "assets/crashing_out.webp",
        "dance": "assets/dance.webp", "nose_closed": "assets/nose_closed.gif",
        "flirty": "assets/flirty.webp", "hand_up": "assets/hand_up.webp",
        "tongue_out": "assets/tongue_out.webp", "open_mouth": "assets/open_mouth.webp",
        "disgusted": "assets/disgusted.webp",
        "suspicious": "assets/suspicious.webp", "spin": "assets/spin.gif"
    }
}


def merge_config(default, user):
    """Recursive dict merge: missing config values retain safe defaults."""
    result = dict(default)
    for key, value in (user or {}).items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = merge_config(result[key], value)
        else:
            result[key] = value
    return result


def load_config(path):
    if not os.path.isfile(path):
        import copy
        cfg = copy.deepcopy(DEFAULT_CONFIG)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
        print(f"Created default config: {path}")
        return cfg
    try:
        with open(path, "r", encoding="utf-8") as f:
            user_cfg = json.load(f)
        if not isinstance(user_cfg, dict):
            raise ValueError("The top-level config value must be a JSON object.")
    except (OSError, ValueError) as exc:
        print(f"Warning: could not read config.json ({exc}); using safe defaults.")
        try:
            backup = path + ".invalid"
            if os.path.isfile(path) and not os.path.exists(backup):
                shutil.copy2(path, backup)
        except OSError:
            pass
        import copy
        cfg = copy.deepcopy(DEFAULT_CONFIG)
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(cfg, f, indent=2)
        except OSError:
            pass
        return cfg
    cfg = merge_config(DEFAULT_CONFIG, user_cfg)
    import copy
    for section, defaults in DEFAULT_CONFIG.items():
        if not isinstance(cfg.get(section), dict):
            cfg[section] = copy.deepcopy(defaults)
    cfg["assets"] = {k: v for k, v in cfg["assets"].items()
                     if isinstance(k, str) and (isinstance(v, str) or v is None)}
    # Keep legacy configs compatible, but remove this reaction from the default system.
    cfg.get("assets", {}).pop("talking_to_wall", None)
    cfg.get("pose_arm_frames", {}).pop("talking_to_wall", None)
    for key in BUILTIN_POSES:
        if key in ("nose_closed", "spin"):
            continue  # Keep GIF animations because they preserve frame timing across Pillow builds.
        legacy_path = f"assets/{key}.jpeg"
        webp_path = f"assets/{key}.webp"
        if cfg.get("assets", {}).get(key) == legacy_path and os.path.isfile(os.path.join(HERE, webp_path)):
            cfg["assets"][key] = webp_path
    priorities = {**DEFAULT_CONFIG["gesture_priorities"], **cfg.get("gesture_priorities", {})}
    clean_priorities = {}
    for key, value in priorities.items():
        try:
            clean_priorities[str(key)] = max(0, min(100, int(value)))
        except (ValueError, TypeError):
            clean_priorities[str(key)] = 50
    clean_priorities.pop("talking_to_wall", None)
    cfg["gesture_priorities"] = clean_priorities
    return cfg


def apply_config(cfg):
    """Apply editable tuning values to the existing reaction detector."""
    global FACE_SCALE, HOLD_FRAMES, ARM, Z, FLOOR, T, CALIB_FILE
    global CALIB_SECONDS, CALIB_WARMUP, CALIB_MIN_SAMPLES, SIGMA_FLOOR, SIGMA_CEIL, GENERIC_SIGMA
    global POSES, TEST_KEYS
    FACE_SCALE = float(cfg["tracking"]["face_scale"])
    HOLD_FRAMES = int(cfg["tracking"]["hold_frames"])
    ARM = {**ARM, **{k: int(v) for k, v in cfg["pose_arm_frames"].items()}}
    Z.update({k: float(v) for k, v in cfg["thresholds_z"].items()})
    FLOOR.update({k: float(v) for k, v in cfg["threshold_floors"].items()})
    T.update({k: float(v) for k, v in cfg["thresholds"].items()})
    c = cfg["calibration"]
    CALIB_FILE = c["file"]
    CALIB_SECONDS = float(c["seconds"])
    CALIB_WARMUP = float(c["warmup_seconds"])
    CALIB_MIN_SAMPLES = int(c["min_samples"])
    SIGMA_FLOOR = float(c["sigma_floor"])
    SIGMA_CEIL = float(c["sigma_ceiling"])
    GENERIC_SIGMA = float(c["generic_sigma"])
    # Asset keys can be reordered/limited in config; only detector-supported pose names trigger automatically.
    custom_keys = [name for name in cfg.get("assets", {}) if name not in BUILTIN_POSES and name != "talking_to_wall"]
    POSES = list(BUILTIN_POSES) + custom_keys
    TEST_KEYS = "1234567890-=[]"



def show_config_window(cfg, config_path):
    """Built-in Tk settings screen. Returns edited config, or None if cancelled."""
    import copy
    import tkinter as tk
    from tkinter import ttk, filedialog, messagebox

    edited = copy.deepcopy(cfg)
    root = tk.Tk()
    root.title("it's giving | Settings")
    root.geometry("760x680")
    root.minsize(640, 540)
    # Restore the original, native Windows ttk appearance instead of the newer dark Studio skin.
    style = ttk.Style(root)
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)

    outer = ttk.Frame(root, padding=22)
    outer.grid(row=0, column=0, sticky="nsew")
    outer.columnconfigure(0, weight=1)
    outer.rowconfigure(1, weight=1)
    header = ttk.Frame(outer)
    header.grid(row=0, column=0, sticky="ew", pady=(0, 16))
    ttk.Label(header, text="it's giving", font=("Segoe UI", 16, "bold")).pack(anchor="w")
    ttk.Label(header, text="Camera settings and reactions", wraplength=680).pack(anchor="w", pady=(2, 0))

    book = ttk.Notebook(outer)
    book.grid(row=1, column=0, sticky="nsew")
    def scrollable_tab(title):
        tab = ttk.Frame(book)
        tab.columnconfigure(0, weight=1); tab.rowconfigure(0, weight=1)
        c = tk.Canvas(tab, highlightthickness=0, borderwidth=0)
        sb = ttk.Scrollbar(tab, orient="vertical", command=c.yview)
        inner = ttk.Frame(c, padding=14)
        win = c.create_window((0, 0), window=inner, anchor="nw")
        inner.bind("<Configure>", lambda _e, cv=c: cv.configure(scrollregion=cv.bbox("all")))
        c.bind("<Configure>", lambda e, cv=c, w=win: cv.itemconfigure(w, width=e.width))
        c.configure(yscrollcommand=sb.set)
        c.grid(row=0, column=0, sticky="nsew"); sb.grid(row=0, column=1, sticky="ns")
        book.add(tab, text=title)
        return tab, inner, c
    general_tab, general, general_canvas = scrollable_tab("Camera & Output")
    tracking_tab, tracking, tracking_canvas = scrollable_tab("Tracking & Sensitivity")
    advanced = ttk.Frame(book, padding=14)
    reactions = ttk.Frame(book, padding=14)
    book.add(advanced, text="Advanced")
    book.add(reactions, text="Reaction Assets")

    vars = {}
    def entry(parent, label, key, value, row, width=18):
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", padx=(0, 14), pady=5)
        v = tk.StringVar(value=str(value)); vars[key] = v
        ttk.Entry(parent, textvariable=v, width=width).grid(row=row, column=1, sticky="ew", pady=5)
        parent.columnconfigure(1, weight=1)
    def check(parent, label, key, value, row):
        v = tk.BooleanVar(value=bool(value)); vars[key] = v
        ttk.Checkbutton(parent, text=label, variable=v).grid(row=row, column=0, columnspan=2, sticky="w", pady=5)
    def combo(parent, label, key, value, options, row):
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", padx=(0, 14), pady=5)
        v = tk.StringVar(value=str(value)); vars[key] = v
        ttk.Combobox(parent, textvariable=v, values=options, state="readonly", width=16).grid(row=row, column=1, sticky="ew", pady=5)

    cam = edited["camera"]; vcam = edited["virtual_camera"]; preview = edited["preview"]
    entry(general, "Camera index", "camera.index", cam.get("index", 0), 0)
    entry(general, "Output width", "camera.width", cam.get("width", 1280), 1)
    entry(general, "Output height", "camera.height", cam.get("height", 720), 2)
    entry(general, "Camera FPS", "camera.fps", cam.get("fps", 30), 3)
    combo(general, "Capture backend", "camera.backend", cam.get("backend", "auto"), ["auto", "dshow", "msmf", "default"], 4)
    check(general, "Mirror image", "camera.mirror", cam.get("mirror", True), 5)
    ttk.Separator(general).grid(row=6, column=0, columnspan=2, sticky="ew", pady=10)
    check(general, "Enable virtual camera output", "virtual_camera.enabled", vcam.get("enabled", True), 7)
    entry(general, "Virtual camera FPS", "virtual_camera.fps", vcam.get("fps", 30), 8)
    entry(general, "Virtual camera device name", "virtual_camera.device", vcam.get("device", "OBS Virtual Camera"), 9, 28)
    check(general, "Show tracking HUD in preview", "preview.show_hud", preview.get("show_hud", True), 10)
    entry(general, "Preview window title", "preview.window_title", preview.get("window_title", "its giving - OBS Virtual Camera"), 11, 32)
    check(general, "Resizable preview window (output size stays fixed)", "preview.resizable", preview.get("resizable", True), 12)
    check(general, "Enable system tray controls", "runtime.tray_enabled", edited.get("runtime", {}).get("tray_enabled", True), 13)
    check(general, "Start with preview hidden in tray", "preview.start_hidden", preview.get("start_hidden", False), 14)

    track = edited["tracking"]
    entry(tracking, "Overlay scale", "tracking.face_scale", track.get("face_scale", 2.0), 0)
    entry(tracking, "Reaction hold frames", "tracking.hold_frames", track.get("hold_frames", 10), 1)
    entry(tracking, "Test reaction duration (seconds)", "tracking.force_test_seconds", track.get("force_test_seconds", 2.0), 2)
    entry(tracking, "Universal reaction delay (ms)", "tracking.reaction_delay_ms", track.get("reaction_delay_ms", 250), 3)
    entry(tracking, "Inference width (0 = full resolution)", "tracking.inference_width", track.get("inference_width", 640), 4)
    entry(tracking, "Center smoothing (0–1)", "tracking.center_smoothing", track.get("center_smoothing", 0.30), 5)
    entry(tracking, "Height smoothing (0–1)", "tracking.height_smoothing", track.get("height_smoothing", 0.30), 6)
    ttk.Separator(tracking).grid(row=7, column=0, columnspan=2, sticky="ew", pady=8)
    for i, (name, val) in enumerate(edited["thresholds"].items(), start=8):
        entry(tracking, f"Sensitivity: {name}", f"thresholds.{name}", val, i)
    ttk.Label(tracking, text="Lower sensitivity thresholds usually trigger reactions more often.", wraplength=450).grid(row=20, column=0, columnspan=2, sticky="w", pady=(12, 0))

    # Advanced options are scrollable so every config.json setting can be edited in-app.
    advanced.columnconfigure(0, weight=1); advanced.rowconfigure(0, weight=1)
    adv_canvas = tk.Canvas(advanced, highlightthickness=0)
    adv_scroll = ttk.Scrollbar(advanced, orient="vertical", command=adv_canvas.yview)
    adv_frame = ttk.Frame(adv_canvas, padding=(2, 2, 10, 2))
    adv_frame.bind("<Configure>", lambda _e: adv_canvas.configure(scrollregion=adv_canvas.bbox("all")))
    adv_canvas.create_window((0, 0), window=adv_frame, anchor="nw")
    adv_canvas.configure(yscrollcommand=adv_scroll.set)
    adv_canvas.grid(row=0, column=0, sticky="nsew"); adv_scroll.grid(row=0, column=1, sticky="ns")
    adv_row = 0
    ttk.Label(adv_frame, text="Overlay positioning and size", font=("Segoe UI", 10, "bold")).grid(row=adv_row, column=0, columnspan=2, sticky="w", pady=(0, 4)); adv_row += 1
    for name, val in track.items():
        if name not in {"face_scale", "hold_frames", "force_test_seconds", "reaction_delay_ms",
                        "inference_width", "center_smoothing", "height_smoothing"}:
            entry(adv_frame, name.replace("_", " ").title(), f"tracking.{name}", val, adv_row); adv_row += 1
    ttk.Separator(adv_frame).grid(row=adv_row, column=0, columnspan=2, sticky="ew", pady=8); adv_row += 1
    for section, title in (("thresholds_z", "Expression Z thresholds"), ("threshold_floors", "Expression minimum floors"), ("pose_arm_frames", "Reaction trigger frame counts"), ("calibration", "Calibration")):
        ttk.Label(adv_frame, text=title, font=("Segoe UI", 10, "bold")).grid(row=adv_row, column=0, columnspan=2, sticky="w", pady=(4, 2)); adv_row += 1
        for name, val in edited[section].items():
            entry(adv_frame, name.replace("_", " ").title(), f"{section}.{name}", val, adv_row); adv_row += 1

    # Scrollable asset list keeps the built-in settings window usable on smaller displays.
    reactions.columnconfigure(0, weight=1); reactions.rowconfigure(0, weight=1)
    canvas = tk.Canvas(reactions, highlightthickness=0)
    scrollbar = ttk.Scrollbar(reactions, orient="vertical", command=canvas.yview)
    asset_frame = ttk.Frame(canvas, padding=(2, 2, 10, 2))
    asset_frame.bind("<Configure>", lambda _e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=asset_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.grid(row=0, column=0, sticky="nsew"); scrollbar.grid(row=0, column=1, sticky="ns")
    ttk.Label(asset_frame, text="Choose an image for a reaction, add a gesture, and set priority (higher number wins when triggers overlap).", wraplength=620).grid(row=0, column=0, columnspan=5, sticky="w", pady=(0, 6))
    ttk.Label(asset_frame, text="Gesture / reaction", font=("Segoe UI", 9, "bold")).grid(row=1, column=0, sticky="w", padx=(0, 8), pady=(4, 6))
    ttk.Label(asset_frame, text="Image / GIF", font=("Segoe UI", 9, "bold")).grid(row=1, column=1, sticky="w", pady=(4, 6))
    ttk.Label(asset_frame, text="Priority", font=("Segoe UI", 9, "bold")).grid(row=1, column=3, sticky="w", padx=(8, 0), pady=(4, 6))
    def set_priority(var):
        try:
            var.set(str(max(0, min(100, int(var.get())))))
        except (ValueError, TypeError):
            var.set("50")
            messagebox.showwarning("Invalid priority", "Priority must be a whole number from 0 to 100. Reset to 50.", parent=root)
    def add_custom_gesture():
        from tkinter import simpledialog
        name = simpledialog.askstring("Add a gesture", "What should this gesture be called?", parent=root)
        if not name or not name.strip():
            return
        display_name = name.strip()
        key = re.sub(r"[^a-z0-9]+", "_", display_name.lower()).strip("_")
        if not key:
            messagebox.showerror("Invalid name", "Please use a name containing letters or numbers.", parent=root); return
        if key in edited["assets"]:
            messagebox.showerror("Name already used", "That name is already in use. Choose a different name.", parent=root); return
        supported = supported_image_extensions()
        patterns = " ".join("*" + ext for ext in sorted(supported))
        source = filedialog.askopenfilename(parent=root, title="Choose an image or animation for this gesture",
                                            filetypes=[("Supported image formats", patterns), ("All files", "*.*")])
        if not source: return
        ext = os.path.splitext(source)[1].lower()
        if ext not in supported:
            messagebox.showerror("Unsupported image", "This image format is not supported by the installed image decoder.", parent=root); return
        target_dir = os.path.join(HERE, "assets", "custom_gestures")
        target = None
        try:
            target = optimize_asset_to_webp(source, target_dir, key)
            rel = os.path.relpath(target, HERE)
            messagebox.showinfo("Gesture calibration", "The camera will open for about 3 seconds. Hold the gesture clearly in view. Press Q to cancel early.", parent=root)
            gesture = record_custom_gesture(edited, key, display_name, rel)
            gesture["priority"] = 50
            gestures = load_custom_gestures()
            gestures = [g for g in gestures if g.get("key") != key]
            gestures.append(gesture)
            save_custom_gestures(gestures)
            edited["assets"][key] = rel
            edited.setdefault("gesture_priorities", {})[key] = int(gesture.get("priority", 50))
            row = len([k for k in vars if k.startswith("assets.")]) + 3
            ttk.Label(asset_frame, text=display_name).grid(row=row, column=0, sticky="w", padx=(0, 10), pady=4)
            av = tk.StringVar(value=rel); vars[f"assets.{key}"] = av
            ttk.Entry(asset_frame, textvariable=av, width=32).grid(row=row, column=1, sticky="ew", pady=4)
            ttk.Button(asset_frame, text="Browse…", command=lambda v=av: browse_asset(v)).grid(row=row, column=2, padx=(6, 0), pady=4)
            pv = tk.StringVar(value=str(edited["gesture_priorities"][key])); vars[f"gesture_priorities.{key}"] = pv
            ttk.Spinbox(asset_frame, from_=0, to=100, increment=5, textvariable=pv, width=5).grid(row=row, column=3, padx=(8, 0), pady=4)
            ttk.Button(asset_frame, text="Set", command=lambda v=pv: set_priority(v)).grid(row=row, column=4, padx=(4, 0), pady=4)
            messagebox.showinfo("Gesture added", f"'{display_name}' is ready. It will use the selected image when the gesture is recognized.", parent=root)
        except Exception as exc:
            try:
                if target and os.path.exists(target): os.remove(target)
            except OSError: pass
            messagebox.showerror("Could not add gesture", str(exc), parent=root)
    ttk.Button(asset_frame, text="Add custom gesture…", command=add_custom_gesture).grid(row=2, column=0, columnspan=2, sticky="w", pady=(0, 10))
    def browse_asset(target):
        supported = supported_image_extensions()
        patterns = " ".join("*" + ext for ext in sorted(supported))
        chosen = filedialog.askopenfilename(title="Choose reaction asset",
                                            filetypes=[("Supported image formats", patterns), ("All files", "*.*")])
        if chosen:
            try:
                from PIL import Image
                with Image.open(chosen) as candidate:
                    candidate.verify()
                rel = os.path.relpath(chosen, HERE)
                target.set(rel if not rel.startswith("..") else chosen)
            except Exception as exc:
                messagebox.showerror("Could not read image", f"The selected file is not a readable supported image.\n\n{exc}", parent=root)
    custom_by_key = {g.get("key"): g for g in load_custom_gestures()}
    edited.setdefault("gesture_priorities", {})
    for pose, path in edited["assets"].items():
        if pose == "talking_to_wall":
            continue
        row = len([k for k in vars if k.startswith("assets.")]) + 3
        ttk.Label(asset_frame, text=pose.replace("_", " ").title()).grid(row=row, column=0, sticky="w", padx=(0, 10), pady=4)
        av = tk.StringVar(value=str(path)); vars[f"assets.{pose}"] = av
        ttk.Entry(asset_frame, textvariable=av, width=32).grid(row=row, column=1, sticky="ew", pady=4)
        ttk.Button(asset_frame, text="Browse…", command=lambda v=av: browse_asset(v)).grid(row=row, column=2, padx=(6, 0), pady=4)
        priority = int(custom_by_key.get(pose, {}).get("priority", edited["gesture_priorities"].get(pose, 50)))
        edited["gesture_priorities"][pose] = priority
        pv = tk.StringVar(value=str(priority)); vars[f"gesture_priorities.{pose}"] = pv
        ttk.Spinbox(asset_frame, from_=0, to=100, increment=5, textvariable=pv, width=5).grid(row=row, column=3, padx=(8, 0), pady=4)
        ttk.Button(asset_frame, text="Set", command=lambda v=pv: set_priority(v)).grid(row=row, column=4, padx=(4, 0), pady=4)
    asset_frame.columnconfigure(1, weight=1)

    # Mouse-wheel scrolling follows the tab under the pointer; supports Windows and Linux.
    scroll_canvases = [general_canvas, tracking_canvas, adv_canvas, canvas]
    def wheel(event):
        widget = root.winfo_containing(event.x_root, event.y_root)
        target = None
        while widget is not None:
            if widget in scroll_canvases:
                target = widget; break
            try: widget = widget.master
            except Exception: break
        if target is None: return
        if getattr(event, "num", None) == 4: delta = -1
        elif getattr(event, "num", None) == 5: delta = 1
        else: delta = -1 if event.delta > 0 else 1
        target.yview_scroll(delta * 3, "units")
    root.bind_all("<MouseWheel>", wheel, add="+")
    root.bind_all("<Button-4>", wheel, add="+")
    root.bind_all("<Button-5>", wheel, add="+")

    result = {"cfg": None}
    buttons = ttk.Frame(outer)
    buttons.grid(row=2, column=0, sticky="ew", pady=(12, 0))
    ttk.Label(buttons, text=os.path.basename(config_path), foreground="#666666").pack(side="left")
    def get_path(path):
        node = edited
        bits = path.split(".")
        for bit in bits[:-1]: node = node[bit]
        return node, bits[-1]
    def save_and_start():
        try:
            for key, var in vars.items():
                node, leaf = get_path(key)
                old = node[leaf]
                value = var.get()
                if isinstance(old, bool):
                    value = bool(value)
                elif isinstance(old, int) and not isinstance(old, bool):
                    value = int(value)
                elif isinstance(old, float):
                    value = float(value)
                node[leaf] = value
            for key, value in edited.get("gesture_priorities", {}).items():
                value = int(value)
                if not 0 <= value <= 100:
                    raise ValueError(f"Priority for {key} must be between 0 and 100.")
                edited["gesture_priorities"][key] = value
            # Keep custom gesture priorities in their persistent templates as well as config.
            custom_records = load_custom_gestures()
            for record in custom_records:
                record["priority"] = int(edited["gesture_priorities"].get(record["key"], record.get("priority", 50)))
            save_custom_gestures(custom_records)
            if int(edited["camera"]["width"]) < 1 or int(edited["camera"]["height"]) < 1:
                raise ValueError("Camera width and height must be positive numbers.")
            if int(edited["camera"]["fps"]) < 1 or int(edited["virtual_camera"]["fps"]) < 1:
                raise ValueError("FPS must be a positive number.")
            if not 0 <= int(edited["tracking"].get("reaction_delay_ms", 250)) <= 5000:
                raise ValueError("Universal reaction delay must be between 0 and 5000 milliseconds.")
            if int(edited["tracking"].get("inference_width", 640)) < 0:
                raise ValueError("Inference width must be zero (full resolution) or a positive number.")
            for key in ("center_smoothing", "height_smoothing"):
                if not 0 <= float(edited["tracking"][key]) <= 1:
                    raise ValueError(f"{key.replace('_', ' ').title()} must be between 0 and 1.")
            with open(config_path, "w", encoding="utf-8") as f:
                json.dump(edited, f, indent=2, ensure_ascii=False)
            result["cfg"] = edited
            root.destroy()
        except (ValueError, OSError, KeyError) as exc:
            messagebox.showerror("Settings not saved", str(exc), parent=root)
    def cancel():
        root.destroy()
    ttk.Button(buttons, text="Cancel", command=cancel).pack(side="right", padx=(8, 0))
    ttk.Button(buttons, text="Save & Start", command=save_and_start).pack(side="right")
    root.protocol("WM_DELETE_WINDOW", cancel)
    root.mainloop()
    return result["cfg"]



class RuntimeControls:
    """Optional system-tray controls; the camera loop remains the sole frame producer."""
    def __init__(self, window_title, enabled=True):
        self.window_title = window_title
        self.detection_enabled = threading.Event()
        self.detection_enabled.set()
        self.preview_visible = threading.Event()
        self.preview_visible.set()
        self.quit_requested = threading.Event()
        self.icon = None
        self.tray_available = False
        if not enabled:
            return
        try:
            import pystray
            from PIL import Image, ImageDraw
            image = Image.new("RGBA", (64, 64), (16, 19, 26, 255))
            draw = ImageDraw.Draw(image)
            draw.rounded_rectangle((5, 5, 59, 59), radius=15, fill=(103, 88, 232, 255))
            draw.text((17, 14), "ig", fill=(255, 255, 255, 255))
            menu = pystray.Menu(
                pystray.MenuItem("Show preview", self._show_preview),
                pystray.MenuItem("Hide preview to tray", self._hide_preview),
                pystray.MenuItem("Toggle gesture detection", self._toggle_detection),
                pystray.MenuItem("Quit its giving", self._quit),
            )
            self.icon = pystray.Icon("itsgiving", image, "it's giving — live camera", menu)
            threading.Thread(target=self.icon.run, daemon=True).start()
            self.tray_available = True
            print("System tray controls enabled: show/hide preview, toggle detection, quit.")
        except Exception as exc:
            print(f"System tray unavailable (keyboard controls still work): {exc}")

    def _find_window(self):
        if os.name != "nt":
            return None
        try:
            import ctypes
            user32 = ctypes.windll.user32
            return user32.FindWindowW(None, self.window_title)
        except Exception:
            return None

    def sync_minimized_to_tray(self):
        """Convert a Windows minimize action into a hidden-to-tray preview."""
        if not self.tray_available or not self.preview_visible.is_set() or os.name != "nt":
            return
        hwnd = self._find_window()
        if not hwnd:
            return
        try:
            import ctypes
            if ctypes.windll.user32.IsIconic(hwnd):
                self._hide_preview()
        except Exception:
            pass

    def _show_preview(self, *_):
        self.preview_visible.set()
        hwnd = self._find_window()
        if hwnd:
            try:
                import ctypes
                ctypes.windll.user32.ShowWindow(hwnd, 9)  # SW_RESTORE
                ctypes.windll.user32.SetForegroundWindow(hwnd)
            except Exception:
                pass

    def _hide_preview(self, *_):
        if not self.tray_available:
            print("Cannot hide to tray because the tray icon is unavailable; install requirements.txt first.")
            return
        self.preview_visible.clear()
        hwnd = self._find_window()
        if hwnd:
            try:
                import ctypes
                ctypes.windll.user32.ShowWindow(hwnd, 0)  # SW_HIDE; virtual output keeps running
            except Exception:
                pass

    def _toggle_detection(self, *_):
        if self.detection_enabled.is_set():
            self.detection_enabled.clear()
            print("Gesture detection OFF — virtual camera remains live.")
        else:
            self.detection_enabled.set()
            print("Gesture detection ON.")

    def _quit(self, *_):
        self.quit_requested.set()
        if self.icon:
            try:
                self.icon.stop()
            except Exception:
                pass

    def stop(self):
        if self.icon:
            try:
                self.icon.stop()
            except Exception:
                pass

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=CONFIG_FILE, help="path to JSON config file (default: config.json)")
    ap.add_argument("--no-settings", action="store_true", help="skip the built-in settings window and use saved config")
    ap.add_argument("--camera", type=int, default=None, help="override camera index")
    ap.add_argument("--calibrate", action="store_true", help="learn your neutral face, save it, and exit")
    ap.add_argument("--no-calibration", action="store_true", help="ignore calibration.json; use the generic baseline")
    ap.add_argument("--no-vcam", action="store_true", help="preview only; don't start the virtual camera")
    ap.add_argument("--skip-check", action="store_true", help="skip the MediaPipe startup check")
    ap.add_argument("--size", default=None, help="override output size, e.g. 1280x720 or 640x480")
    ap.add_argument("--no-flip", action="store_true", help="disable mirroring")
    args = ap.parse_args()

    config_path = args.config if os.path.isabs(args.config) else os.path.join(HERE, args.config)
    cfg = load_config(config_path)
    cfg.get("assets", {}).pop("talking_to_wall", None)
    for gesture in load_custom_gestures():
        if gesture["key"] != "talking_to_wall":
            cfg["assets"][gesture["key"]] = gesture["asset"]
            cfg.setdefault("gesture_priorities", {})[gesture["key"]] = int(gesture.get("priority", cfg.get("gesture_priorities", {}).get(gesture["key"], 50)))
    if not args.no_settings and not args.calibrate:
        try:
            cfg = show_config_window(cfg, config_path)
        except Exception as e:
            print(f"Could not open settings window ({e}); using saved config.")
        if cfg is None:
            print("Launch cancelled in settings window.")
            return
    # The settings wizard may have created a custom gesture during this launch.
    custom_gestures = load_custom_gestures()
    for gesture in custom_gestures:
        if gesture["key"] != "talking_to_wall":
            cfg["assets"][gesture["key"]] = gesture["asset"]
            cfg.setdefault("gesture_priorities", {})[gesture["key"]] = int(gesture.get("priority", cfg.get("gesture_priorities", {}).get(gesture["key"], 50)))
    apply_config(cfg)
    cam_cfg = cfg["camera"]
    camera_index = cam_cfg["index"] if args.camera is None else args.camera
    width, height = int(cam_cfg["width"]), int(cam_cfg["height"])
    if args.size:
        try:
            width, height = (int(v) for v in args.size.lower().split("x", 1))
        except Exception:
            sys.exit("Invalid --size. Use WIDTHxHEIGHT, e.g. 1280x720")
    mirror = bool(cam_cfg["mirror"]) and not args.no_flip
    args.no_flip = not mirror  # keep calibration mirroring consistent with live output
    calib_path = os.path.join(HERE, CALIB_FILE)
    base = Baseline() if args.no_calibration else Baseline.load(calib_path)
    if base.generic and not args.calibrate and not args.no_calibration:
        print(f"No usable {CALIB_FILE}. Running on the generic baseline — everything is harder to\n"
              f"trigger than it should be. Run:  python {os.path.basename(__file__)} --calibrate")

    model_paths = ensure_models()
    if not args.skip_check:
        preflight(model_paths["face_landmarker.task"])

    # DirectShow is generally the most reliable webcam backend on Windows.
    if os.name == "nt":
        backend = str(cam_cfg.get("backend", "auto")).lower()
        if backend in ("auto", "dshow"):
            cap = cv2.VideoCapture(camera_index, cv2.CAP_DSHOW)
            if not cap.isOpened() and backend == "auto":
                cap.release()
                cap = cv2.VideoCapture(camera_index, cv2.CAP_MSMF)
        elif backend == "msmf":
            cap = cv2.VideoCapture(camera_index, cv2.CAP_MSMF)
        else:
            cap = cv2.VideoCapture(camera_index)
    else:
        cap = cv2.VideoCapture(camera_index)
    if cap.isOpened():
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
        cap.set(cv2.CAP_PROP_FPS, float(cam_cfg.get("fps", 30)))
    ok, frame = False, None
    if cap.isOpened():
        for _ in range(5):
            ok, frame = cap.read()
            if not ok:
                break
    if not ok:
        sys.exit(f"Could not read from camera {camera_index}.\n"
                 "  - try --camera 1\n"
                 "  - System Settings > Privacy & Security > Camera: allow your terminal app, then re-run")
    # Force a stable configured output size even if the physical camera ignores requested dimensions.
    frame = cv2.resize(frame, (width, height))
    H, W = height, width
    print(f"Camera {camera_index}: {W}x{H} (configured output)")

    clock = Clock()
    window = cfg["preview"].get("window_title", "its giving - OBS Virtual Camera")

    if args.calibrate:
        face_det = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
            base_options=mp_tasks.BaseOptions(model_asset_path=model_paths["face_landmarker.task"]),
            running_mode=vision.RunningMode.VIDEO, num_faces=1, output_face_blendshapes=True))
        try:
            new = run_calibration(cap, face_det, clock, args, W, H, window)
        finally:
            face_det.close()
            cap.release()
            cv2.destroyAllWindows()
        if new is None:
            sys.exit(1)
        new.save(calib_path)
        print(f"Saved {CALIB_FILE}. Now run:  python {os.path.basename(__file__)}")
        return

    print("Assets:")
    assets = {pose: load_asset(pose, cfg["assets"].get(pose)) for pose in POSES}

    vcam = None
    if not args.no_vcam and cfg["virtual_camera"].get("enabled", True):
        try:
            import pyvirtualcam
            device_name = str(cfg["virtual_camera"].get("device", "OBS Virtual Camera")).strip()
            kwargs = {"width": W, "height": H,
                      "fps": int(cfg["virtual_camera"].get("fps", cam_cfg.get("fps", 30))),
                      "fmt": pyvirtualcam.PixelFormat.BGR}
            # Explicitly target OBS on Windows so another installed virtual camera is not selected silently.
            if os.name == "nt" and device_name:
                kwargs["device"] = device_name
            try:
                vcam = pyvirtualcam.Camera(**kwargs)
            except Exception as named_error:
                if os.name != "nt" or not device_name:
                    raise
                print(f"Could not open '{device_name}' directly ({named_error}); trying the default installed virtual camera.")
                kwargs.pop("device", None)
                vcam = pyvirtualcam.Camera(**kwargs)
            print(f"Virtual camera CONNECTED: '{vcam.device}' at {W}x{H} / {cfg['virtual_camera'].get('fps', 30)} FPS")
            print("Select this exact device in your meeting app. Do not start OBS's own Virtual Camera output at the same time.")
        except Exception as e:
            vcam = None
            msg = (f"Virtual camera could not start: {e}\n\n"
                   "The preview can still run, but other programs will not receive this feed.\n\n"
                   "On Windows: install/reinstall OBS Virtual Camera, close other apps using it, and restart this app. "
                   "If OBS's virtual camera driver is missing, run virtualcam-install.bat from OBS\\data\\obs-plugins\\win-dshow as Administrator.")
            print("\nERROR: " + msg)
            try:
                import tkinter as tk
                from tkinter import messagebox
                _root = tk.Tk(); _root.withdraw(); messagebox.showerror("Virtual camera unavailable", msg, parent=_root); _root.destroy()
            except Exception:
                pass

    face_det, hand_det, pose_det = build_detectors(model_paths)
    motion = Motion()
    shown, hold, show_hud = None, 0, bool(cfg["preview"].get("show_hud", True))
    controls = RuntimeControls(window, bool(cfg.get("runtime", {}).get("tray_enabled", True)))
    if not bool(cfg.get("runtime", {}).get("gesture_detection_enabled", True)):
        controls.detection_enabled.clear()
    cv2.namedWindow(window, cv2.WINDOW_NORMAL if cfg["preview"].get("resizable", True) else cv2.WINDOW_AUTOSIZE)
    cv2.resizeWindow(window, min(W, 1100), min(H, 700))
    if cfg["preview"].get("start_hidden", False) and controls.tray_available:
        controls._hide_preview()
    arm = {p: 0 for p in POSES}
    shown_since = 0.0
    delay_candidate, delay_candidate_since = None, time.monotonic()
    forced, forced_until = None, 0.0
    sm_center, sm_h = np.array([W / 2, H / 2], np.float32), H * 0.45
    print("Running. Keys: q quit, d HUD, g toggle gesture detection, h hide preview to tray, c recalibrate, 1-9 0 - = [ ] test poses")

    try:
        while not controls.quit_requested.is_set():
            ok, frame = cap.read()
            if not ok:
                print("Camera stopped returning frames.")
                break
            if frame.shape[0] != H or frame.shape[1] != W:
                frame = cv2.resize(frame, (W, H))
            if mirror:
                frame = cv2.flip(frame, 1)

            face, hands, body, raw, dbg = None, [], None, None, {}
            detection_on = controls.detection_enabled.is_set()
            if detection_on:
                ts = clock.next()
                infer_w = int(cfg["tracking"].get("inference_width", 640))
                if 0 < infer_w < W:
                    infer_h = max(1, int(round(H * infer_w / W)))
                    inference_frame = cv2.resize(frame, (infer_w, infer_h), interpolation=cv2.INTER_AREA)
                else:
                    inference_frame = frame
                mp_img = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(inference_frame, cv2.COLOR_BGR2RGB))
                fr = face_det.detect_for_video(mp_img, ts)
                hr = hand_det.detect_for_video(mp_img, ts)
                pr = pose_det.detect_for_video(mp_img, ts)
                face = Face(fr.face_landmarks[0], fr.face_blendshapes[0] if fr.face_blendshapes else None, W, H) \
                    if fr.face_landmarks else None
                hands = [Hand(h, W, H) for h in hr.hand_landmarks]
                body = Body(pr.pose_landmarks[0], W, H) if pr.pose_landmarks else None
                m = measure(face, base) if face is not None else {}
                tongue = tongue_score(frame, face, hands,
                                      over("tongue_jaw", m, "z_jaw", "jaw")) if face is not None else 0.0
                gesture = motion.update(hands, face)
                raw, dbg = decide(face, hands, body, tongue, gesture, m, cfg.get("gesture_priorities", {}))
                max_custom_priority = max((int(g.get("priority", cfg.get("gesture_priorities", {}).get(g.get("key"), 50)))
                                           for g in custom_gestures if g.get("key") != "talking_to_wall"), default=-1)
                builtin_priority_now = int(cfg.get("gesture_priorities", {}).get(raw, 50)) if raw else -1
                # Avoid feature-vector construction and template comparisons if the current built-in
                # reaction already has equal/higher priority than every custom gesture.
                need_custom_match = bool(custom_gestures) and (raw is None or max_custom_priority > builtin_priority_now)
                if need_custom_match:
                    custom_vector = custom_feature(hr.hand_landmarks, pr.pose_landmarks,
                                                   fr.face_blendshapes[0] if fr.face_blendshapes else None, W, H)
                    best_custom, best_distance, best_priority = None, 999.0, -1
                    for custom in custom_gestures:
                        if custom.get("key") == "talking_to_wall":
                            continue
                        prototypes = custom.get("templates") or [custom["template"]]
                        distance = min(custom_gesture_distance(custom_vector, template, custom.get("modalities", {}))
                                       for template in prototypes)
                        priority = int(custom.get("priority", cfg.get("gesture_priorities", {}).get(custom["key"], 50)))
                        if distance < float(custom.get("threshold", 0.30)):
                            if priority > best_priority or (priority == best_priority and distance < best_distance):
                                best_custom, best_distance, best_priority = custom["key"], distance, priority
                    builtin_priority = int(cfg.get("gesture_priorities", {}).get(raw, 50)) if raw else -1
                    if best_custom and (raw is None or best_priority > builtin_priority):
                        raw = best_custom
                        dbg["custom_gesture"] = raw
            else:
                # Bypass expensive MediaPipe inference while preserving the camera stream.
                shown, hold, forced = None, 0, None

            now = time.monotonic()
            if raw != delay_candidate:
                delay_candidate = raw
                delay_candidate_since = now
            reaction_delay_ms = max(0, int(cfg["tracking"].get("reaction_delay_ms", 250)))
            delay_ready = raw is not None and (now - delay_candidate_since) * 1000.0 >= reaction_delay_ms
            fired = None
            for p in POSES:
                arm[p] = arm[p] + 1 if raw == p and delay_ready else 0
                if raw == p and delay_ready and arm[p] >= ARM.get(p, 3):
                    fired = p
            # Manual test-key overlays are intentionally immediate; delay filters live detections.
            if detection_on and forced and now < forced_until:
                fired = forced
            if fired:
                if fired != shown:
                    shown_since = now
                shown, hold = fired, HOLD_FRAMES
            elif hold > 0:
                hold -= 1
            else:
                shown = None

            if face is not None:
                cs = float(cfg["tracking"].get("center_smoothing", 0.30))
                hs = float(cfg["tracking"].get("height_smoothing", 0.30))
                sm_center = (1.0 - cs) * sm_center + cs * np.array(face.center, np.float32)
                sm_h = (1.0 - hs) * sm_h + hs * face.h * FACE_SCALE

            if shown:
                asset = assets[shown]
                idx = asset.frame_at(int((now - shown_since) * 1000))
                max_h = float(cfg["tracking"].get("max_overlay_height_fraction", 0.98))
                max_w = float(cfg["tracking"].get("max_overlay_width_fraction", 0.98))
                h = int(min(sm_h, H * max_h, (W * max_w) / asset.aspect)) // 8 * 8
                sprite = asset.scaled(idx, max(h, 8))
                sh, sw = sprite.shape[:2]
                y_offset = float(cfg["tracking"].get("overlay_center_y_offset", -0.05))
                overlay(frame, sprite, int(sm_center[0] - sw / 2), int(sm_center[1] - sh / 2 + y_offset * sh))

            if vcam:
                vcam.send(frame)
                vcam.sleep_until_next_frame()

            preview = frame
            if show_hud:
                preview = frame.copy()
                if detection_on:
                    draw_hud(preview, shown, raw, dbg, face, hands, body, base)
                status = "GESTURE DETECTION: ON" if detection_on else "GESTURE DETECTION: OFF — CLEAN CAMERA OUTPUT"
                cv2.rectangle(preview, (0, H - 34), (W, H), (16, 19, 26), -1)
                cv2.putText(preview, status, (14, H - 11), cv2.FONT_HERSHEY_SIMPLEX, 0.65,
                            (120, 235, 180) if detection_on else (170, 180, 195), 2, cv2.LINE_AA)
            if controls.preview_visible.is_set():
                cv2.imshow(window, preview)
                controls.sync_minimized_to_tray()
            key = cv2.waitKey(1) & 0xFF
            if key == ord("q"):
                break
            if key == ord("g"):
                controls._toggle_detection()
            elif key == ord("h"):
                controls._hide_preview()
            elif key == ord("d"):
                show_hud = not show_hud
            elif key == ord("c"):
                new = run_calibration(cap, face_det, clock, args, W, H, window)
                if new is not None:
                    base = new
                    base.save(calib_path)
                    print(f"Saved {CALIB_FILE}.")
                motion, shown, hold = Motion(), None, 0
                arm = {p: 0 for p in POSES}
            elif detection_on and 0 < key < 256 and chr(key) in TEST_KEYS:
                forced, forced_until = POSES[TEST_KEYS.index(chr(key))], now + float(cfg["tracking"].get("force_test_seconds", 2.0))
    finally:
        cap.release()
        face_det.close()
        hand_det.close()
        pose_det.close()
        if vcam:
            vcam.close()
        controls.stop()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
