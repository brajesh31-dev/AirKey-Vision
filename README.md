# AirKey Vision

![AirKey Vision banner](site/assets/banner.svg)

**Gesture-Controlled Virtual Keyboard** · Type beyond touch.

AirKey Vision is a native Python virtual keyboard that uses OpenCV, MediaPipe Hand Tracking and Pynput for touchless typing. It demonstrates a small human-computer interaction pipeline by mapping the index fingertip to a QWERTY layout and using a thumb–index pinch to enter one character in the focused desktop application.

Maintained by Brajesh Kumar, also known online as Brajesh, brajesh31 and brajesh31-dev. [GitHub](https://github.com/brajesh31-dev) · [Portfolio](https://brajesh31.com) · [LinkedIn](https://www.linkedin.com/in/brajesh-kumar-9b58651a8) · [X](https://x.com/lord_Brajesh) · [YouTube](https://www.youtube.com/@lifebetweencommit)

## Contents

- [Quick start](#quick-start)
- [Use the keyboard](#use-the-keyboard)
- [Implementation](#implementation)
- [Verification](#verification)
- [Attribution and distribution](#attribution-and-distribution)

## Quick start

Use Python 3.11 and a desktop session with a webcam. Install into an isolated environment. The OpenCV contrib wheel provides the `cv2` module and satisfies MediaPipe's requirements.

```powershell
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe main.py
```

On Linux and macOS, use `python3.11 -m venv .venv` and `.venv/bin/python` for both commands. Read [installation and troubleshooting](INSTALLATION.md) for backend and permission details.

## Use the keyboard

1. Complete [local model and desktop setup](INSTALLATION.md), then close other programs holding the camera. Run `python main.py --camera 1` if the intended camera uses index 1.
2. Place the OpenCV window beside a blank local editor, then focus the editor. The injected key goes to the focused application.
3. Point the index fingertip at a key. Its yellow highlight indicates the current hit target.
4. Pinch your thumb and index fingertip together once, then separate them before selecting again. Letters are lowercase and SPACE inserts a normal space.
5. Focus the AirKey Vision window and press Escape to exit. Ctrl+C from the launching terminal also exits.

The dark display contains the rendered layout and hand landmarks. Raw camera pixels are replaced before display. Camera distance affects pixel-based pinch calibration, and tracking loss retains the click lock until a visible separation clears it.

![Real 640 by 480 AirKey Vision window frame with all keys visible](site/assets/desktop-640.png)

The captured application frame was generated with the integrated webcam and live MediaPipe processing. It shows the idle keyboard with no visible landmarks. Keyboard injection was mocked for the capture.

## Implementation

| Path | Responsibility |
| --- | --- |
| `main.py` | Camera session, frame loop, gesture-to-key routing and cleanup |
| `core/hand_tracker.py` | BGR-to-RGB conversion, MediaPipe Solutions Hands, landmark drawing |
| `core/gesture.py` | Euclidean distance, pinch lock and release hysteresis |
| `ui/keyboard_ui.py` | Responsive key layout, drawing and strict interior hit-testing |
| `utils/config.py` | Gesture threshold, base geometry and BGR palette |

Read the [architecture](ARCHITECTURE.md), [configuration reference](CONFIGURATION.md), and [documentation index](docs/README.md).

## Verification

See [testing](TESTING.md), [security and privacy](SECURITY.md), and [accessibility](ACCESSIBILITY.md). Automated desktop-path tests substitute the camera, GUI events and keyboard controller. Tests also exercise actual OpenCV drawing and MediaPipe processing with synthetic frames.

<!-- live-status:start -->
- Repository — 0 stars, 0 forks.
- Documentation — 28 Markdown files. Local link and metadata checks run in CI.
- Python tests and documentation validation — [success, success](https://github.com/brajesh31-dev/AirKey-Vision/actions/runs/47565876831) at `64e5d472d46b`.
- Dependency audit — [failure](https://github.com/brajesh31-dev/AirKey-Vision/actions/runs/47565876831) at `64e5d472d46b`.
- Latest published release — No release reported.
- GitHub Pages — [Project site](https://brajesh31-dev.github.io/AirKey-Vision/) · [success](https://github.com/brajesh31-dev/AirKey-Vision/actions/runs/47565691896) at `e0fc6b7b084d`.
- CDN verification — No tagged release reported.
<!-- live-status:end -->

## Attribution and distribution

Brajesh Kumar states that he is the sole author and owner of AirKey Vision. The matching upstream snapshot contains a conflicting attribution. See [provenance and ownership](AUTHORS.md) and [deployment and release status](DEPLOYMENT.md).

AirKey Vision is distributed under the [MIT License](LICENSE). The standalone website bundle includes a [copy of the license](site/LICENSE). See [support](SUPPORT.md), [troubleshooting](TROUBLESHOOTING.md), and the [project roadmap](ROADMAP.md).

The project website is a separate static documentation site. Desktop operation requires the Python application and a graphical session.
