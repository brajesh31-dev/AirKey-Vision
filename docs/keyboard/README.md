# Layout, pinch state and desktop keyboard input

- [Layout geometry](#layout-geometry)
- [Hit-testing](#hit-testing)
- [Pinch state](#pinch-state)
- [Desktop input](#desktop-input)

## Layout geometry

`ui/keyboard_ui.py` defines the three QWERTY rows. All rows start at the same left inset. A letter cell is 120×120 in the base coordinate system and the pitch is 135 pixels in both axes. A key begins at the configured start offsets plus the product of row or column index and pitch. For the first row, Q begins at (20, 220) and W begins at (155, 220). Their separation is a 15-pixel gap.

The SPACE key begins after seven letters on the third row. Its left x is `20 + 7 × 135 = 965`. Its width is `4 × 120 + 3 × 15 = 525`; the right edge is x=1490. The baseline bottom edge is y=610. Drawing the same base geometry directly into a 640×480 frame causes clipping on the right and at the bottom.

`keyboard_scale(shape)` selects the smaller of 1 and the available width and height ratios, leaving two pixels for the edge. `keyboard_positions(shape)` rounds the scaled endpoints. Using endpoint rounding keeps a rectangle's rendered and logical edges together. `draw_keyboard(frame, hover_key=None)` returns positions for tests and callers, fills rectangles, draws a contrast border and positions centered labels in the Hershey font. The scaled stroke has a one-pixel minimum.

## Hit-testing

`get_hovered_key(x, y, keys)` receives pixel coordinates and the rectangle tuples. It checks `left < x < left+width` and `top < y < top+height` in layout order. A point on a border yields no key. The returned label comes from the existing layout, so input conversion can treat all letters uniformly and handle SPACE explicitly.

At full size, (80, 280) sits inside Q and (140, 280) is on its right edge. At smaller camera sizes, use fitted rectangles from `keyboard_positions` before checking points. For a minimal probe, select the known label from returned positions and test its center, edge and adjacent gap separately.

## Pinch state

`core/gesture.py` computes `d = sqrt((ix - tx)^2 + (iy - ty)^2)`. A first pinch is accepted below 40 pixels when the state is armed. Once the click locks, the hand must visibly separate above 50 pixels. Equality at either boundary leaves the state unchanged. This hysteresis stabilizes the gesture when distance fluctuates around 40 pixels.

| Example | Prior state | New state | Key effect |
| --- | --- | --- | --- |
| 39 px over Q | Armed | Locked | Tap lowercase q |
| 40 px over Q | Armed | Armed | None |
| 39 px over W | Locked | Locked | None |
| 50 px | Locked | Locked | None |
| 51 px in a gap | Locked | Armed | None |
| 25 px in a gap | Armed | Locked | None |
| No hand | Locked | Locked | None |

The lock is set for a pinch anywhere on the canvas. Consequently, a user who moves a held pinch from a gap onto a key must reopen before typing. During tracking loss no coordinates are available and the lock retains its previous state. These choices favor one accepted tap per physical pinch. See [gesture regression checks](../../TESTING.md) and [camera calibration](../../CONFIGURATION.md).

## Desktop input

`main.py` uses `Controller.tap` on a lowercase one-character string for each letter, or on one literal space for SPACE. A tap performs an OS press and release pair. There is no global keyboard listener. The OS routes the tap to the active input target, so the camera window can remain visible beside the editor while the editor has focus. Users must refocus the OpenCV window for Escape processing.

```mermaid
flowchart TD
    A[Index tip on frame] --> B[Resolve hit target]
    C[Thumb and index separation] --> D[Update pinch lock]
    B --> E{Target and new pinch?}
    D --> E
    E -->|Yes| F[Choose lowercase letter or space]
    F --> G[Pynput press and release]
    G --> H[Focused desktop input target]
    E -->|No| I[Continue rendering]
```

Run tests with a fake controller before trying desktop injection. If a highlight moves but input is absent, check that separation first exceeded the reset threshold, then inspect editor focus and platform permission. On Wayland, focus may be correct while compositor policy blocks injection. On macOS, the Terminal host may need Accessibility permission. Avoid trying unrestricted privileges to compensate for a denied permission. See [installation](../../INSTALLATION.md) and [input privacy](../../SECURITY.md).
