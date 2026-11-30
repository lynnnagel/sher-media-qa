import re

import pytest

from site_config import IGNORED_CONSOLE


@pytest.fixture
def console_errors(page):
    """Collects JS errors and console errors while the test runs."""
    errors = []

    def on_console(msg):
        if msg.type == "error" and not any(re.search(p, msg.text) for p in IGNORED_CONSOLE):
            errors.append(msg.text)

    page.on("console", on_console)
    page.on("pageerror", lambda exc: errors.append(f"pageerror: {exc}"))
    return errors


@pytest.fixture
def block_submissions(page):
    """Make sure no form test ever sends a real lead or newsletter signup."""
    sent = []

    def handler(route):
        sent.append(route.request.url)
        route.abort()

    for pattern in ("**/admin-ajax.php*", "**/wp-json/mailpoet/**", "**/wp-json/elementor/**"):
        page.route(pattern, lambda route, request: handler(route) if request.method == "POST" else route.continue_())
    return sent
