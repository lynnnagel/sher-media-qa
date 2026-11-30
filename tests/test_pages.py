import pytest

from site_config import PAGES, url

MAX_LOAD_MS = 5000


@pytest.mark.parametrize("path,name", PAGES, ids=[p[1] for p in PAGES])
def test_page_loads(page, console_errors, path, name):
    response = page.goto(url(path), wait_until="domcontentloaded")

    assert response is not None, f"{name}: no response"
    assert response.status == 200, f"{name}: got HTTP {response.status}"

    assert page.title().strip(), f"{name}: page has no <title>"
    assert page.locator("h1").count() >= 1, f"{name}: missing <h1>"

    page.wait_for_load_state("load")
    assert not console_errors, f"{name}: console errors:\n" + "\n".join(console_errors)


@pytest.mark.parametrize("path,name", PAGES, ids=[p[1] for p in PAGES])
def test_load_time(page, path, name):
    page.goto(url(path), wait_until="load")
    timing = page.evaluate(
        "() => { const t = performance.getEntriesByType('navigation')[0];"
        " return { dcl: t.domContentLoadedEventEnd, load: t.loadEventEnd }; }"
    )
    assert timing["dcl"] < MAX_LOAD_MS, f"{name}: DOMContentLoaded took {timing['dcl']:.0f}ms"


def test_header_and_footer_on_every_page(page):
    for path, name in PAGES:
        page.goto(url(path), wait_until="domcontentloaded")
        assert page.locator("header").first.is_visible(), f"{name}: header not visible"
        assert page.locator("footer, .elementor-location-footer").count() > 0, f"{name}: footer missing"
