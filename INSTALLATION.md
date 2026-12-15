# Installation and troubleshooting

## Choose a desktop session

Use 64-bit Python 3.11, a usable local webcam and a graphical desktop. The application uses MediaPipe Tasks Hand Landmarker. Install the OpenCV contrib wheel only. A second OpenCV wheel can overwrite the same `cv2` files, and headless builds cannot display the application window.

## Obtain the local model

Download the [official Hand Landmarker model](https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task) from Google
and save it as `models/hand_landmarker.task` under the workspace, or pass
`--model PATH`. The model is a separately obtained dependency, not part of the
repository or its software license. The app does not download a model, send
frames to a service, or use the browser to access a camera.

### Windows

Use `py -3.11 -m venv .venv` and run `.venv\Scripts\python.exe -m pip install -r requirements.txt`. In Privacy & security settings, enable camera access for desktop apps. Run `.venv\Scripts\python.exe main.py`. Keep the destination editor at the same privilege level as the Python process.

### Linux

Use `python3.11 -m venv .venv` and run `.venv/bin/python -m pip install -r requirements.txt` under a graphical X11 session. The native packages need graphical runtime libraries even when inference runs on CPU. On current Ubuntu, CI installs `libgl1`, `libegl1`, `libgles2` and `libglib2.0-0t64`. Other distributions may package these libraries under different names. A Wayland session may restrict synthetic input or limit it to XWayland windows. Keep permissions scoped to the desktop user and camera device.

### macOS

Use `python3.11 -m venv .venv` and run `.venv/bin/python -m pip install -r requirements.txt` from a local Terminal. Confirm wheel availability for the interpreter architecture. Grant Camera and Accessibility permission to the host process as requested by macOS. Linux and macOS interactive behavior requires hardware verification.

## Diagnose failures

| Symptom | What to check |
| --- | --- |
| Camera cannot open | Close video calls and browser tabs using it. Confirm OS camera permission and try `--camera 1` for a secondary device. |
| Camera opens and read fails | Reconnect the camera, confirm video in the system camera app, then relaunch AirKey Vision. |
| Hand Landmarker model not found | Place the official file in `models/hand_landmarker.task`, or pass `--model PATH`. If the module lacks `tasks`, activate the pinned environment and run `python -m pip check`. |
| GUI backend fails | Check that only the contrib wheel is installed and that the process runs in a display session. |
| Letters fail to arrive | Focus a blank local editor, check input permissions, and verify the index-tip hover highlight before pinching. |
| Gestures repeat or never rearm | Verify fingertip separation exceeds 50 pixels with the hand visible. Improve lighting and adjust camera distance. |
| Layout is hard to read | Use a higher capture resolution or a larger desktop display. The fit preserves key proportions. |

Run `python -m pip check` after installation. Compare errors against [testing](TESTING.md) before reporting them.
