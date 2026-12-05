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
