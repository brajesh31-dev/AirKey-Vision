# Security and privacy

AirKey Vision accesses a selected webcam when the desktop entry point runs. Camera pixels are used in memory for MediaPipe inference, then the display frame is filled with the configured background and overlaid with landmarks. The application code contains no frame storage, image upload, typed-character logging, keyboard listener or background persistence. Dependency downloads and hosted documentation checks occur outside the application frame loop.

Pynput sends each accepted key to the focused desktop target. Test in a blank local editor. Refocus the OpenCV window and press Escape, or interrupt the process from its terminal, before switching to sensitive inputs. The app sends a tap for each accepted gesture and retains the gesture lock through tracking loss.

Use normal camera and accessibility permissions for the selected desktop process. On constrained Linux sessions, consult the display policy before switching to X11. Avoid elevated execution, automatic permission changes and permission bypasses. Use a fresh environment with one OpenCV wheel and run the dependency audit after dependency changes. Record findings separately from camera and OS compatibility results.

Report a suspected vulnerability privately to the maintainer via GitHub's private reporting feature if available. Include the affected revision, OS, Python and dependency versions, relevant behavior and impact. Exclude raw webcam frames, secrets and typed content. Verify the fix with synthetic frames and a mocked controller before attempting a controlled desktop reproduction.

The Windows dependency audit identified advisory PYSEC-2026-1805 in Protobuf 4.25.9. MediaPipe 0.10.21's package metadata requires Protobuf below 5. Patched versions reported by the audit exceed that range. Keep the finding visible in the dependency audit and evaluate an upstream compatibility fix before release.
