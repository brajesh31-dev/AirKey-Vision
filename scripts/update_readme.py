"""Refresh the marked README block with reported GitHub metadata."""

import json
import os
import re
import subprocess
from pathlib import Path

REPO = os.environ.get("GITHUB_REPOSITORY", "brajesh31-dev/AirKey-Vision")
README = Path(__file__).resolve().parents[1] / "README.md"
START = "<!-- live-status:start -->"
END = "<!-- live-status:end -->"


def api(path):
    command = ["gh", "api", f"repos/{REPO}{path}"]
    result = subprocess.run(command, check=False, capture_output=True, text=True)
    if result.returncode:
        if "HTTP 404" in result.stderr:
            return None
        raise SystemExit(f"GitHub API request failed for {path}: {result.stderr.strip()}")
    return json.loads(result.stdout)


def run_status(workflow, job_name=None):
    result = api(f"/actions/workflows/{workflow}/runs?branch=main&per_page=1")
    if not result or not result["workflow_runs"]:
        return "No run reported"
    run = result["workflow_runs"][0]
    status = run["conclusion"] or run["status"]
    if job_name:
        jobs = api(f"/actions/runs/{run['id']}/jobs?per_page=100")
        selected = [job["conclusion"] or job["status"] for job in jobs["jobs"]
                    if job["name"].startswith(job_name)]
        status = ", ".join(selected) or "No matching job reported"
    return f"[{status}]({run['html_url']}) at `{run['head_sha'][:12]}`"


def main():
    repo = api("")
    pages = api("/pages")
    releases = api("/releases?per_page=1")
    release = releases[0] if releases else None
    release_status = f"[{release['tag_name']}]({release['html_url']})" if release else "No release reported"
    cdn = "No tagged release reported"
    if release:
        tag = release["tag_name"]
        if re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+(?:-[a-zA-Z0-9.]+)?", tag):
            result = api(f"/actions/workflows/cdn-check.yml/runs?branch={tag}&per_page=1")
            if result and result["workflow_runs"]:
                run = result["workflow_runs"][0]
                state = run["conclusion"] or run["status"]
                cdn = f"[{state}]({run['html_url']}) at `{run['head_sha'][:12]}`"
            else:
                cdn = "No run reported for latest tag"
    deployment = (
        f"[Project site]({pages['html_url']}) · {run_status('deploy-pages.yml')}"
        if pages
        else "No Pages site reported"
    )
    docs_count = len(list(README.parent.glob("*.md"))) + len(list((README.parent / "docs").rglob("*.md")))
    lines = [
        f"- Repository — {repo['stargazers_count']} stars, {repo['forks_count']} forks.",
        f"- Documentation — {docs_count} Markdown files. Local link and metadata checks run in CI.",
        f"- Python tests and documentation validation — {run_status('ci.yml', 'desktop')}.",
        f"- Dependency audit — {run_status('ci.yml', 'dependencies')}.",
        f"- Latest published release — {release_status}.",
        f"- GitHub Pages — {deployment}.",
        f"- CDN verification — {cdn}.",
    ]
    original = README.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1 or original.index(START) > original.index(END):
        raise SystemExit("README status markers are missing, duplicated or out of order.")
    first, rest = original.split(START, 1)
    _, last = rest.split(END, 1)
    updated = first + START + "\n" + "\n".join(lines) + "\n" + END + last
    if updated != original:
        README.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
