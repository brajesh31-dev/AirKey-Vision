# Application architecture

- [Session lifecycle](#session-lifecycle)
- [Computer vision](#computer-vision)
- [Gesture recognition](#gesture-recognition)
- [Keyboard rendering and dispatch](#keyboard-rendering-and-dispatch)

## Session lifecycle

`main.main(camera_index=0)` opens `cv2.VideoCapture`, then checks `isOpened()`. Controller and tracker initialization occur only after the camera opens. The loop checks the return flag, frame presence and frame size before reading any pixels. `ExitStack` attempts all registered cleanup callbacks even if an earlier callback raises. The camera is released after a startup failure, Escape, a failed frame, interruption or a processing exception. The MediaPipe graph and OpenCV windows are cleaned up when initialized.

Successful Escape returns 0, camera and handled desktop backend errors return 1, and Ctrl+C returns 130. Unexpected errors propagate with their tracebacks after cleanup.

```mermaid
flowchart TD
    A[Open camera] --> B{Camera ready?}
    B -->|No| J[Clean up and exit]
    B -->|Yes| C[Read frame]
    C --> D{Frame valid?}
    D -->|No| J
    D -->|Yes| E[Mirror and track the hand]
    E --> F[Resolve hover and pinch]
    F --> G[Render keys and landmarks]
    G --> H{Escape pressed?}
    H -->|Yes| J
    H -->|No| C
```

## Computer vision

`cv2.flip(frame, 1)` mirrors the webcam frame horizontally. `HandTracker.process(frame)` turns the resulting BGR array into RGB via `cv2.COLOR_BGR2RGB` and passes it to the MediaPipe Tasks Hand Landmarker in VIDEO mode using a local model file. The constructor configures one hand, detection confidence 0.7 and tracking confidence 0.7. Detection is used to locate a hand, and tracking maintains landmark estimates in subsequent frames. The values are model thresholds, so a confidence value alone is insufficient to establish real-world gesture accuracy.

`HandTracker` passes an SRGB MediaPipe image to `detect_for_video`. The timestamp is the larger of monotonic milliseconds and the previous timestamp plus one, so rapid frames never reuse a timestamp. The Tasks result supplies 21 normalized landmarks per detected hand. `main.py` selects IDs **4** (thumb tip) and **8** (index fingertip) and converts each coordinate using `int(x * width)` and `int(y * height)`. The origin is the upper-left of the mirrored frame, x increases rightward and y increases downward. Points outside the keyboard's key interiors cannot select a key. Landmark z is unused. `HandTracker.draw(frame, hand_landmarks)` draws the skeleton using MediaPipe's `HandLandmarksConnections.HAND_CONNECTIONS` once camera pixels have been cleared. `HandTracker.close()` closes the Tasks landmarker.

If the tracker loses the hand, no new geometry or gesture is evaluated. Poor lighting, occlusion, motion blur and changing camera distance can alter the inferred tip positions or cause tracking loss.

## Gesture recognition

`Gesture.__init__()` starts armed with `clicked = False`. `Gesture.detect_click(thumb, index)` accepts pixel-coordinate pairs and computes `math.hypot(ix - tx, iy - ty)`.

`d = sqrt((ix - tx)^2 + (iy - ty)^2)`

Here `ix, iy` are index-fingertip coordinates and `tx, ty` are thumb-tip coordinates. All four coordinates and the distance are in frame pixels. For example, a separation of (24, 32) has distance 40 and leaves the state unchanged. A distance of 39 can fire when armed. A distance of 50 leaves an existing lock in place, and 51 clears it without firing.

```mermaid
stateDiagram-v2
    [*] --> Armed
    Armed --> Locked: distance below 40
    Locked --> Armed: distance above 50
```

A held pinch locks before hit dispatch, even off-key. This lets the state rearm on a visible separation anywhere and prevents a pinch that started outside the keyboard from firing when moved onto a key. No-hand frames retain the previous state. These routing changes preserve the distance formula and thresholds.

## Keyboard rendering and dispatch

`keyboard_positions(shape)` generates tuples `(label, left, top, width, height)`. The three QWERTY rows begin at the same x coordinate. SPACE spans four key widths and three gaps. The baseline reaches x=1490 and y=610. `keyboard_scale(shape)` uniformly shrinks offsets, key bounds, font size and stroke when needed. Rounded rectangle endpoints define the bounds returned to hit-testing.

`draw_keyboard(frame, hover_key=None)` paints the geometry into the darker background, gives the hovered rectangle a yellow fill and white border, and positions the OpenCV Hershey text around the rectangle center. `get_hovered_key(x, y, keys)` uses strict comparisons, so edges and gaps select nothing. The index tip identifies the target, while the thumb contributes to pinch distance. `Controller.tap()` sends the compatible press and release pair to the OS for each accepted key.

See [configuration](CONFIGURATION.md) for colors and geometry and [testing](TESTING.md) for reproducible checks.

## Failure and verification boundaries

| Boundary | Invariant | Evidence |
| --- | --- | --- |
| Camera opening and reading | No tracker or keyboard events are processed until capture is open; failed frames exit without geometry calculations. | Mocked open/read failure and release tests. |
| Inference | The model is resolved from a local file; VIDEO timestamps must increase even for successive frames within one millisecond. | Unit checks and an official-model fixture on blank frames. |
| Geometry and display | Hit-testing and drawing share computed key rectangles; only the inner area is selectable. | Boundary probes and rendering at multiple frame sizes. |
| Input dispatch | A held pinch or no-hand frame never generates a second tap; the application does not choose the destination process. | Mocked key output; manual verification required for desktop permissions. |
| Static site | The public documentation site does not capture video, run MediaPipe or deliver keyboard events. | Site validation and Pages packaging checks. |

A blank inference fixture detects model and native-runtime regressions, but it cannot measure how often a real gesture is recognized. Compare [testing](TESTING.md) and [privacy](PRIVACY.md) before collecting any desktop evidence.
