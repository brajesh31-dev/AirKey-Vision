# Roadmap

| Work | Evidence needed |
| --- | --- |
| Validate physical desktop use | Record camera acquisition, visible hand tracking, one-tap output, Escape, and camera release on each tested platform |
| Resolve the audited dependency issue | Verify a patched Protobuf-compatible tracking stack, clean installation, and preservation of gesture behavior |
| Improve low-resolution usability | Compare legibility and hit success without changing the existing QWERTY layout or palette |
| Validate the public site | Check loaded assets, canonical URL, structured data, navigation, and exact deployed revision |
| Prepare a source release | Verify platform notes, checksums, exact tag commit, and the CDN paths intended for the tag |

The application currently enters letters and SPACE with a single hand. Changes to layout or gesture vocabulary need a demonstrated use case and regression coverage. Standalone desktop binaries require reproducible builds and physical-platform testing. See the [change log](CHANGELOG.md) for work already implemented.
