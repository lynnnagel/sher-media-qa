"""Site settings shared by all tests. Set SITE_URL to test a staging copy."""

import os

BASE_URL = os.environ.get("SITE_URL", "https://sherdigitalmedia.com").rstrip("/")

# Main pages of the site (path, short name used in reports/screenshots)
PAGES = [
    ("/", "home"),
    ("/about/", "about"),
    ("/resume/", "works"),
    ("/blog/", "blog"),
    ("/shop/", "shop"),
    ("/תקנון-אתר/", "terms"),
    ("/accessibility/", "accessibility"),
]

VIEWPORTS = {
    "desktop": {"width": 1440, "height": 900},
    "tablet": {"width": 820, "height": 1180},  # iPad Air
    "mobile": {"width": 390, "height": 844},  # iPhone 14
}

# Console noise from third-party scripts that we don't control
IGNORED_CONSOLE = [
    r"facebook\.net",
    r"googletagmanager",
    r"doubleclick",
    r"Failed to load resource.*favicon",
]


def url(path: str) -> str:
    return BASE_URL + path
