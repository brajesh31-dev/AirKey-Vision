# Testing AirKey Vision

Run these in the project environment from the project root.

```sh
python -m pip install -r requirements-dev.txt
python -m pip check
python -m compileall -q main.py core ui utils tests
python -m ruff check main.py core ui utils tests
python -m pytest --cov=main --cov=core --cov=ui --cov=utils --cov-report=term-missing
python -m pip_audit
```

`tests/test_desktop.py` exercises the strict gesture boundaries, one-click hold behavior, layout at four camera sizes, rendered bounds, strict hit-testing, the Tasks adapter and its monotonic timestamp contract, BGR conversion, camera-open failure, failed frame reads, Escape, interrupted and exceptional cleanup, and one tap each for a lowercase letter and SPACE. Desktop orchestration uses mocked camera, GUI and keyboard objects. The tests retain click state through tracking loss. Separately, the Ubuntu workflow downloads the official model into the runner temporary directory, verifies its pinned SHA-256, and runs two blank frames through the actual video-mode landmarker. Windows runs the mocked integration checks; the hosted fixture is not a Windows webcam or real typing test.

For hardware validation, use a blank editor, move private information out of camera view, and start one application instance. Verify stable hover on corner keys, a single letter from a sustained pinch, separation and SPACE. Refocus AirKey Vision and press Escape. Check that the camera indicator turns off. If you capture a screenshot, obtain consent for any visible person and inspect the entire image before saving or distributing it. A synthetic frame test cannot establish camera performance or OS input delivery.

Profile with `python -m cProfile -s cumulative main.py` and end the session with Escape. Compare equal-duration sessions on the same camera and lighting setup. Capture delay, graph inference, drawing and GUI event polling all contribute to frame latency. Record resolution, operating system and dependency versions alongside any measurement.
