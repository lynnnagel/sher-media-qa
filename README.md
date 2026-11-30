# Sher Media – Website QA Suite

Automated end-to-end tests for [sherdigitalmedia.com](https://sherdigitalmedia.com), a WordPress / Elementor site I designed and built.

The suite runs in a real browser (Playwright + pytest) and checks the things that usually break after a plugin update or a design change.

## What it checks

| File | What it covers |
|---|---|
| `tests/test_pages.py` | Every main page returns 200, has a title and an H1, loads without JS/console errors, and loads in under 5 seconds. Header and footer exist on every page. |
| `tests/test_links.py` | Crawls all internal links from the main pages and fails on any 4xx/5xx. Makes sure WhatsApp, phone and Instagram links are on the home page. |
| `tests/test_responsive.py` | Desktop, tablet (iPad) and mobile (iPhone): no horizontal scrolling on any page, menu is usable on small screens, WhatsApp button visible on mobile. Saves a full-page screenshot of every page in every size to `screenshots/`. |
| `tests/test_forms.py` | Contact form: required fields, optional email, dropdown options, rejects empty and invalid input, accepts valid input. Shop signup (MailPoet): rejects an invalid email. |

**The form tests never send anything.** All POST requests to WordPress/Elementor/MailPoet endpoints are blocked during the tests, so no fake leads or newsletter signups are created.

## Run it

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium

pytest                           # run everything
pytest tests/test_forms.py       # only the forms
pytest --headed --slowmo 300     # watch it run in the browser
```

To test a staging copy instead of the live site:

```bash
SITE_URL=https://staging.example.com pytest
```

## Automatic runs

`.github/workflows/qa.yml` runs the whole suite on GitHub every Monday morning and on demand, and keeps the screenshots as an artifact.

## Settings

Pages, screen sizes and ignored third-party console messages are in `site_config.py`.
