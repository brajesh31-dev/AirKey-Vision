# Camera, frames and hand tracking

- [Camera session](#camera-session)
- [Frame transforms](#frame-transforms)
- [Hand graph settings](#hand-graph-settings)
- [Coordinate mapping](#coordinate-mapping)
- [Diagnostic procedure](#diagnostic-procedure)

## Camera session

`main.py` opens the camera index supplied on the command line. OpenCV selects the platform video backend and capture format. The requested index refers to a device as enumerated by that backend. It can change when a USB camera is connected, a virtual camera is installed or a driver is updated.

Camera initialization and frame acquisition are separate checks. An open device can still fail to produce a frame after a driver or cable failure. `cap.read()` must return a true flag and an array with pixels. On failure, the session reports the selected index and exits through the registered cleanup callbacks.

| Stage | Owner | Failure evidence |
| --- | --- | --- |
| Device discovery and open | OpenCV and the OS | `cap.isOpened()` is false |
| Frame acquisition | OpenCV camera backend | `ok` is false or the frame is empty |
| Color conversion | OpenCV | Invalid input shape or conversion error |
| Inference | MediaPipe Tasks Hand Landmarker | Empty landmark result, or a model initialization or inference error |
| Presentation | OpenCV HighGUI | A missing graphical session or GUI backend error |
| Character dispatch | Pynput and the OS | A capable gesture responds in the overlay but the focused editor receives no key |

The camera is started after the module entry point runs. Importing the module for tests leaves the camera closed. `--camera` defaults to 0, with other nonnegative values available when the system has multiple sources.

## Frame transforms

The backend supplies an H×W×3 BGR image. Horizontal flipping preserves width and height and swaps left with right, so pointing feels like a mirror. A point with x coordinate 20 in a 640-pixel input moves to x=619 after flipping. MediaPipe sees the mirrored convention, and the overlay uses coordinates from that same convention.

`HandTracker.process(frame)` produces an RGB image using OpenCV's channel-order transform. For a BGR pixel `[3, 5, 7]` the graph receives `[7, 5, 3]`. The original BGR array then serves as the drawing canvas. Before drawing, `frame[:] = BG_COLOR` overwrites its pixel values. Readable labels, borders and landmarks are drawn after that fill.

```mermaid
flowchart LR
    C[Camera BGR frame] --> F[Horizontal mirror]
    F --> R[Convert BGR to RGB]
    R --> H[Local Hand Landmarker]
    H --> P[Normalized tip coordinates]
    F --> B[Fill BGR canvas]
    P --> D[Draw keyboard and landmarks]
    B --> D
```

## Hand graph settings

`core/hand_tracker.py` opens one Tasks Hand Landmarker per desktop session in video mode. It keeps `num_hands=1` and both detection and tracking confidence settings at 0.7. Frames are converted BGR to RGB and receive strictly increasing millisecond timestamps. Performance depends on the model, input dimensions and host hardware. These thresholds are graph settings and do not represent validated user-facing accuracy.

The landmarker is constructed once to avoid repeated initialization on every frame. The model is never fetched by the application. If the selected file is missing or unreadable, see [model setup](../../INSTALLATION.md#obtain-the-local-model) rather than changing gesture thresholds. `process(frame)` returns MediaPipe's result object. `draw(frame, hand_landmarks)` sends a detected hand and the built-in connection set to the drawing utility. `close()` closes the graph even when the frame loop exits early. A missing hand leaves the camera session active and skips the gesture branch.

The supported Tasks SDK takes a separate local model. The two fingertip landmark indices, pixel mapping, keyboard layout and pinch thresholds remain unchanged. Synthetic tests check framing, timestamp ordering, resource cleanup and the keyboard interaction; do not interpret them as physical-camera validation. See the [official Tasks guide](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker?tab=Python).

## Coordinate mapping

The tracker supplies normalized x and y axes. The app reads the thumb tip at index 4 and index fingertip at index 8. A normalized x of 0.5 converts to x=320 for a 640-wide frame. A normalized y of 0.25 converts to y=120 for a 480-high frame. Those coordinates are relative to the entire canvas. Key coordinates have already been fitted to the same width and height.

A normalized value of exactly 1 can convert to the width or height, one beyond the last addressable pixel. AirKey Vision performs a geometry query on the fingertip and excludes outer edges and gaps. The rendering pipeline does not use landmark values as array indices. The gesture distance is 2D; relative depth is unused.

## Diagnostic procedure

1. Confirm the operating system camera app can open the intended device and close that app.
2. Launch AirKey Vision without pointing at a keyboard target. Check that the empty keyboard renders at the observed dimensions.
3. Place a single hand in view with fingertips visible. Check that the drawn tips nest within the hand skeleton connections as your fingers move.
4. Move the index tip across a key and then into the gap. The highlight should follow on-key motion and clear in a gap.
5. Test in a blank local editor. Repeat under the lighting and camera distance typical of your setup.
6. Move the hand briefly out of view during a held pinch. When the hand returns, hold position to check that no new key is sent until there is clear separation.
7. Exit and check that the camera indicator turns off.

When filing a compatibility report, include backend, camera dimensions, operating system and dependency versions. A synthetic shape or sampled tip coordinates can communicate geometry failures without including a person or camera recording. See [platform setup](../../INSTALLATION.md) and [testing](../../TESTING.md).
