"""/zerodha/referred/wa/{id} — a referrer sends account-opening steps to someone they referred
(owner 2026-12-09). Runs against the flag-on test urlconf, like the other share tests."""
from urllib.parse import unquote

import pytest
from django.core.management import call_command
from django.test import Client

from apps.config import preferences as prefkeys
from apps.config.cascade import set_tenant
from apps.events.models import Event
from apps.referrals.models import ReferralIdentity
from apps.referrals.share_intent_service import referred_whatsapp_message
from apps.tenants.models import Tenant
from tests.link_fallback_helpers import fell_back

pytestmark = pytest.mark.urls("tests.urls_share_intent")
HUMAN = {"HTTP_USER_AGENT": "Mozilla/5.0 (Android)", "REMOTE_ADDR": "203.0.113.7"}


@pytest.fixture
def seeded(db):
    call_command("seed_program")


def _text(resp):
    assert resp.status_code == 302
    assert resp.headers["Location"].startswith("https://wa.me/?text=")
    return unquote(resp.headers["Location"].split("?text=", 1)[1])


def test_with_id_message_carries_credit_link_and_corrected_copy(seeded):
    text = _text(Client().get("/zerodha/referred/wa/RJ4521", **HUMAN))
    assert text.startswith("*Complete this 5 minute process to Open your Zerodha Demat Account*")
    assert "*Complete online Process*\nhttps://gorefer.in/zerodha/r/wa/RJ4521/continue" in text
    assert "For any questions" in text and "anquestions" not in text
    assert "Mother's name" in text and text.count("7388882020") == 1
    assert text.rstrip().endswith("https://gorefer.in/d/pifs")  # disclosure tail kept
    assert "ZMPHZC" not in text and "signup.zerodha.com" not in text


def test_with_id_records_pii_free_referred_event(seeded, django_capture_on_commit_callbacks):
    with django_capture_on_commit_callbacks(execute=True):
        Client().get("/zerodha/referred/wa/RJ4521", **HUMAN)
    assert ReferralIdentity.objects.filter(client_id="RJ4521").exists()
    ev = Event.objects.filter(event_type="share_intent").latest("id")
    assert ev.metadata.get("kind") == "referred"


@pytest.mark.parametrize(
    "path", ["/zerodha/referred/wa/", "/zerodha/referred/wa", "/zerodha/referred/wa/NOPE"]
)
def test_no_or_bad_id_shows_popup_and_writes_nothing(seeded, path):
    resp = Client().get(path, **HUMAN)
    assert resp.status_code == 200
    assert b'name="kite_id"' in resp.content
    assert not Event.objects.filter(event_type="share_intent").exists()


def test_popup_entry_goes_to_referred_link_and_skip_uses_open_link(seeded):
    resp = Client().get("/zerodha/referred/wa/?kite_id=rj4521", **HUMAN)
    assert resp.status_code == 302 and resp.headers["Location"] == "/zerodha/referred/wa/RJ4521"
    skipped = _text(Client().get("/zerodha/referred/wa/?skip=1", **HUMAN))
    assert "*Complete online Process*\nhttps://gorefer.in/zerodha/open/wa\n" in skipped
    assert not ReferralIdentity.objects.filter(client_id="RJ4521").exists()


def test_other_channel_and_unknown_prefix_fall_back_never_serve(seeded):
    # The broken-link middleware turns the view's 404 into the default open link.
    assert fell_back(Client().get("/zerodha/referred/tg/RJ4521", **HUMAN))
    assert fell_back(Client().get("/nope/referred/wa/RJ4521", **HUMAN))
    assert not ReferralIdentity.objects.filter(client_id="RJ4521").exists()


def test_bot_gets_target_but_creates_nothing(seeded):
    bot = {"HTTP_USER_AGENT": "WhatsApp/2.23", "REMOTE_ADDR": "203.0.113.7"}
    resp = Client().get("/zerodha/referred/wa/RJ4521", **bot)
    assert resp.status_code == 302
    assert not ReferralIdentity.objects.filter(client_id="RJ4521").exists()


def test_copy_and_links_are_cascade_keys(seeded):
    """Rail E-6 spot test: message text and both link shapes come from config."""
    tenant = Tenant.objects.first()
    set_tenant(prefkeys.REFERRED_WA_MESSAGE, "Hi {process_link}", tenant_id=tenant.id)
    set_tenant(prefkeys.REFERRED_WA_PROCESS_PATH, "/open/wa", tenant_id=tenant.id)
    msg = referred_whatsapp_message(tenant, "RJ4521")
    assert msg.startswith("Hi https://gorefer.in/zerodha/open/wa")
    set_tenant(prefkeys.REFERRED_WA_MESSAGE, "broken {nope}", tenant_id=tenant.id)
    assert "Complete this 5 minute process" in referred_whatsapp_message(tenant, "RJ4521")
    set_tenant(prefkeys.REFERRED_WA_PROCESS_PATH, "no slash", tenant_id=tenant.id)
    set_tenant(prefkeys.REFERRED_WA_MESSAGE, "{process_link}", tenant_id=tenant.id)
    assert referred_whatsapp_message(tenant, "RJ4521").startswith("https://gorefer.in/zerodha/r/wa/RJ4521/continue")
