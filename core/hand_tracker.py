"""Local single-hand tracking using the supported MediaPipe Tasks API."""

from math import isfinite
from pathlib import Path
from time import monotonic_ns

import cv2
import mediapipe as mp
from mediapipe.tasks.python.vision.hand_landmarker import HandLandmarksConnections


DEFAULT_MODEL = Path(__file__).resolve().parents[1] / "models" / "hand_landmarker.task"


class HandTracker:
    def __init__(self, model_path=None):
        model = Path(model_path).expanduser() if model_path is not None else DEFAULT_MODEL
        if not model.is_file():
            raise FileNotFoundError(
                "Hand Landmarker model not found. Place the official .task file in "
                "models/hand_landmarker.task or pass --model PATH."
            )
        self._last_ms = -1
        vision = mp.tasks.vision
        options = vision.HandLandmarkerOptions(
            base_options=mp.tasks.BaseOptions(model_asset_path=str(model)),
            running_mode=vision.RunningMode.VIDEO,
            num_hands=1,
            min_hand_detection_confidence=0.7,
            min_tracking_confidence=0.7,
        )
        self.hands = vision.HandLandmarker.create_from_options(options)

    def close(self):
        self.hands.close()

    def process(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        timestamp = max(self._last_ms + 1, monotonic_ns() // 1_000_000)
        self._last_ms = timestamp
        return self.hands.detect_for_video(image, timestamp)

    def draw(self, frame, hand_landmarks):
        height, width = frame.shape[:2]
        points = []
        for landmark in hand_landmarks:
            x, y = landmark.x, landmark.y
            if x is None or y is None or not (isfinite(x) and isfinite(y)):
                points.append(None)
                continue
            points.append((
                min(width - 1, max(0, int(x * width))),
                min(height - 1, max(0, int(y * height))),
            ))
        for connection in HandLandmarksConnections.HAND_CONNECTIONS:
            if max(connection.start, connection.end) >= len(points):
                continue
            a, b = points[connection.start], points[connection.end]
            if a is not None and b is not None:
                cv2.line(frame, a, b, (224, 224, 224), 2, cv2.LINE_AA)
        for point in points:
            if point is not None:
                cv2.circle(frame, point, 3, (224, 224, 224), -1, cv2.LINE_AA)
                cv2.circle(frame, point, 2, (0, 0, 255), -1, cv2.LINE_AA)
