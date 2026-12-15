# AirKey Vision

![AirKey Vision: gesture-controlled desktop keyboard](site/assets/banner.svg)

**Point at a key. Pinch once to type it. Separate your fingers to rearm.**

AirKey Vision is a native Python desktop application. It turns a webcam and a small, on-screen QWERTY layout into a touchless way to type lowercase letters and spaces. OpenCV captures and renders frames, MediaPipe Tasks estimates the hand landmarks on-device, and Pynput delivers the intended key to the focused desktop application.

[🌐 Project site](https://brajesh31-dev.github.io/AirKey-Vision/) · [📚 Documentation](docs/README.md) · [🛠 GitHub Actions](https://github.com/brajesh31-dev/AirKey-Vision/actions) · [⚖️ License](LICENSE)

## Contents

- [See the desktop keyboard](#see-the-desktop-keyboard)
- [Quick start](#quick-start)
- [Use the keyboard](#use-the-keyboard)
- [How it works](#how-it-works)
- [Privacy and accessibility](#privacy-and-accessibility)
- [Verification](#verification)
- [Project guides](#project-guides)
- [Attribution and distribution](#attribution-and-distribution)

## See the desktop keyboard

![Idle AirKey Vision desktop window at 640 × 480, showing three QWERTY rows and a SPACE key](site/assets/desktop-640.png)

This is the existing native application capture, not a mock-up. It shows the idle layout without visible landmarks. Keyboard injection was mocked for the capture. The **project site is a documentation preview**, not an in-browser keyboard; it does not request webcam access.

## Quick start

Use 64-bit **Python 3.11**, a graphical desktop session and a webcam. Install the pinned dependencies in a new virtual environment. The OpenCV contrib package already provides `cv2`; don't install another OpenCV distribution into the same environment.

| Platform | Create the environment | Install and check |
| --- | --- | --- |
| Windows | `py -3.11 -m venv .venv` | `.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| Linux or macOS | `python3.11 -m venv .venv` | `.venv/bin/python -m pip install -r requirements.txt` |

1. Obtain Google's official **Hand Landmarker** model separately using the link in [installation](INSTALLATION.md#obtain-the-local-model). Save it as `models/hand_landmarker.task` in the checkout, or pass `--model PATH`. The model is not bundled or downloaded at runtime.
2. Follow the [platform setup](INSTALLATION.md) for display libraries, camera access and desktop input permissions. Keep the application and the target editor in the same interactive session; don't run AirKey Vision as administrator or root to work around an input permission problem.
3. With your virtual environment active, run `python -m pip check` and then `python main.py`. Alternatively use the same virtual-environment executable shown above instead of `python`. A second camera can be selected with `python main.py --camera 1`.

## Use the keyboard

1. Put the AirKey Vision window alongside a **blank local editor**, then focus the editor. Desktop input goes to whichever app has focus at the moment of the pinch.
2. Point with your index finger. The yellow key highlight confirms a valid hit before you pinch. Gaps and key borders do not select a key.
3. Bring thumb and index fingertip together once, then visibly separate them before aiming at another key. A held pinch does not repeat.
4. Use SPACE to enter a normal space. Refocus the AirKey window and press Escape to quit, or press Ctrl+C in its launching terminal.

**If a pinch seems stuck:** show your open hand clearly, then select again. A no-hand frame does not clear a locked pinch. Pixel distances also change with resolution and camera placement; [calibration and troubleshooting](TROUBLESHOOTING.md) describe how to isolate an aiming problem from a desktop permission problem.

## How it works

```mermaid
flowchart LR
    A[Webcam frame] --> B[Mirror and convert to RGB]
    B --> C[Local Hand Landmarker]
    C --> D[Resolve hover and pinch]
    D --> E{Armed pinch on key?}
    E -->|Yes| F[Send one letter or space]
    D --> G[Render keyboard and landmarks]
```

| Layer | What it owns |
| --- | --- |
| `main.py` | Camera and window lifecycle, frame routing and focused-app output |
| `core/hand_tracker.py` | Official Tasks video-mode inference, frame timestamps and skeleton overlay |
| `core/gesture.py` | Strict pinch and release thresholds; no repeated output while held |
| `ui/keyboard_ui.py` | Responsive geometry, visual feedback and shared hit-testing bounds |
| `utils/config.py` | Gesture thresholds, layout constants and colors |

The [architecture guide](ARCHITECTURE.md) explains coordinate mapping and the state machine. The [configuration reference](CONFIGURATION.md) documents which constants control scale and calibration.

## Privacy and accessibility

The desktop frame loop uses local camera data; the rendered window replaces raw pixels with the keyboard background before drawing landmarks. The app does not upload or record frames. Desktop input leaves AirKey Vision at delivery, so the target application controls what is stored or shared. Keep the first trial in an offline scratch editor and read the [privacy guide](PRIVACY.md) before sharing captures.

The yellow highlight and visible gap between keys provide aiming feedback, but the prototype still requires pointing and pinching in view of a camera. It is not a replacement for an OS accessibility keyboard, and this repository does not claim universal motor or hardware compatibility. See [accessibility](ACCESSIBILITY.md) for alternatives and reporting guidance.

## Verification

| Evidence | What it does and does not verify |
| --- | --- |
| Windows and Ubuntu CI | Installs dependencies and checks application logic, docs and static assets. Camera, window input and system typing are mocked where needed. |
| Ubuntu model fixture | Verifies a pinned official model checksum, starts the native runtime and checks blank-frame behavior without a camera. It does not establish real-world accuracy. |
| Pages build | Packages only the static site and excludes the model and Python source from the web artifact. |
| Dependency audit and CodeQL | Surfaces known advisory and source-analysis results. It does not replace hardware verification or prove publication rights. |

[Testing commands](TESTING.md) · [CI runs](https://github.com/brajesh31-dev/AirKey-Vision/actions/workflows/ci.yml) · [CodeQL runs](https://github.com/brajesh31-dev/AirKey-Vision/actions/workflows/codeql.yml)

<!-- live-status:start -->
- Repository — 0 stars, 0 forks.
- Documentation — 28 Markdown files. Local link and metadata checks run in CI.
- Python tests and documentation validation — [success, success](https://github.com/brajesh31-dev/AirKey-Vision/actions/runs/47565876831) at `64e5d472d46b`.
- Dependency audit — [failure](https://github.com/brajesh31-dev/AirKey-Vision/actions/runs/47565876831) at `64e5d472d46b`.
- Latest published release — No release reported.
- GitHub Pages — [Project site](https://brajesh31-dev.github.io/AirKey-Vision/) · [success](https://github.com/brajesh31-dev/AirKey-Vision/actions/runs/47565691896) at `e0fc6b7b084d`.
- CDN verification — No tagged release reported.
<!-- live-status:end -->

## Project guides

| I want to… | Start here |
| --- | --- |
| Install, grant permissions or fix input | [Installation](INSTALLATION.md) · [Troubleshooting](TROUBLESHOOTING.md) · [FAQ](FAQ.md) |
| Trace detection and gesture behavior | [Computer vision](docs/computer-vision/README.md) · [Keyboard and gestures](docs/keyboard/README.md) · [Architecture](ARCHITECTURE.md) |
| Run a focused change from start to finish | [Contributing](CONTRIBUTING.md) · [Testing](TESTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) |
| Report a usability or security issue | [Accessibility](ACCESSIBILITY.md) · [Support](SUPPORT.md) · [Security](SECURITY.md) |
| Verify packaging and ownership constraints | [Deployment](DEPLOYMENT.md) · [Authors](AUTHORS.md) · [Maintainers](MAINTAINERS.md) |

## Attribution and distribution

Maintained by [Brajesh Kumar](https://github.com/brajesh31-dev). See [Authors](AUTHORS.md) for the recorded attribution and unresolved ownership evidence, [MIT license](LICENSE) for the repository's current notice, and [deployment](DEPLOYMENT.md) for release prerequisites. The local Hand Landmarker model is obtained separately and is not covered by the repository's license. The static project site includes its own [license copy](site/LICENSE).
