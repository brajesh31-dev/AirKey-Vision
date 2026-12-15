# Configuration

`utils/config.py` supplies the base values below. Pixel lengths are defined before display fitting. OpenCV colors use BGR components in the range 0–255.

| Setting | Default | Active use |
| --- | --- | --- |
| `CLICK_DISTANCE` | 40 px | Strictly below this separation, an armed gesture fires. Strictly above 50 px, it rearms. Use positive values and retest both boundaries. |
| `KEY_W` | 120 px | Standard key width. Keep positive. |
| `KEY_H` | 120 px | Standard key height. Keep positive. |
| `KEY_GAP` | 15 px | Separation between keys. Keep nonnegative. |
| `START_X` | 20 px | Left inset. Keep nonnegative. |
| `START_Y` | 220 px | Top inset. Keep nonnegative. |
| `BG_COLOR` | (15, 15, 15) | Background drawn over the camera image. |
| `KEY_COLOR` | (45, 45, 45) | Normal key fill. |
| `KEY_BORDER` | (100, 100, 100) | Normal key outline. |
| `HOVER_COLOR` | (0, 200, 255) | Hover fill. The hover outline is locally set to white. |
| `TEXT_COLOR` | (240, 240, 240) | Key label color. |
| `PRESS_COLOR` | (0, 150, 200) | Reserved, currently unused. |

A baseline SPACE key begins at x=965 and is 525 px wide. The complete baseline extent is 1490×610. At 640×480 the width determines the scale, approximately 0.428, so the same layout fits without cropping. If you add or remove keys, revisit the fit bound and update layout tests.

`--camera N` selects a nonnegative OpenCV camera index and defaults to 0. The camera backend chooses capture format and resolution. The app fits that size and leaves the camera configuration unchanged.

`--model PATH` overrides the local model at `models/hand_landmarker.task`. The app does not download or bundle this file; see [installation](INSTALLATION.md).

To calibrate, use a fixed workstation position, verify hover first and then measure whether a natural pinch crosses both thresholds. Adjust `CLICK_DISTANCE` only if the camera setup repeatedly misses the desired transition. A smaller value means the fingertips must approach more closely. The ten-pixel hysteresis band remains fixed.
