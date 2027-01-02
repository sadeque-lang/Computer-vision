import pytest

from itsgiving.core.models import GestureCandidate, GestureEvent
from itsgiving.core.reactions import ReactionBinding, ReactionRouter, ReactionScheduler


def candidate(gesture_id: str, confidence: float = 0.9, timestamp_ms: int = 100):
    return GestureCandidate(gesture_id, confidence, timestamp_ms, "hand-1")


def event(gesture_id: str, timestamp_ms: int = 100):
    return GestureEvent(gesture_id, 0.95, timestamp_ms, "hand-1")


def test_reaction_router_honors_manual_priority_before_confidence():
    router = ReactionRouter(
        [
            ReactionBinding("open_palm", "wave.webp", priority=1),
            ReactionBinding("peace", "peace.gif", priority=5),
        ]
    )
    selected = router.resolve(
        [candidate("open_palm", 0.99), candidate("peace", 0.71)]
    )
    assert selected is not None
    assert selected[0].gesture_id == "peace"
    assert selected[1].asset_id == "peace.gif"


def test_reaction_router_uses_confidence_to_break_priority_ties():
    router = ReactionRouter(
        [
            ReactionBinding("open_palm", "wave.webp", priority=2),
            ReactionBinding("peace", "peace.gif", priority=2),
        ]
    )
    selected = router.resolve(
        [candidate("open_palm", 0.8), candidate("peace", 0.95)]
    )
    assert selected is not None and selected[1].asset_id == "peace.gif"


def test_reaction_router_ignores_disabled_or_unmapped_candidates():
    router = ReactionRouter([ReactionBinding("peace", "peace.gif", enabled=False)])
    assert router.resolve([candidate("peace"), candidate("unknown")]) is None


def test_reaction_router_rejects_duplicate_gesture_bindings():
    with pytest.raises(ValueError, match="only one"):
        ReactionRouter(
            [
                ReactionBinding("peace", "a.gif"),
                ReactionBinding("peace", "b.gif"),
            ]
        )


def test_scheduler_applies_default_universal_delay():
    scheduler = ReactionScheduler()
    reaction = scheduler.schedule(
        event("peace"), ReactionBinding("peace", "peace.gif")
    )
    assert reaction.due_timestamp_ms == 350
    assert scheduler.pop_due(349) == ()
    ready = scheduler.pop_due(350)
    assert len(ready) == 1 and ready[0].asset_id == "peace.gif"


def test_scheduler_orders_due_reactions_and_keeps_future_items():
    scheduler = ReactionScheduler(delay_ms=100)
    scheduler.schedule(event("open_palm", 200), ReactionBinding("open_palm", "wave.webp"))
    scheduler.schedule(event("peace", 100), ReactionBinding("peace", "peace.gif"))
    ready = scheduler.pop_due(250)
    assert [item.asset_id for item in ready] == ["peace.gif"]
    assert scheduler.pending_count == 1
    assert scheduler.pop_due(300)[0].asset_id == "wave.webp"


def test_scheduler_validates_delay_and_binding_match():
    with pytest.raises(ValueError, match="delay_ms"):
        ReactionScheduler(delay_ms=6000)
    with pytest.raises(ValueError, match="must match"):
        ReactionScheduler().schedule(
            event("peace"), ReactionBinding("open_palm", "wave.webp")
        )

def test_scheduler_rejects_invalid_committed_event():
    with pytest.raises(ValueError, match="confidence"):
        GestureEvent("peace", 1.5, 100)

def test_scheduler_supports_zero_delay_and_rejects_negative_clock():
    scheduler = ReactionScheduler(delay_ms=0)
    scheduler.schedule(
        event("peace", 25), ReactionBinding("peace", "peace.gif")
    )
    assert scheduler.pop_due(25)[0].asset_id == "peace.gif"
    with pytest.raises(ValueError, match="non-negative"):
        scheduler.pop_due(-1)
