"""Mobile-first rail (CLAUDE.md §3b): public pages must not scroll sideways on a phone.

A real Chromium (Playwright) opens each public page served by Django's live test
server (never prod) at phone widths and fails if the page is wider than the screen.

Scope, honestly: this catches ONLY horizontal overflow at 360 and 375px. It does not
check tap-target size, font size or layout quality; those stay a review convention.

Needs `playwright` + a Chromium build, which the main `test` job does not install, so
there the whole module SKIPS. It runs for real in `.github/workflows/mobile-check.yml`
(MOBILE_CHECK_REQUIRED=1 turns "playwright missing" into a failure instead of a skip).
"""
from __future__ import annotations

import os
import urllib.request

import pytest

# Sync Playwright runs its own event loop in the test thread; Django's async-unsafe
# guard would otherwise trip on the ORM calls the fixtures make in that same thread.
os.environ.setdefault("DJANGO_ALLOW_ASYNC_UNSAFE", "true")

REQUIRED = os.environ.get("MOBILE_CHECK_REQUIRED") == "1"
try:
    from playwright.sync_api import sync_playwright
except ImportError:  # pragma: no cover - depends on the environment
    if REQUIRED:
        raise
    pytest.skip("playwright not installed (runs in mobile-check.yml)", allow_module_level=True)

from django.conf import settings  # noqa: E402
from django.core.management import call_command  # noqa: E402

# Phone widths: 360 (small Android) and 375 (iPhone). Heights are realistic, not tiny.
VIEWPORTS = [(360, 740), (375, 812)]

# A deliberately fake id: the live server's database is empty apart from seed_program,
# so these hit the "first click creates the referrer" path, exactly like a new visitor.
TEST_ID = "ZZ9998"

# Pages that render for a human browser (no offsite redirect). Share-intent pages exist
# only when ENABLE_SHARE_INTENT is on (it is in prod and in mobile-check.yml).
PAGES = [
    "/",
    f"/r/{TEST_ID}",          # landing page with the lead form
    "/r/",                    # Kite ID pop-up (no id given)
    "/r/wa/",                 # channel-only link -> Kite ID pop-up
    "/privacy",
    "/d/pifs",                # disclosure page
]
SHARE_PAGES = [
    "/zerodha/share/wa/",             # share prompt (Kite ID pop-up)
    "/zerodha/referred/wa/",          # referred-person link, Kite ID pop-up
]
# Redirect-only links (incl. the one-tap share link, which goes to wa.me): no page to scroll, so
# assert they stay a redirect instead; a browser would leave for the partner site.
REDIRECT_ONLY = ["/open", f"/zerodha/share/wa/{TEST_ID}"]

_OVERFLOW_JS = """() => {
  const vw = document.documentElement.clientWidth;
  const page = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
  const culprits = [];
  for (const el of document.querySelectorAll('body *')) {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.right > vw + 1) {
      culprits.push(el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
        (typeof el.className === 'string' && el.className.trim() ?
          '.' + el.className.trim().split(/\\s+/).join('.') : '') +
        ' right=' + Math.round(r.right));
      if (culprits.length >= 5) break;
    }
  }
  return {vw, page, culprits};
}"""


def _pages() -> list[str]:
    return PAGES + (SHARE_PAGES if settings.FEATURE_FLAGS.get("ENABLE_SHARE_INTENT") else [])


@pytest.fixture
def site(transactional_db, live_server):
    call_command("seed_program", verbosity=0)
    return live_server.url


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        # CI installs Chromium via `playwright install`; a dev box with a pre-installed
        # build can point MOBILE_CHECK_CHROMIUM at it.
        b = p.chromium.launch(executable_path=os.environ.get("MOBILE_CHECK_CHROMIUM") or None)
        yield b
        b.close()


@pytest.mark.parametrize("width,height", VIEWPORTS, ids=[f"{w}px" for w, _ in VIEWPORTS])
def test_public_pages_do_not_scroll_sideways(site, browser, width, height):
    ctx = browser.new_context(
        viewport={"width": width, "height": height},
        device_scale_factor=1,
        is_mobile=True,
        has_touch=True,
        user_agent=(
            "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
            "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
        ),
    )
    failures = []
    try:
        for path in _pages():
            page = ctx.new_page()
            resp = page.goto(site + path, wait_until="load")
            if resp is None or resp.status != 200 or page.url.split("/")[2] != site.split("/")[2]:
                failures.append(f"{path}: expected a 200 page on the test server, got "
                                f"{getattr(resp, 'status', None)} at {page.url}")
                page.close()
                continue
            m = page.evaluate(_OVERFLOW_JS)
            if m["page"] > m["vw"]:
                failures.append(f"{path}: page is {m['page']}px wide on a {m['vw']}px screen "
                                f"(first wide elements: {m['culprits']})")
            page.close()
    finally:
        ctx.close()
    assert not failures, f"horizontal scroll at {width}px (CLAUDE.md §3b):\n" + "\n".join(failures)


@pytest.mark.parametrize("path", REDIRECT_ONLY)
def test_redirect_only_links_stay_redirects(site, path):
    if "/share/" in path and not settings.FEATURE_FLAGS.get("ENABLE_SHARE_INTENT"):
        pytest.skip("ENABLE_SHARE_INTENT is off: the share route is not mounted")

    class _NoFollow(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None

    opener = urllib.request.build_opener(_NoFollow)
    req = urllib.request.Request(site + path, headers={"User-Agent": "Mozilla/5.0 (iPhone)"})
    with pytest.raises(urllib.error.HTTPError) as exc:
        opener.open(req)
    assert exc.value.code == 302
