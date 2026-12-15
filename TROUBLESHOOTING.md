# Troubleshooting the desktop app

## Camera opens in another app only

Close programs using the camera, check camera permissions for desktop apps, and run `python main.py --camera 0`. A USB or virtual camera may be exposed at another index. Test one process at a time. If camera initialization succeeds but frame acquisition fails, reconnect the device and rerun the app.

## MediaPipe or OpenCV cannot import

Activate the project environment. Run `python -m pip check` and `python -m pip show mediapipe opencv-contrib-python`. The pinned MediaPipe build provides Hand Landmarker through Tasks. Check that the official local model exists at `models/hand_landmarker.task`, or pass `--model PATH`. Install one OpenCV wheel because its variants share the `cv2` import. See [installation](INSTALLATION.md) for graphical backend requirements.

## The highlight moves but text does not appear

Focus a blank editor, then open your fingers wide enough to reset the pinch. Hover inside a letter and pinch once. If the editor receives nothing, check platform permissions. macOS may require Accessibility access for the terminal host, and Wayland can restrict synthetic typing.

## Keys and fingertips are hard to align

Start with one visible hand and front lighting. Move slowly across a key, then test its interior while pinching. Border pixels and gaps do not select keys. Low-resolution captures scale down the overlay, and moving the hand toward or away from the camera changes apparent fingertip separation. See [camera and hand tracking](docs/computer-vision/README.md).

## The app needs to stop

Give focus to the OpenCV window, then press Escape. Ctrl+C in the launching terminal also interrupts the app. If the camera indicator remains on after exit, check other camera clients before opening another AirKey Vision session.

When asking for help, include the exact symptom and the first check that failed. See [support](SUPPORT.md).
