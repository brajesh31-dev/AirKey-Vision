# Contributing

## Development workflow

Set up Python 3.11 via [installation](INSTALLATION.md) and install `requirements-dev.txt`. Keep runtime changes scoped to the native desktop pipeline. Before changing the pinch state or keyboard geometry, read [architecture](ARCHITECTURE.md) and identify which regression test will detect a change in behavior.

Use synthetic NumPy frames for layout drawing and mocked camera, GUI and controller interfaces for integration tests. Compare strict boundaries at 40 and 50 pixels. Changes to drawing must retain shared geometry for hover tests. A change to when the pinch lock engages should include off-key motion, tracking loss and an open-hand recovery case.

Run [validation](TESTING.md) before handing off a change. Keep commits focused and use one changed file per commit for this enhancement. Preserve original authorship and record new contributions using actual dates. Treat new dependencies as changes to the platform matrix. Review wheel availability and check vulnerability results before updating the installation instructions.

## Collaboration

Discuss the affected workflow, expected behavior, evidence and acceptance criteria. Respect contributors' time, accessibility needs and privacy. Avoid harassment or publishing personal information. Contact the maintainer privately for conduct or security incidents and include the relevant context without disclosing camera recordings or typed input.

## Pending work

Desktop goals include controlled hand-tracking validation on additional camera and operating-system combinations, and checking accessibility with additional input needs. Distribution depends on verified licensing, a supported dependency path, and actual release and CDN verification. See [deployment](DEPLOYMENT.md).
