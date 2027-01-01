import pytest

from itsgiving.core.config import AppConfig
from itsgiving.core.gating import GestureGate
from itsgiving.core.models import GestureCandidate, HandObservation, Landmark


def candidate(t, gesture="open_palm", confidence=0.9, track="hand-1"):
    return GestureCandidate(gesture, confidence, t, track)

def test_hand_observation_requires_21_landmarks():
    with pytest.raises(ValueError, match="21 landmarks"):
        HandObservation(0, tuple(Landmark(0.0, 0.0) for _ in range(20)))

def test_gate_emits_only_after_stable_frames():
    gate = GestureGate(required_frames=3, cooldown_ms=500)
    assert gate.update(candidate(0)) is None
    assert gate.update(candidate(33)) is None
    event = gate.update(candidate(66))
    assert event is not None and event.gesture_id == "open_palm"
    assert event.timestamp_ms == 66

def test_gate_resets_on_low_confidence_or_changed_gesture():
    gate = GestureGate(required_frames=2)
    assert gate.update(candidate(0)) is None
    assert gate.update(candidate(33, confidence=0.2)) is None
    assert gate.update(candidate(66)) is None
    assert gate.update(candidate(99, gesture="peace")) is None
    event = gate.update(candidate(132, gesture="peace"))
    assert event is not None and event.gesture_id == "peace"

def test_gate_applies_cooldown():
    gate = GestureGate(required_frames=1, cooldown_ms=500)
    assert gate.update(candidate(100)) is not None
    gate.update(None)  # release/re-arm before testing the cooldown
    assert gate.update(candidate(200)) is None
    gate.update(None)
    assert gate.update(candidate(650)) is not None

def test_config_rejects_invalid_delay():
    with pytest.raises(ValueError, match="reaction_delay_ms"):
        AppConfig(reaction_delay_ms=6000)

def test_config_accepts_safe_defaults():
    config = AppConfig()
    assert config.output_width == 1280
    assert config.reaction_delay_ms == 250
    assert config.max_hands == 2

def test_gate_does_not_repeat_while_same_gesture_is_held():
    gate = GestureGate(required_frames=1, cooldown_ms=100)
    assert gate.update(candidate(100)) is not None
    assert gate.update(candidate(250)) is None
    assert gate.update(candidate(500)) is None
    gate.update(None)  # release/re-arm
    assert gate.update(candidate(600)) is not None
