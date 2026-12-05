# Deployment, release and CDN

The destination repository exists publicly. Publication of inherited files and derivative artifacts requires documented permission from the relevant rightsholder. The local site and workflows can be reviewed before publication. The Python application runs on supported desktop sessions with camera and keyboard permissions. Pages serves independent static documentation under the `/AirKey-Vision/` project path.

## Pages and search

Use GitHub Actions as the Pages source. The deployment workflow validates the site directory, uploads it as an artifact, deploys to the Pages environment and validates the public homepage. Relative navigation allows checked-in assets to resolve under the project path. Canonical, Open Graph and structured-data URLs are absolute and use the intended Pages URL. The project-level robots file lists the sitemap for discovery. Host-root robots rules govern crawling on the shared GitHub Pages domain.

Run `python scripts/validate_site.py` locally and `python scripts/validate_site.py --live` for final HTTP verification. During live verification, compare the exact deployed homepage plus its assets to the checked-in versions. Verify the final commit SHA against the Pages run before reporting deployment success.

## Source distribution

Run CI on the exact intended commit. Use a semantic prerelease while hardware or platform testing is incomplete. Tag only authorized source and preserve existing published tags. The release workflow packages the tagged Git tree and emits SHA-256 checksums. Users can check a downloaded archive with `Get-FileHash -Algorithm SHA256 <archive>` or `sha256sum <archive>`. A source release still requires a Python environment and graphical desktop. Standalone builds require platform-specific compatibility validation.

## CDN

Use jsDelivr for published static files, pinning the version to an actual Git tag. For example, after a verified release the logo path follows:

```text
https://cdn.jsdelivr.net/gh/brajesh31-dev/AirKey-Vision@TAG/site/assets/logo.svg
```

Use the URL in an HTML image `src`, CSS `url()`, or a fetch request for a public text asset. Keep same-origin copies as the website default. For JavaScript and CSS, compute an integrity digest from tagged bytes before using them cross-origin. A CDN workflow can check HTTP status, content type and byte-for-byte equality against the tag. Release attachment URLs use GitHub Releases because the CDN path resolves files from the tagged Git tree. If a new asset is missing, check the tag and path first and publish a new version for corrections.

## README status

The scheduled workflow is intended for 09:00 and 21:00 India Standard Time. It replaces only the marked status block and skips a commit when the rendered text is unchanged. Inspect run status and source SHA before treating a reported status as applicable to an updated application.
