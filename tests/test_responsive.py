from pathlib import Path

import pytest

from site_config import PAGES, VIEWPORTS, url

SCREENSHOTS = Path(__file__).parent.parent / "screenshots"

CASES = [(vp, path, name) for vp in VIEWPORTS for path, name in PAGES]


@pytest.mark.parametrize("viewport,path,name", CASES, ids=[f"{c[0]}-{c[2]}" for c in CASES])
def test_no_horizontal_scroll(page, viewport, path, name):
    size = VIEWPORTS[viewport]
    page.set_viewport_size(size)
    page.goto(url(path), wait_until="load")

    overflow = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
    assert overflow <= 1, f"{name} on {viewport}: page is {overflow}px wider than the screen"

    SCREENSHOTS.mkdir(exist_ok=True)
    page.screenshot(path=SCREENSHOTS / f"{viewport}-{name}.png", full_page=True)


@pytest.mark.parametrize("viewport", ["tablet", "mobile"])
def test_menu_usable_on_small_screens(page, viewport):
    page.set_viewport_size(VIEWPORTS[viewport])
    page.goto(url("/"), wait_until="load")

    # Either the menu links are visible, or there is a menu (hamburger) toggle to open them
    links_visible = page.locator("header nav a:visible").count() > 0
    toggle = page.locator("header [aria-expanded], header .elementor-menu-toggle, header button:visible")
    assert links_visible or toggle.count() > 0, f"No visible menu or menu toggle on {viewport}"


def test_whatsapp_button_visible_on_mobile(page):
    page.set_viewport_size(VIEWPORTS["mobile"])
    page.goto(url("/"), wait_until="load")
    assert page.locator("a[href*='wa.me']:visible").count() > 0, "WhatsApp button not visible on mobile"
