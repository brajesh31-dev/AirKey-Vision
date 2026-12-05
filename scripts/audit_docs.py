"""Check local project Markdown links, anchors and current product branding."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]\n]+\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)
FENCE = re.compile(r"^```[^\n]*\n.*?^```\s*$", re.MULTILINE | re.DOTALL)
OBSOLETE_TITLE = "Gesture Keyboard"


def markdown_body(path):
    return FENCE.sub("", path.read_text(encoding="utf-8"))


def anchors(path):
    used = set()
    for heading in HEADING.findall(markdown_body(path)):
        key = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        candidate = key
        duplicate = 0
        while candidate in used:
            duplicate += 1
            candidate = f"{key}-{duplicate}"
        used.add(candidate)
    return used


def audit():
    pages = sorted(ROOT.glob("*.md")) + sorted((ROOT / "docs").rglob("*.md"))
    pages += sorted((ROOT / ".github").rglob("*.md"))
    errors = []
    for path in pages:
        relative = path.relative_to(ROOT).as_posix()
        text = markdown_body(path)
        if OBSOLETE_TITLE in text:
            errors.append(f"{relative}: obsolete application window title")
        links = LINK.findall(text)
        for link in links:
            parts = urlsplit(link)
            if parts.scheme or parts.netloc:
                if parts.scheme != "https":
                    errors.append(f"{relative}: unexpected external link scheme in {link}")
                continue
            target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(f"{relative}: missing local link {link}")
            elif parts.fragment and target.suffix == ".md" and parts.fragment not in anchors(target):
                errors.append(f"{relative}: missing heading for {link}")
        source = path.read_text(encoding="utf-8")
        refs = sorted(set(re.findall(r"`([a-z_/]+\.py)`", source)))
        print(f"{relative}: {len(source.splitlines())} lines, {len(HEADING.findall(text))} headings, "
              f"{len(links)} Markdown links, {source.count('```mermaid')} Mermaid diagrams, "
              f"source references: {', '.join(refs) or 'none'}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked local links and product branding across {len(pages)} Markdown files.")


if __name__ == "__main__":
    audit()
