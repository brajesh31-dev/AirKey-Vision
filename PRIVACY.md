# Privacy

## Camera frames and landmarks

The desktop app opens the chosen camera when launched. OpenCV reads frames into process memory, mirrors them, and hands a converted RGB frame to MediaPipe. The display shows a dark keyboard canvas and detected hand landmarks. The runtime code has no recorder, frame uploader, or tracking telemetry.

A hand skeleton can still convey movement or presence. Review any screenshot or screen recording before sharing it and obtain consent from anyone whose image or motion appears. The checked-in desktop screenshot shows the idle keyboard without visible landmarks.

## Keyboard output

A selected gesture sends one letter or space through Pynput to the focused application. AirKey Vision does not read physical keystrokes or keep a character log. The operating system and focused application control what happens to the input after delivery. Use a blank local editor for testing.

## Website and external services

The static site serves documentation and has a copy button for its setup commands. Following external profile links, downloading dependencies, and browsing GitHub Pages may disclose ordinary request metadata to the respective services. The desktop camera and keyboard loop does not depend on the site or a CDN.

## Reporting

Share Python version, OS, revision, frame dimensions, and sanitized error text. Keep private footage, chat content, passwords, and access tokens out of public issues. See [support](SUPPORT.md) and [security](SECURITY.md).

## What crosses each boundary

| Boundary | Data involved | Who controls it |
| --- | --- | --- |
| Camera to desktop process | Video frames and in-memory landmark estimates | The local OS and AirKey Vision while the app runs |
| Desktop process to screen | Keyboard layout, hover highlight, and the derived hand skeleton | The app renders it; screen-sharing and recording tools may independently capture it |
| Desktop process to focused app | A lowercase letter or space on a completed pinch | The operating system dispatches it; the recipient application decides what to store, sync or transmit |
| Model and package setup | Package downloads and the separately downloaded model file | The external package/model providers receive the download requests; inference itself uses the local file |
| Browser and project site | Standard page requests and user-triggered links | GitHub Pages and any sites reached by following links; no camera input is needed to read the site |

## Before sharing a reproduction

Reproduce with a blank local editor and non-sensitive sample text. For gesture-state reports, prefer a short description, camera dimensions, and whether the highlight or pinch reset was visible. If a frame is necessary, inspect the entire window and crop to the keyboard layout without unrelated apps or people. Don't attach the model, raw camera frames, input history, full environment dumps or videos of someone who hasn't agreed to share them. Report suspected exposure privately via [SECURITY.md](SECURITY.md).
