# Contributing to AirKey Vision

Start with [the architecture](ARCHITECTURE.md) and pick a change that has a clear effect: a recoverable camera error, a more readable layout, a regression test, or a guide that makes the native application easier to install. The desktop keyboard and the static project website are separate. A change to one should not imply new capabilities in the other.

## Prepare a repeatable workspace

- Use Python 3.11 and a dedicated virtual environment through [installation](INSTALLATION.md). Install the development requirements with the same interpreter used for testing.
- Keep an official model outside committed files. The checkout's default model path is in the local `models` directory, and `--model` accepts an explicit file. Do not attach or vendor the model as part of an issue or patch.
- Prefer tests that run without camera access or desktop privileges. A live camera and physical input are optional manual evidence, not prerequisites for writing or reviewing ordinary changes.
- Run checks from the repository root with the environment active:

```sh
python -m pip install -r requirements-dev.txt
python -m pip check
python -m ruff check main.py core ui utils scripts tests
python -m pytest --cov=main --cov=core --cov=ui --cov=utils
python scripts/audit_docs.py
python scripts/validate_site.py
```

## Choose evidence for the change

| Area | Preserve | Prove |
| --- | --- | --- |
| Camera lifecycle | Camera and windows close on every supported exit path | Mock open failure, bad frame, Escape and interruption; don't access a real camera in CI |
| Layout | Drawing and hit-testing share the same geometry | Check interior, edges and gaps at more than one resolution |
| Pinch and rearm | One committed tap per pinch; no input on the boundary or without a target | Exercise strict 40/50 pixel boundaries, off-key drag, lost hand and visible separation |
| MediaPipe | The same local model lifecycle and increasing VIDEO timestamps | Unit-check frame conversion and inspect hosted blank-frame model evidence |
| Accessibility | Clear hover cues and known limitations stay visible | Document the actual control path and the effects of focus, lighting and reach |
| Documentation or site | Native app and static preview are never confused | Validate links and metadata; preview from the project Pages path |

If manual input testing is needed, use one instance beside a blank offline editor. Describe expected and observed behavior without collecting private typing, raw webcam frames, or footage of other people. Passing automated tests is not evidence that a specific camera, compositor, assistive technology or desktop permission setup works.

## Submit and review

State the problem, exact test commands and any remaining platform limits. Prefer one changed file per commit so a document, test or configuration change is easy to review and revert. Keep changes tied to the stated need. Do not claim different authorship, license terms or model distribution rights in a contribution. Update the affected reference docs when the user-facing behavior or setup changes.

A reviewer should be able to follow the reproduction without elevated permissions. On the resulting commit, check that Windows and Ubuntu CI, the dependency audit and CodeQL have run. For static assets, check the Pages job and verify that the published output contains no local model or Python application files. For dependency changes, also review wheel compatibility and lock or pin changes rather than assuming every platform is equivalent.

## Report privately when needed

Public issues are appropriate for sanitized bugs, accessibility reports and documentation problems. Consult [security](SECURITY.md) for potentially sensitive behavior and [the code of conduct](CODE_OF_CONDUCT.md) for participant safety. A release is a separate decision governed by [deployment](DEPLOYMENT.md); a merged contribution does not waive publication or attribution checks.
