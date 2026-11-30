from urllib.parse import urldefrag, urlparse

from site_config import BASE_URL, PAGES, url

SITE_HOST = urlparse(BASE_URL).netloc

# Contact channels that must stay reachable from the site
REQUIRED_CONTACT_LINKS = ["wa.me/972507117712", "tel:0507117712", "instagram.com/sher.digitalmedia"]


def collect_links(page):
    hrefs = page.eval_on_selector_all("a[href]", "els => els.map(a => a.href)")
    return {urldefrag(h)[0] for h in hrefs}


def test_no_broken_internal_links(page):
    internal = set()
    for path, _ in PAGES:
        page.goto(url(path), wait_until="domcontentloaded")
        for link in collect_links(page):
            parsed = urlparse(link)
            if parsed.netloc == SITE_HOST and "/wp-" not in parsed.path:
                internal.add(link)

    broken = []
    for link in sorted(internal):
        resp = page.request.get(link, max_redirects=5)
        if resp.status >= 400:
            broken.append(f"{resp.status} {link}")

    assert not broken, "Broken internal links:\n" + "\n".join(broken)


def test_contact_links_present(page):
    page.goto(url("/"), wait_until="domcontentloaded")
    links = " ".join(collect_links(page))
    missing = [c for c in REQUIRED_CONTACT_LINKS if c not in links]
    assert not missing, f"Missing contact links on home page: {missing}"
