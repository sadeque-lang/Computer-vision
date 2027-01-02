import pytest

from itsgiving.core.pipeline import FramePacket, LatestFrameBuffer


def frame(sequence: int, timestamp_ns: int | None = None) -> FramePacket:
    return FramePacket(
        sequence=sequence,
        timestamp_ns=sequence * 1_000_000 if timestamp_ns is None else timestamp_ns,
        width=640,
        height=480,
        pixel_format="RGB24",
        payload=b"frame-pixels",
    )


def test_frame_packet_rejects_invalid_dimensions_and_payload():
    with pytest.raises(ValueError, match="dimensions"):
        FramePacket(0, 0, 0, 480, "RGB24", b"pixels")
    with pytest.raises(ValueError, match="payload"):
        FramePacket(0, 0, 640, 480, "RGB24", b"")


def test_latest_frame_buffer_replaces_unread_stale_frame():
    buffer = LatestFrameBuffer()
    assert buffer.publish(frame(1))
    assert buffer.publish(frame(2))
    assert buffer.publish(frame(3))
    assert buffer.dropped_frames == 2
    assert buffer.take(timeout=0).sequence == 3
    assert buffer.take(timeout=0) is None


def test_latest_frame_buffer_rejects_out_of_order_frames():
    buffer = LatestFrameBuffer()
    assert buffer.publish(frame(2))
    assert not buffer.publish(frame(1))
    assert not buffer.publish(frame(3, timestamp_ns=1))
    assert buffer.rejected_frames == 2
    assert buffer.take(timeout=0).sequence == 2


def test_latest_frame_buffer_close_rejects_publish_and_unblocks_empty_take():
    buffer = LatestFrameBuffer()
    buffer.close()
    assert buffer.take(timeout=0) is None
    assert not buffer.publish(frame(1))


def test_latest_frame_buffer_delivers_frame_after_close():
    buffer = LatestFrameBuffer()
    assert buffer.publish(frame(1))
    buffer.close()
    assert buffer.take(timeout=0).sequence == 1
    assert buffer.take(timeout=0) is None


def test_latest_frame_buffer_rejects_negative_timeout():
    with pytest.raises(ValueError, match="timeout"):
        LatestFrameBuffer().take(timeout=-0.1)
