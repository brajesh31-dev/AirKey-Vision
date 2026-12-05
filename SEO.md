# Search and sharing

- [Search identity](#search-identity)
- [Canonical and crawl behavior](#canonical-and-crawl-behavior)
- [Structured data](#structured-data)
- [Sharing and verification](#sharing-and-verification)

## Search identity

The homepage title contains AirKey Vision, Python gesture-controlled virtual keyboard and Brajesh Kumar. The main copy names OpenCV and MediaPipe and describes how user gestures become local desktop keyboard input. The visible maintainer section includes Brajesh, brajesh31 and brajesh31-dev and links to public professional profiles. Project terms should appear where they help a reader identify the implementation or use it. Preserve the native desktop description when editing snippets.

## Canonical and crawl behavior

`site/index.html` is the single indexable website page. The canonical URL is the HTTPS project root with a trailing slash. Use relative paths for the logo, stylesheet, scripts and capture. `site/404.html` uses a project-root absolute stylesheet path because a GitHub Pages fallback can be served at a nested missing URL.

`site/sitemap.xml` lists the canonical home only. `site/robots.txt` references that sitemap. Search engines consult robots rules at the host root, so project-level instructions cannot change rules for the shared `github.io` host. `site/humans.txt` records maintainer identity and the site stack.

## Structured data

The homepage contains one JSON-LD graph. Person records the maintainer's displayed name, previous alias, current account handle, portfolio and public profiles. WebSite identifies the project site, WebPage identifies the canonical page, SoftwareApplication describes the desktop application, and SoftwareSourceCode points to the repository and identifies Python. The software nodes reference the Person as maintainer. The upstream README carries the historical author attribution separately.

## Sharing and verification

Open Graph and X share the same 1200×630 raster graphic. The metadata uses an accessible alt description, absolute URLs, summary card size and the public X creator handle. The GitHub repository social preview is a separate repository setting. Verify the uploaded preview and the site image independently after publication.

Use `python scripts/validate_site.py` to validate the checked-in identity, JSON syntax and linked entities, sitemap and expected asset types. Use `--live` after deployment to validate HTTP content and byte equality. Use `--repository` to verify the published description, exact topic list, website URL and default branch. Check the preview directly in GitHub, then review rendered HTML in a browser with keyboard navigation and both desktop and mobile widths. A valid sitemap and metadata do not establish indexing or ranking.
