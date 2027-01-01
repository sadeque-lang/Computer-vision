"""Validated application settings with conservative defaults."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class AppConfig:
    camera_index: int = 0
    output_width: int = 1280
    output_height: int = 720
    output_fps: int = 30
    inference_width: int = 640
    reaction_delay_ms: int = 250
    gesture_detection_enabled: bool = True
    max_hands: int = 2

    def __post_init__(self) -> None:
        if self.camera_index < 0:
            raise ValueError("camera_index must be non-negative")
        if self.output_width < 160 or self.output_height < 120:
            raise ValueError("output resolution is too small")
        if not 1 <= self.output_fps <= 120:
            raise ValueError("output_fps must be between 1 and 120")
        if self.inference_width < 0:
            raise ValueError("inference_width cannot be negative; 0 means full resolution")
        if not 0 <= self.reaction_delay_ms <= 5000:
            raise ValueError("reaction_delay_ms must be between 0 and 5000")
        if not 1 <= self.max_hands <= 4:
            raise ValueError("max_hands must be between 1 and 4")
