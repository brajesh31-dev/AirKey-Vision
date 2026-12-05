# Contribution and provenance report

The incoming workspace contained eight files. The preserved backup records SHA-256 values. Git blob identities for all eight match a previously published snapshot. The pre-rewrite history is preserved in a local recovery bundle. The published branch starts with the first enhancement commit, with its recorded date and author. The available VS Code local history had no matching records, and no additional historical commits were recovered.

| Area | Inherited work | Current changes |
| --- | --- | --- |
| Camera and frame processing | OpenCV camera, mirrored frames and dark overlay | Startup and frame checks, CLI camera index and lifecycle cleanup |
| MediaPipe | Legacy Solutions graph, one hand, 0.7 detection and tracking settings | Explicit graph close |
| Gesture | Thumb/index distance and 40/50-pixel hysteresis | Evaluate separation off-key and retain lock during tracking loss |
| Keyboard | QWERTY geometry, colors and strict hit-testing | Fit geometry to frame dimensions, share hitboxes and render positions |
| Input | Pynput system input to the focused target | Use taps and remove typed-character logging |
| Distribution | Python application and original README attribution | Local tests, documentation, separate website and publication workflows |

Current maintainer attribution is recorded in [authors](AUTHORS.md). The project publication hold covers upstream source and derivative files. The independently original static site materials have a scoped MIT license. See the [deployment guide](DEPLOYMENT.md) for the readiness checks that remain outstanding.
