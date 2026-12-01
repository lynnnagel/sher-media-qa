"""Form checks. Every request that would send data is blocked (see block_submissions),
so these tests never create a real lead or newsletter signup."""

import pytest

from site_config import url

pytestmark = pytest.mark.forms

CONTACT_FORM = "form.ehp-form"
REQUIRED_FIELDS = ["form_fields[name]", "form_fields[message]", "form_fields[business]"]


def field(form, name):
    return form.locator(f"[name='{name}']")


def test_contact_form_fields(page):
    page.goto(url("/"), wait_until="load")
    form = page.locator(CONTACT_FORM).first
    form.scroll_into_view_if_needed()
    assert form.is_visible()

    for name in REQUIRED_FIELDS:
        assert field(form, name).get_attribute("required") is not None, f"{name} should be required"

    # Email is optional on purpose ("לא חובה")
    assert field(form, "form_fields[email]").get_attribute("required") is None

    # The dropdowns have real choices, not just the placeholder
    for name in ["form_fields[service]", "form_fields[budget]"]:
        assert field(form, name).locator("option").count() > 2, f"{name} has no options"


def test_contact_form_rejects_empty_and_bad_input(page, block_submissions):
    page.goto(url("/"), wait_until="load")
    form = page.locator(CONTACT_FORM).first

    for name in REQUIRED_FIELDS:
        valid = field(form, name).evaluate("el => el.checkValidity()")
        assert not valid, f"{name} accepts an empty value"

    email = field(form, "form_fields[email]")
    email.fill("not-an-email")
    assert not email.evaluate("el => el.checkValidity()"), "email field accepts an invalid address"

    assert not block_submissions, "a request was sent while validating"


def test_contact_form_accepts_valid_input(page, block_submissions):
    page.goto(url("/"), wait_until="load")
    form = page.locator(CONTACT_FORM).first

    field(form, "form_fields[name]").fill("QA Test")
    field(form, "form_fields[message]").fill("050-0000000")
    field(form, "form_fields[business]").fill("QA")
    field(form, "form_fields[email]").fill("qa@example.com")

    for name in REQUIRED_FIELDS + ["form_fields[email]"]:
        assert field(form, name).evaluate("el => el.checkValidity()"), f"{name} rejects valid input"


def test_shop_signup_rejects_invalid_email(page, block_submissions):
    page.goto(url("/shop/"), wait_until="load")

    # The signup form lives in a popup that opens from the "עדכנו אותי" button
    page.locator(".soon-btn").first.click()
    popup = page.locator("#sherNp.open")
    popup.wait_for(state="visible", timeout=3000)

    form = popup.locator("form.mailpoet_form").first
    assert form.is_visible(), "shop signup form not visible after opening the popup"

    email = form.locator("input[type=email][required]").first
    email.fill("not-an-email")
    form.locator("[type=submit]").first.click()

    # MailPoet shows an inline error and should not send anything
    error = form.locator(".parsley-errors-list li, .mailpoet_validate_error")
    error.first.wait_for(state="visible", timeout=3000)
    assert not block_submissions, "invalid signup was sent to the server"
