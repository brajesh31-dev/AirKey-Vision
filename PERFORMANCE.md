# Performance and measurement

AirKey Vision's loop runs in sequence. It reads a frame, mirrors it, converts BGR to RGB, runs MediaPipe Hands, evaluates the gesture, draws the keyboard and landmarks, and services OpenCV window events. Camera buffering and display scheduling can affect responsiveness even when the computation per frame is fast.

## Compare two revisions

1. Record the OS, CPU, camera and frame dimensions, exact Git revision, and versions from `python -m pip list`.
2. Keep lighting, camera distance, and active applications consistent.
3. Compare separate idle and hand-visible runs. Model tracking work can vary between them.
4. Use `python -m cProfile -s cumulative main.py` to identify aggregate costs. Exit with Escape to produce the profile output.
5. For timing individual stages in a local experiment, use `time.perf_counter()` around the stages. Discard warm-up samples and report the median and tail latency with the sample count.
6. Test practical response by typing into a blank editor. Keep trial text and footage out of committed artifacts.

A profile can identify Python-side or synchronous native call time. It does not capture the full physical pinch-to-display delay. A camera at a different resolution changes processing cost, key scale, and the apparent distance between tips. See [testing](TESTING.md) and [configuration](CONFIGURATION.md).
