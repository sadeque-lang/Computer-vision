"""Temporal stability gate for noisy per-frame gesture predictions."""
from __future__ import annotations

from dataclasses import dataclass

from .models import GestureCandidate, GestureEvent


@dataclass(slots=True)
class GestureGate:
    required_frames: int = 4
    minimum_confidence: float = 0.70
    cooldown_ms: int = 700
    _candidate_id: str | None = None
    _candidate_track: str | None = None
    _consecutive: int = 0
    _last_event_ms: int = -1
    _latched_id: str | None = None
    _latched_track: str | None = None

    def __post_init__(self) -> None:
        if self.required_frames < 1:
            raise ValueError("required_frames must be at least 1")
        if not 0.0 <= self.minimum_confidence <= 1.0:
            raise ValueError("minimum_confidence must be between 0 and 1")
        if self.cooldown_ms < 0:
            raise ValueError("cooldown_ms cannot be negative")

    def reset(self) -> None:
        """Re-arm after the gesture is released or tracking becomes invalid."""
        self._candidate_id = None
        self._candidate_track = None
        self._consecutive = 0
        self._latched_id = None
        self._latched_track = None

    def update(self, candidate: GestureCandidate | None) -> GestureEvent | None:
        if candidate is None or candidate.confidence < self.minimum_confidence:
            self.reset()
            return None

        same_latched = (
            candidate.gesture_id == self._latched_id
            and candidate.track_id == self._latched_track
        )
        if same_latched:
            return None

        if self._latched_id is not None:
            self._latched_id = None
            self._latched_track = None
            self._candidate_id = None
            self._candidate_track = None
            self._consecutive = 0

        same_candidate = (
            candidate.gesture_id == self._candidate_id
            and candidate.track_id == self._candidate_track
        )
        self._consecutive = self._consecutive + 1 if same_candidate else 1
        self._candidate_id = candidate.gesture_id
        self._candidate_track = candidate.track_id

        if self._consecutive < self.required_frames:
            return None
        if self._last_event_ms >= 0 and candidate.timestamp_ms - self._last_event_ms < self.cooldown_ms:
            return None

        self._last_event_ms = candidate.timestamp_ms
        self._consecutive = 0
        self._latched_id = candidate.gesture_id
        self._latched_track = candidate.track_id
        return GestureEvent(
            candidate.gesture_id,
            candidate.confidence,
            candidate.timestamp_ms,
            candidate.track_id,
        )
