# AirKey Vision workspace guidance

The native application starts at `main.py`. Read [architecture](ARCHITECTURE.md) before changing the OpenCV capture, MediaPipe Solutions Hands graph, Euclidean distance thresholds or Pynput dispatch. The dashboard at `site/index.html` is static project documentation.

Use the local Python environment and run the checks in [testing](TESTING.md). Keep camera and system keyboard output mocked in automated runs. For camera checks, confirm OS permission and use a blank desktop target. Keep original frames, personal assets, secrets and logs out of Git. Preserve the QWERTY layout, dark palette and source attribution.

For web changes, verify canonical and social image URLs against the Pages project path and run `python scripts/validate_site.py`. For docs, run `python scripts/audit_docs.py` and review its coverage output. See [deployment](DEPLOYMENT.md) for publication and exact-SHA verification. Record unresolved findings and hardware limits before calling a release stable.
