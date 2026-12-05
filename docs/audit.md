# Local documentation audit

Run `python scripts/audit_docs.py` for file-level counts of headings, links, lines, Mermaid blocks and Python path references. The checker verifies local Markdown targets, generated heading anchors, external link schemes and the current application title. Historical attribution is recorded in Git.

| File | Reviewed coverage and evidence |
| --- | --- |
| [README](../README.md) | Entry point, user workflow, verified profiles, real 640×480 application frame, source map |
| [Architecture](../ARCHITECTURE.md) | Runtime ownership, coordinate conversion, graph lifecycle, exactly when a key fires, two diagrams |
| [Computer vision](computer-vision/README.md) | OpenCV camera and frame errors, channel example, MediaPipe graph setup, pixel mapping, diagnosis |
| [Keyboard and gestures](keyboard/README.md) | Spacebar calculation, fixture coordinates, threshold transitions, Pynput dispatch |
| [Configuration](../CONFIGURATION.md) | Every setting with default, purpose and range, including unused press color |
| [Testing](../TESTING.md) | Commands, mocked hardware boundaries, timing method, controlled hardware verification |
| [Installation](../INSTALLATION.md) | Platform setup, permissions, wheel constraints and errors |
| [Security](../SECURITY.md) | Local camera and input data flow, dependency advisory, permissions and reporting |
| [Accessibility](../ACCESSIBILITY.md) | Gesture precision, visibility, focus and practical alternatives |
| [Contributing](../CONTRIBUTING.md) | Test expectations, dependency changes, commits, conduct and roadmap |
| [Agent guide](../AGENTS.md) | Workspace paths, preservation rules, validation and publication constraints |
| [Authors](../AUTHORS.md) | Attribution, original upstream commit and MIT scope |
| [Contribution report](../CONTRIBUTION_REPORT.md) | Baseline-to-current changes and history evidence |
| [Changelog](../CHANGELOG.md) | User-visible and operational changes in the unreleased revision |
| [Deployment](../DEPLOYMENT.md) | Pages project path, revision checks, releases, CDN and scheduled updates |
| [SEO](../SEO.md) | Canonical URLs, shared-domain crawling, JSON-LD and social previews |
| [CDN](../CDN.md) | Tag path mapping, MIME types, usage, integrity and fallback |
| [Documentation index](README.md) | Task-based guide navigation |
| [Bug template](../.github/ISSUE_TEMPLATE/bug_report.md) | Reproduction details and privacy expectations |
| [Feature template](../.github/ISSUE_TEMPLATE/feature_request.md) | Scope, affected platforms and acceptance checks |
| [Pull request template](../.github/pull_request_template.md) | Verification, hardware limits and provenance |

The documentation is consolidated by task to avoid duplicate guidance. It falls below the brief's suggested length targets. The local link audit covers installed source paths and heading anchors. Hosted source, release and CDN links depend on publication. Public professional profile destinations were cross-checked against the maintainer's GitHub profile README. The original dark keyboard appearance is represented by live-camera window content and conceptual illustrations with separate captions.
