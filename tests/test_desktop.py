"""Brajesh's regression tests for the desktop interaction pipeline."""

import sys
from types import SimpleNamespace
from unittest.mock import Mock

import cv2
import mediapipe as mp
import numpy as np
import pytest

import main
from core import hand_tracker
from core.gesture import Gesture
from core.hand_tracker import HandTracker
from ui.keyboard_ui import draw_keyboard, get_hovered_key, keyboard_positions


def test_gesture_boundaries():
    gesture = Gesture()
    assert not gesture.detect_click((0, 0), (24, 32))
    assert gesture.detect_click((0, 0), (23, 32))
    assert not gesture.detect_click((0, 0), (0, 0))
    assert not gesture.detect_click((0, 0), (30, 40))
    assert not gesture.detect_click((0, 0), (0, 0))
    assert not gesture.detect_click((0, 0), (0, 51))
    assert gesture.detect_click((0, 0), (0, 0))


@pytest.mark.parametrize("width,height", [(320, 240), (640, 480), (1280, 720), (1920, 1080)])
def test_layout(width, height):
    frame = np.zeros((height, width, 3), dtype=np.uint8)
    positions = draw_keyboard(frame, "Q")
    assert positions == keyboard_positions(frame.shape)
    assert "".join(position[0] for position in positions) == "QWERTYUIOPASDFGHJKLZXCVBNMSPACE"
    for label, x, y, w, h in positions:
        assert 0 <= x < x + w < width
        assert 0 <= y < y + h < height
        assert get_hovered_key(x + w // 2, y + h // 2, positions) == label
        assert get_hovered_key(x, y, positions) is None
    if width == 1920:
        assert positions[-1] == ("SPACE", 965, 490, 525, 120)


def test_tracker_uses_rgb_frames_and_strictly_increasing_video_time(tmp_path, monkeypatch):
    model = tmp_path / "fixture.task"
    model.write_bytes(b"Only a path fixture; mocked provider")
    provider = Mock()
    provider.detect_for_video.return_value = SimpleNamespace(hand_landmarks=[])
    factory = Mock(return_value=provider)
    monkeypatch.setattr(mp.tasks.vision.HandLandmarker, "create_from_options", factory)
    monkeypatch.setattr(mp, "Image", SimpleNamespace)
    monkeypatch.setattr(hand_tracker, "monotonic_ns", lambda: 10_000_000)
    tracker = HandTracker(model)
    try:
        frame = np.zeros((240, 320, 3), dtype=np.uint8)
        frame[0, 0] = [3, 5, 7]
        assert tracker.process(frame).hand_landmarks == []
        tracker.process(frame)
        options = factory.call_args.args[0]
        assert options.running_mode == mp.tasks.vision.RunningMode.VIDEO
        assert options.num_hands == 1
        first, second = provider.detect_for_video.call_args_list
        assert first.args[0].image_format == mp.ImageFormat.SRGB
        assert first.args[0].data[0, 0].tolist() == [7, 5, 3]
        assert (first.args[1], second.args[1]) == (10, 11)
        landmarks = [SimpleNamespace(x=0.5, y=0.5) for _ in range(21)]
        tracker.draw(frame, landmarks)
        assert frame[120, 160].any()
    finally:
        tracker.close()
    provider.close.assert_called_once()


def test_missing_local_model_has_actionable_error(tmp_path):
    with pytest.raises(FileNotFoundError, match="--model PATH"):
        HandTracker(tmp_path / "missing.task")


@pytest.fixture
def desktop(monkeypatch):
    fake = Mock()
    fake.camera.isOpened.return_value = True
    fake.camera.read.side_effect = lambda: (True, np.zeros((480, 640, 3), dtype=np.uint8))
    monkeypatch.setattr(cv2, "VideoCapture", Mock(return_value=fake.camera))
    monkeypatch.setattr(cv2, "destroyAllWindows", fake.destroy)
    monkeypatch.setattr(cv2, "imshow", fake.imshow)
    monkeypatch.setattr(cv2, "waitKey", fake.wait)
    monkeypatch.setattr(main, "HandTracker", Mock(return_value=fake.tracker))
    monkeypatch.setitem(
        sys.modules, "pynput.keyboard",
        SimpleNamespace(Controller=Mock(return_value=fake.keyboard)),
    )
    return fake


def test_camera_open_failure(desktop):
    desktop.camera.isOpened.return_value = False
    assert main.main(2) == 1
    desktop.camera.release.assert_called_once()
    main.HandTracker.assert_not_called()


def test_bad_frame(desktop):
    desktop.camera.read.side_effect = None
    desktop.camera.read.return_value = (False, None)
    assert main.main() == 1
    desktop.camera.release.assert_called_once()
    desktop.tracker.close.assert_called_once()
    desktop.destroy.assert_called_once()


def test_interruption(desktop):
    desktop.tracker.process.side_effect = KeyboardInterrupt
    assert main.main() == 130
    desktop.camera.release.assert_called_once()
    desktop.tracker.close.assert_called_once()
    desktop.destroy.assert_called_once()


def test_exception_cleanup(desktop):
    desktop.tracker.process.side_effect = RuntimeError("test")
    with pytest.raises(RuntimeError, match="test"):
        main.main()
    desktop.camera.release.assert_called_once()
    desktop.tracker.close.assert_called_once()
    desktop.destroy.assert_called_once()


def test_typing_and_tracking_loss(desktop):
    def hand_at(key, distance):
        _, x, y, w, h = next(
            box for box in keyboard_positions((480, 640)) if box[0] == key
        )
        ix, iy = x + w // 2 + 0.25, y + h // 2 + 0.25
        points = [None] * 9
        points[4] = SimpleNamespace(x=(ix - distance) / 640, y=iy / 480)
        points[8] = SimpleNamespace(x=ix / 640, y=iy / 480)
        return SimpleNamespace(hand_landmarks=[points])

    desktop.tracker.process.side_effect = [
        hand_at("Q", 5), SimpleNamespace(hand_landmarks=[]),
        hand_at("SPACE", 5), hand_at("SPACE", 55), hand_at("SPACE", 5),
    ]
    desktop.wait.side_effect = [0] * 4 + [27]
    assert main.main() == 0
    assert [call.args for call in desktop.keyboard.tap.call_args_list] == [("q",), (" ",)]
    assert desktop.imshow.call_args.args[0] == "AirKey Vision"
    desktop.camera.release.assert_called_once()
    desktop.tracker.close.assert_called_once()
    desktop.destroy.assert_called_once()


def test_pinch_started_off_key_cannot_type_until_rearmed(desktop):
    def result_at(ix, iy, distance):
        points = [None] * 9
        points[4] = SimpleNamespace(x=(ix - distance) / 640, y=iy / 480)
        points[8] = SimpleNamespace(x=ix / 640, y=iy / 480)
        return SimpleNamespace(hand_landmarks=[points])

    desktop.tracker.process.side_effect = [
        result_at(30, 50, 4),
        result_at(30, 120, 4),
        result_at(70, 50, 60),
        result_at(30, 120, 4),
    ]
    desktop.wait.side_effect = [0, 0, 0, 27]
    assert main.main() == 0
    desktop.keyboard.tap.assert_called_once_with("q")
