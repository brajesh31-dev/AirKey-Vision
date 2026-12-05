# Support

## Choose the right channel

| Situation | Where to start |
| --- | --- |
| Camera, missing module, or keyboard output | [Troubleshooting](TROUBLESHOOTING.md) |
| Questions about gestures or installation | [Frequently asked questions](FAQ.md) |
| Reproducible defect or documentation error | [GitHub Issues](https://github.com/brajesh31-dev/AirKey-Vision/issues) |
| Suspected vulnerability or private material | [Security reporting](SECURITY.md) |
| Harassment or conduct issue | [Code of conduct](CODE_OF_CONDUCT.md) |

## Include enough information to reproduce a problem

1. Describe the expected behavior and the result you observed.
2. Give the revision from `git rev-parse --short HEAD`, your OS, Python version, and camera resolution if relevant.
3. Say whether the camera opens, whether the fingertip highlights a key, and whether output reaches a blank editor.
4. Include sanitized errors and exact steps. Omit typed content, environment variables, raw camera frames, and credentials.
5. For a Pages or release problem, include the URL, artifact filename, and workflow run link.

For cameras and keyboard injection, a synthetic layout frame or a pair of sample fingertip coordinates is usually enough to explain a geometry issue. See [privacy](PRIVACY.md).
