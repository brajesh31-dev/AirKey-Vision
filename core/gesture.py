import math

from utils.config import CLICK_DISTANCE


class Gesture:
    def __init__(self):
        self.clicked = False

    def detect_click(self, thumb, index):
        distance = math.hypot(index[0] - thumb[0], index[1] - thumb[1])

        if distance < CLICK_DISTANCE and not self.clicked:
            self.clicked = True
            return True

        if distance > CLICK_DISTANCE + 10:
            self.clicked = False

        return False