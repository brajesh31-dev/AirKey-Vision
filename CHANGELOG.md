# Changelog

## Unreleased

- Retain the original OpenCV, MediaPipe Hands and Pynput desktop pipeline under the AirKey Vision name.
- Pair character presses and releases through Pynput taps and remove typed-character console logging.
- Check camera startup and capture failures, support camera selection, and clean up native resources on exit.
- Fit the existing QWERTY geometry to camera frames while sharing coordinates between drawing and hit-testing.
- Rearm from a visible separation off-key and preserve the gesture lock through tracking loss.
- Add desktop regression tests and separate documentation with local metadata and asset checks.
