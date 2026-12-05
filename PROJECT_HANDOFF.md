# Project handoff

## Start here

AirKey Vision is a Python desktop application. The entry point is `main.py`; the separate project site lives in `site/`. Runtime dependencies are in `requirements.txt`, and developer tools are in `requirements-dev.txt`. See [architecture](ARCHITECTURE.md) for the data flow and [authors](AUTHORS.md) for attribution.

## Before changing runtime code

1. Install the pinned dependencies and run the checks in [testing](TESTING.md).
2. Use synthetic frames and mocked input for regressions. Keep physical capture and system keyboard checks controlled.
3. Preserve the documented layout and thresholds unless the change explicitly revises them.
4. Document any changed platform assumption alongside the test evidence.

## Before changing public artifacts

Run `python scripts/audit_docs.py` and `python scripts/validate_site.py`. Verify asset types and paths under the Pages project prefix. For a repository publication, confirm intended files are tracked and retain one file per commit. Verify the remote branch matches the intended revision after pushing. See [deployment](DEPLOYMENT.md) for the exact-SHA checks.

## Release status

Check the current vulnerability report and physical hardware matrix before creating a release. Source distributions need their exact tag and checksums. Add standalone executables only after building and running them on the target platform. The website copy of the MIT license is included for the standalone static site bundle.
