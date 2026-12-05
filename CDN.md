# Using AirKey Vision assets through jsDelivr

The production site serves assets from its own project path. External documentation can reference authorized static assets via a pinned GitHub tag after publication. Replace `TAG` with the actual published version in the paths below. The example tag placeholder represents a URL pattern before release verification.

| Asset | Tagged path | MIME type |
| --- | --- | --- |
| Logo and favicon | `site/assets/logo.svg` | `image/svg+xml` |
| README banner | `site/assets/banner.svg` | `image/svg+xml` |
| Hand landmark illustration | `site/assets/landmarks.svg` | `image/svg+xml` |
| Keyboard layout illustration | `site/assets/keyboard.svg` | `image/svg+xml` |
| Share card | `site/assets/social.png` | `image/png` |
| Website CSS | `site/css/site.css` | `text/css` |
| Copy controls | `site/js/site.js` | `application/javascript` or `text/javascript` |

Every path uses the prefix `https://cdn.jsdelivr.net/gh/brajesh31-dev/AirKey-Vision@TAG/`.

```html
<img src="https://cdn.jsdelivr.net/gh/brajesh31-dev/AirKey-Vision@TAG/site/assets/logo.svg"
     alt="AirKey Vision" width="64" height="64">
```

```css
.project-mark {
  background-image: url("https://cdn.jsdelivr.net/gh/brajesh31-dev/AirKey-Vision@TAG/site/assets/logo.svg");
}
```

```javascript
const url = "https://cdn.jsdelivr.net/gh/brajesh31-dev/AirKey-Vision@TAG/site/assets/logo.svg";
const response = await fetch(url);
if (!response.ok) throw new Error(`Asset unavailable (${response.status})`);
const logo = await response.blob();
```

Store a copy from the same authorized tag for a local fallback. Review exported vectors for external references before embedding them. Serve CSS and JavaScript from the site origin where possible. If you use Subresource Integrity for an external asset, calculate the digest from the exact tagged bytes and use anonymous cross-origin requests. Changing bytes requires a new version and digest.

The CDN workflow checks pinned paths for HTTP success, MIME types and byte equality. CDN caches can retain previously fetched bytes, so leave published tags intact and use a new version for content changes. For a missing path, confirm the tag exists and the path matches its casing in Git. Use GitHub Releases for downloadable desktop source archives and verify their supplied SHA-256 sums. See [deployment](DEPLOYMENT.md).
