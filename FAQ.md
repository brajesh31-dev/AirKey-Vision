# Frequently asked questions

## Where do letters appear?

Pynput sends a key tap to the focused desktop application. Open a blank editor beside the AirKey Vision window, focus the editor, and use the overlay to select a character. Refocus AirKey Vision before pressing Escape.

## Why does a second pinch fail to produce a letter?

The gesture stays locked until the thumb and index tip separate by more than 50 pixels while the hand is visible. A pinch that begins outside a key can also lock the gesture. Reopen your hand, point at a highlighted key, then pinch again. See [keyboard and gestures](docs/keyboard/README.md).

## Why do the keyboard keys look smaller on my camera?

AirKey Vision scales the complete layout down to fit the capture. A narrow frame also reduces the label and target size. A camera mode with more horizontal pixels leaves more room for the layout. See [configuration](CONFIGURATION.md).

## Can I use the project site to type?

The project site contains documentation and assets. Start the native Python application on a desktop session to access a camera and type. See [installation](INSTALLATION.md).

## Does the project save webcam footage or typed characters?

The app uses camera frames in memory and routes selected characters to the focused application. The focused application may save what it receives. See [privacy](PRIVACY.md).

## How do I switch cameras?

Run `python main.py --camera 1` to try the next enumerated camera. If the numbering has changed, verify the intended device in the operating system first.
