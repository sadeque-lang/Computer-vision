"""Validated data contracts for camera and gesture processing."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from math import isfinite


class Handedness(str, Enum):
    LEFT = "left"
    RIGHT = "right"
    UNKNOWN = "unknown"

@dataclass(frozen=True, slots=True)
class Landmark:
    x: float
    y: float
    z: float = 0.0

    def __post_init__(self) -> None:
        if not all(isfinite(v) for v in (self.x, self.y, self.z)):
            raise ValueError("Landmark coordinates must be finite numbers")

@dataclass(frozen=True, slots=True)
class HandObservation:
    timestamp_ms: int
    landmarks: tuple[Landmark, ...]
    handedness: Handedness = Handedness.UNKNOWN
    handedness_score: float = 0.0
    detection_score: float = 0.0
    track_id: str | None = None

    def __post_init__(self) -> None:
        if self.timestamp_ms < 0:
            raise ValueError("timestamp_ms must be non-negative")
        if len(self.landmarks) != 21:
            raise ValueError("A hand observation must contain exactly 21 landmarks")
        for name, score in (("handedness_score", self.handedness_score), ("detection_score", self.detection_score)):
            if not isfinite(score) or not 0.0 <= score <= 1.0:
                raise ValueError(f"{name} must be between 0 and 1")

@dataclass(frozen=True, slots=True)
class GestureCandidate:
    gesture_id: str
    confidence: float
    timestamp_ms: int
    track_id: str | None = None

    def __post_init__(self) -> None:
        if not self.gesture_id.strip():
            raise ValueError("gesture_id cannot be empty")
        if not isfinite(self.confidence) or not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0 and 1")
        if self.timestamp_ms < 0:
            raise ValueError("timestamp_ms must be non-negative")

@dataclass(frozen=True, slots=True)
class GestureEvent:
    gesture_id: str
    confidence: float
    timestamp_ms: int
    track_id: str | None = None

    def __post_init__(self) -> None:
        if not self.gesture_id.strip():
            raise ValueError("gesture_id cannot be empty")
        if not isfinite(self.confidence) or not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be between 0 and 1")
        if self.timestamp_ms < 0:
            raise ValueError("timestamp_ms must be non-negative")
