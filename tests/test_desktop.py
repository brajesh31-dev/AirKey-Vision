"""Brajesh's regression tests for the desktop interaction pipeline."""

import sys
from types import SimpleNamespace
from unittest.mock import Mock

import cv2
import numpy as np
import pytest

import main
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


def test_tracker():
    tracker = HandTracker()
    try:
        image = np.zeros((240, 320, 3), dtype=np.uint8)
        assert tracker.process(image).multi_hand_landmarks is None
        image[0, 0] = [3, 5, 7]
        original_process = tracker.hands.process
        tracker.hands.process = Mock()
        tracker.process(image)
        rgb = tracker.hands.process.call_args.args[0]
        assert rgb[0, 0].tolist() == [7, 5, 3]
        tracker.hands.process = original_process
    finally:
        tracker.close()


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
        return SimpleNamespace(multi_hand_landmarks=[SimpleNamespace(landmark=points)])

    desktop.tracker.process.side_effect = [
        hand_at("Q", 5), SimpleNamespace(multi_hand_landmarks=None),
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
        return SimpleNamespace(multi_hand_landmarks=[SimpleNamespace(landmark=points)])

    desktop.tracker.process.side_effect = [
        result_at(30, 50, 4),
        result_at(30, 120, 4),
        result_at(70, 50, 60),
        result_at(30, 120, 4),
    ]
    desktop.wait.side_effect = [0, 0, 0, 27]
    assert main.main() == 0
    desktop.keyboard.tap.assert_called_once_with("q")
