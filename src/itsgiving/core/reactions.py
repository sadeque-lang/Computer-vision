"""Gesture-to-reaction routing and delayed scheduling."""

from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Iterable
from heapq import heappop, heappush
from itertools import count

from .models import GestureCandidate, GestureEvent


@dataclass(frozen=True, slots=True)
class ReactionBinding:
    gesture_id: str
    asset_id: str
    priority: int = 0
    enabled: bool = True

    def __post_init__(self) -> None:
        if not self.gesture_id.strip():
            raise ValueError("gesture_id cannot be empty")
        if not self.asset_id.strip():
            raise ValueError("asset_id cannot be empty")


class ReactionRouter:
    """Resolve simultaneous candidates using explicit user priority."""

    def __init__(self, bindings: Iterable[ReactionBinding]) -> None:
        items = tuple(bindings)
        ids = [item.gesture_id for item in items]
        if len(ids) != len(set(ids)):
            raise ValueError("each gesture_id can have only one reaction binding")
        self._bindings = {item.gesture_id: item for item in items}

    def resolve(
        self, candidates: Iterable[GestureCandidate]
    ) -> tuple[GestureCandidate, ReactionBinding] | None:
        eligible = [
            (candidate, self._bindings[candidate.gesture_id])
            for candidate in candidates
            if candidate.gesture_id in self._bindings
            and self._bindings[candidate.gesture_id].enabled
        ]
        if not eligible:
            return None
        return min(
            eligible,
            key=lambda pair: (
                -pair[1].priority,
                -pair[0].confidence,
                pair[0].gesture_id,
            ),
        )


@dataclass(frozen=True, slots=True)
class ScheduledReaction:
    gesture_id: str
    asset_id: str
    due_timestamp_ms: int
    priority: int


class ReactionScheduler:
    """Deterministic delay queue driven by monotonic event timestamps."""

    def __init__(self, delay_ms: int = 250) -> None:
        if not 0 <= delay_ms <= 5000:
            raise ValueError("delay_ms must be between 0 and 5000")
        self.delay_ms = delay_ms
        self._sequence = count()
        self._pending: list[tuple[int, int, ScheduledReaction]] = []

    def schedule(
        self, event: GestureEvent, binding: ReactionBinding
    ) -> ScheduledReaction:
        if event.gesture_id != binding.gesture_id:
            raise ValueError("event and reaction binding gesture_id must match")
        reaction = ScheduledReaction(
            gesture_id=event.gesture_id,
            asset_id=binding.asset_id,
            due_timestamp_ms=event.timestamp_ms + self.delay_ms,
            priority=binding.priority,
        )
        heappush(
            self._pending,
            (reaction.due_timestamp_ms, next(self._sequence), reaction),
        )
        return reaction

    def pop_due(self, now_ms: int) -> tuple[ScheduledReaction, ...]:
        if now_ms < 0:
            raise ValueError("now_ms must be non-negative")
        ready: list[ScheduledReaction] = []
        while self._pending and self._pending[0][0] <= now_ms:
            ready.append(heappop(self._pending)[2])
        return tuple(ready)

    @property
    def pending_count(self) -> int:
        return len(self._pending)
