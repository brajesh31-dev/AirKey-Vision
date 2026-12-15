"""Validate the checked-in AirKey Vision site or the corresponding Pages files."""

import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
HOME = "https://brajesh31-dev.github.io/AirKey-Vision/"
PROFILE = "https://github.com/brajesh31-dev"
PORTFOLIO = "https://brajesh31.com"
SOCIALS = {
    PROFILE,
    "https://www.linkedin.com/in/brajesh-kumar-9b58651a8",
    "https://x.com/lord_Brajesh",
    "https://www.youtube.com/@lifebetweencommit",
}
ASSETS = {
    "assets/logo.svg": "image/svg+xml",
    "assets/banner.svg": "image/svg+xml",
    "assets/landmarks.svg": "image/svg+xml",
    "assets/keyboard.svg": "image/svg+xml",
    "assets/desktop-640.png": "image/png",
    "assets/social.png": "image/png",
    "css/site.css": "text/css",
    "js/site.js": ("application/javascript", "text/javascript"),
}
REPOSITORY = "brajesh31-dev/AirKey-Vision"
DESCRIPTION = (
    "AirKey Vision is a Python-based gesture-controlled virtual keyboard using OpenCV, "
    "MediaPipe and real-time hand tracking for touchless human-computer interaction, "
    "maintained by Brajesh Kumar (brajesh31, brajesh31-dev)."
)
TOPICS = {
    "brajesh", "brajesh-kumar", "brajesh31", "brajesh31-dev", "airkey-vision",
    "virtual-keyboard", "python", "opencv", "mediapipe", "computer-vision", "hand-tracking",
    "gesture-recognition", "human-computer-interaction", "pynput", "touchless-typing",
    "webcam", "gesture-control", "desktop-application", "github-pages", "jsdelivr",
}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.visible = []
        self.data = []
        self.title = []
        self.section = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if tag in {"script", "style", "title"}:
            self.section = tag

    def handle_endtag(self, tag):
        if tag == self.section:
            self.section = None

    def handle_data(self, data):
        if self.section == "script":
            self.data.append(data)
        elif self.section == "title":
            self.title.append(data)
        elif self.section is None:
            self.visible.append(data)


def require(condition, description):
    if not condition:
        raise SystemExit(f"Validation failed: {description}")


def read(path, live, media_type=None):
    local = (SITE / path).read_bytes()
    if live:
        url = HOME if path == "index.html" else HOME + path
        with urlopen(url, timeout=30) as response:
            require(response.read() == local, f"deployed bytes differ: {path}")
            if media_type:
                accepted_types = (media_type,) if isinstance(media_type, str) else media_type
                require(response.headers.get_content_type() in accepted_types, path)
    return local


def validate(live=False):
    page = Page()
    page.feed(read("index.html", live, "text/html").decode())
    title = "".join(page.title)
    require(title == "AirKey Vision | Python Gesture-Controlled Virtual Keyboard | Brajesh Kumar", "title")
    metadata = {
        attrs.get("name", attrs.get("property")): attrs.get("content")
        for tag, attrs in page.tags if tag == "meta"
    }
    for key in ("description", "viewport", "theme-color"):
        require(metadata.get(key), key)
    for key, expected in {
        "author": "Brajesh", "robots": "index,follow", "og:url": HOME,
        "og:type": "website", "og:site_name": "AirKey Vision",
        "twitter:card": "summary_large_image", "twitter:creator": "@lord_Brajesh",
    }.items():
        require(metadata.get(key) == expected, key)
    for prefix in ("og", "twitter"):
        require(metadata.get(f"{prefix}:image") == HOME + "assets/social.png", prefix + " image")
        require(metadata.get(f"{prefix}:image:alt"), prefix + " image alt")
        require(metadata.get(f"{prefix}:title") == title, prefix + " title")
        require(metadata.get(f"{prefix}:description") == metadata["description"], prefix + " description")
    visible = " ".join(" ".join(page.visible).split())
    require(
        "Maintained by Brajesh Kumar, also known online as Brajesh, brajesh31 and brajesh31-dev."
        in visible,
        "visible maintainer identity",
    )
    links = {attrs.get("href") for tag, attrs in page.tags if tag == "a"}
    require(SOCIALS | {PORTFOLIO} <= links, "maintainer links")
    ids = {attrs["id"] for _, attrs in page.tags if "id" in attrs}
    for link in links:
        if link and link.startswith("#"):
            require(link[1:] in ids, f"anchor {link}")
    for tag, attrs in page.tags:
        if tag == "img":
            require("alt" in attrs and attrs["src"] in ASSETS, "image markup")
    require(("link", {"rel": "icon", "href": "assets/logo.svg", "type": "image/svg+xml"}) in page.tags,
            "favicon")
    require(sum(tag == "h1" for tag, _ in page.tags) == 1, "single H1")
    require(
        ("link", {"rel": "canonical", "href": HOME}) in page.tags,
        "canonical URL",
    )

    schema = json.loads("".join(page.data))
    require(schema["@context"] == "https://schema.org", "schema context")
    entities = {entity["@type"]: entity for entity in schema["@graph"]}
    require(
        set(entities) == {"Person", "WebPage", "WebSite", "SoftwareApplication", "SoftwareSourceCode"},
        "structured-data types",
    )
    person = entities["Person"]
    require(person["name"] == "Brajesh Kumar" and person["givenName"] == "Brajesh", "Person.name")
    require(set(person["alternateName"]) == {"Brajesh", "brajesh31", "brajesh31-dev"}, "aliases")
    require(person["url"] == PORTFOLIO and set(person["sameAs"]) == SOCIALS, "Person links")
    for entity_type in ("SoftwareApplication", "SoftwareSourceCode"):
        require(entities[entity_type]["maintainer"] == {"@id": person["@id"]}, "maintainer role")

    sitemap = ElementTree.fromstring(read("sitemap.xml", live))
    require([element.text for element in sitemap.findall(".//{*}loc")] == [HOME], "sitemap")
    require(("Sitemap: " + HOME + "sitemap.xml") in read("robots.txt", live).decode(), "robots")
    require(urlsplit(HOME).scheme == "https", "HTTPS")
    for asset, media_type in ASSETS.items():
        contents = read(asset, live, media_type)
        if asset.endswith(".svg"):
            require(ElementTree.fromstring(contents).tag.endswith("}svg"), asset)
        elif asset.endswith(".png"):
            require(contents.startswith(bytes.fromhex("89504e470d0a1a0a")), asset)
    print("Site structure, metadata, assets and maintainer links validated.")


def validate_repository():
    with urlopen(f"https://api.github.com/repos/{REPOSITORY}", timeout=30) as response:
        repo = json.load(response)
    require(repo.get("description") == DESCRIPTION, "repository description")
    require(repo.get("homepage") == HOME, "repository website")
    require(repo.get("default_branch") == "main", "repository default branch")
    require(set(repo.get("topics", [])) == TOPICS, "repository topics")
    print("GitHub repository metadata validated.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--repository", action="store_true")
    parser.add_argument("--expected-sha")
    args = parser.parse_args()
    if args.expected_sha:
        require(args.live and re.fullmatch(r"[a-f0-9]{40}", args.expected_sha), "expected live SHA")
        with urlopen(HOME + "revision.txt", timeout=30) as response:
            require(response.read().decode().strip() == args.expected_sha, "live revision differs")
    validate(args.live)
    if args.repository:
        validate_repository()
