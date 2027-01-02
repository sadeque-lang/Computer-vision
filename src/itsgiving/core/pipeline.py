"""Platform-neutral frame contracts and a bounded latest-frame buffer."""

from __future__ import annotations

from dataclasses import dataclass
from threading import Condition
from typing import Protocol


@dataclass(frozen=True, slots=True)
class FramePacket:
    """Immutable captured frame metadata and pixel payload.

    Timestamps must use a monotonic clock, never wall-clock time. Payload layout
    is described by pixel_format; platform adapters own conversion and stride.
    """

    sequence: int
    timestamp_ns: int
    width: int
    height: int
    pixel_format: str
    payload: bytes

    def __post_init__(self) -> None:
        if self.sequence < 0:
            raise ValueError("sequence must be non-negative")
        if self.timestamp_ns < 0:
            raise ValueError("timestamp_ns must be non-negative")
        if self.width < 1 or self.height < 1:
            raise ValueError("frame dimensions must be positive")
        if not self.pixel_format.strip():
            raise ValueError("pixel_format cannot be empty")
        if not isinstance(self.payload, bytes) or not self.payload:
            raise ValueError("payload must be non-empty immutable bytes")


class FrameSource(Protocol):
    """Camera/capture adapter contract."""

    def start(self) -> None: ...

    def read(self, timeout_ms: int = 1000) -> FramePacket | None: ...

    def stop(self) -> None: ...


class FrameSink(Protocol):
    """Virtual-camera/output adapter contract."""

    def start(self, width: int, height: int, fps: int) -> None: ...

    def write(self, frame: FramePacket) -> None: ...

    def stop(self) -> None: ...


class LatestFrameBuffer:
    """Single-slot producer/consumer buffer that discards stale frames.

    A streaming pipeline generally benefits more from the newest frame than
    from processing an ever-growing backlog. Publishing over an unread frame
    replaces it and increments dropped_frames. Out-of-order sequence numbers
    or timestamps are rejected.
    """

    def __init__(self) -> None:
        self._condition = Condition()
        self._frame: FramePacket | None = None
        self._closed = False
        self._last_sequence = -1
        self._last_timestamp_ns = -1
        self._dropped_frames = 0
        self._rejected_frames = 0

    @property
    def dropped_frames(self) -> int:
        with self._condition:
            return self._dropped_frames

    @property
    def rejected_frames(self) -> int:
        with self._condition:
            return self._rejected_frames

    def publish(self, frame: FramePacket) -> bool:
        """Publish a newer frame; return False for closed/out-of-order input."""
        with self._condition:
            if self._closed:
                return False
            if (
                frame.sequence <= self._last_sequence
                or frame.timestamp_ns <= self._last_timestamp_ns
            ):
                self._rejected_frames += 1
                return False
            if self._frame is not None:
                self._dropped_frames += 1
            self._frame = frame
            self._last_sequence = frame.sequence
            self._last_timestamp_ns = frame.timestamp_ns
            self._condition.notify()
            return True

    def take(self, timeout: float | None = None) -> FramePacket | None:
        """Take the newest available frame, or None on timeout/closed-empty."""
        if timeout is not None and timeout < 0:
            raise ValueError("timeout cannot be negative")
        with self._condition:
            ready = self._condition.wait_for(
                lambda: self._frame is not None or self._closed,
                timeout=timeout,
            )
            if not ready or self._frame is None:
                return None
            frame = self._frame
            self._frame = None
            return frame

    def close(self) -> None:
        """Wake blocked consumers and reject future publications."""
        with self._condition:
            self._closed = True
            self._condition.notify_all()
