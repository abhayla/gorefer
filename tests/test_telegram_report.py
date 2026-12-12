"""Telegram daily report delivery (owner 2026-12-12, mock-up approved).

Locks down: the channel is a cascade setting (default keeps WhatsApp), "off" sends
nothing, "telegram" sends the approved plain-text report with the report-page button and
never touches WhatsApp, the Preferences validator accepts only the three values, and the
client never raises or leaks the bot token.
"""
from __future__ import annotations

import io
import json
import urllib.error
from datetime import date

import pytest
from django.core.management import call_command

from apps.campaigns import digest
from apps.config.cascade import set_tenant
from apps.config.preferences import (
    REPORT_DELIVERY_CHANNEL,
    REPORT_DELIVERY_CHANNEL_DEFAULT,
    REPORT_PAGE_URL,
)
from apps.dashboard import preferences_service
from apps.events import vocab
from apps.events.models import Event
from apps.integrations.telegram import client
from apps.integrations.zoho.read import SendQueueCounts
from apps.tenants.models import Tenant

pytestmark = pytest.mark.django_db

DAY = date(2026, 12, 11)


@pytest.fixture
def tenant(db):
    call_command("seed_program")
    return Tenant.objects.get(slug="pifs")


class _FakeCrmRead:
    def fetch_send_queue_counts(self, *, date_ist):
        return SendQueueCounts(
            date_ist=str(date_ist),
            referral={"SENT": 31, "FAILED": 6, "SUPPRESSED_CAPPED": 2, "PENDING": 1},
            other={},
        )


class _BoomMessaging:
    def __getattr__(self, name):
        raise AssertionError("WhatsApp must not be touched on the telegram channel")


def test_default_channel_is_whatsapp(tenant):
    assert REPORT_DELIVERY_CHANNEL_DEFAULT == "whatsapp"
    assert digest._report_channel(tenant.id) == "whatsapp"


def test_unknown_channel_value_falls_back_to_default(tenant):
    set_tenant(REPORT_DELIVERY_CHANNEL, "carrier-pigeon", tenant_id=tenant.id)
    assert digest._report_channel(tenant.id) == "whatsapp"


def test_off_sends_nothing(tenant, monkeypatch):
    set_tenant(REPORT_DELIVERY_CHANNEL, "off", tenant_id=tenant.id)
    monkeypatch.setattr(digest, "get_messaging_port", lambda: _BoomMessaging())
    sent = []
    monkeypatch.setattr(client, "send_message", lambda *a, **k: sent.append(1))
    result = digest.run_digest_for_tenant(tenant, day=DAY)
    assert result == {"skipped": True, "reason": "report delivery is off"}
    assert sent == []


def test_telegram_channel_sends_approved_text_and_button(tenant, monkeypatch):
    set_tenant(REPORT_DELIVERY_CHANNEL, "telegram", tenant_id=tenant.id)
    monkeypatch.setattr(digest, "get_crm_read_port", lambda: _FakeCrmRead())
    monkeypatch.setattr(digest, "get_messaging_port", lambda: _BoomMessaging())
    calls = []

    def fake_send(text, *, button_url="", button_label=""):
        calls.append((text, button_url, button_label))
        return {"ok": True, "status": 200, "error": ""}

    monkeypatch.setattr(client, "send_message", fake_send)
    result = digest.run_digest_for_tenant(tenant, day=DAY)

    assert result["outcome"] == "sent" and result["channel"] == "telegram"
    (text, url, label), = calls
    assert text.startswith("GoRefer daily report")
    assert "11 Dec 2026" in text
    assert "Sent 40 · Delivered 31\nNot delivered 9 · Rate 78%" in text
    assert max(len(line) for line in text.splitlines()) <= 38  # no wrap in a phone bubble
    assert "Messaging" in text and "Referral funnel" in text and "Top referrer: none" in text
    assert url == "https://gorefer.in/admin-panel/report"
    assert label == "Open full report page"
    assert Event.objects.for_tenant(tenant).filter(
        event_type=vocab.NOTIFICATION, metadata__kind=digest.EVENT_KIND_DIGEST,
        metadata__channel="telegram", metadata__outcome="sent",
    ).count() == 1


def test_report_url_comes_from_config(tenant, monkeypatch):
    set_tenant(REPORT_DELIVERY_CHANNEL, "telegram", tenant_id=tenant.id)
    set_tenant(REPORT_PAGE_URL, "https://example.org/r", tenant_id=tenant.id)
    monkeypatch.setattr(digest, "get_crm_read_port", lambda: _FakeCrmRead())
    seen = []
    monkeypatch.setattr(
        client, "send_message",
        lambda text, *, button_url="", button_label="": seen.append(button_url) or {"ok": True},
    )
    digest.run_digest_for_tenant(tenant, day=DAY)
    assert seen == ["https://example.org/r"]


def test_failed_telegram_send_is_recorded_not_raised(tenant, monkeypatch):
    set_tenant(REPORT_DELIVERY_CHANNEL, "telegram", tenant_id=tenant.id)
    monkeypatch.setattr(digest, "get_crm_read_port", lambda: _FakeCrmRead())
    monkeypatch.setattr(
        client, "send_message", lambda *a, **k: {"ok": False, "status": 401, "error": "Unauthorized"}
    )
    result = digest.run_digest_for_tenant(tenant, day=DAY)
    assert result["outcome"] == "failed" and result["error"] == "Unauthorized"


def test_preferences_validator_accepts_only_the_three_channels(tenant):
    notices = preferences_service._save_messaging_engine(tenant.id, {REPORT_DELIVERY_CHANNEL: "Telegram"})
    assert notices == [] and digest._report_channel(tenant.id) == "telegram"
    notices = preferences_service._save_messaging_engine(tenant.id, {REPORT_DELIVERY_CHANNEL: "sms"})
    assert notices and digest._report_channel(tenant.id) == "telegram"


# --------------------------------------------------------------------------- client


def test_client_not_configured_does_not_call_network(monkeypatch):
    monkeypatch.delenv("TELEGRAM_BOT_TOKEN", raising=False)
    monkeypatch.delenv("TELEGRAM_CHAT_ID", raising=False)
    monkeypatch.setattr(
        client.urllib.request, "urlopen", lambda *a, **k: pytest.fail("network call without credentials")
    )
    assert client.send_message("hi") == {"ok": False, "status": None, "error": "not configured"}


class _Resp:
    def __init__(self, body, code=200):
        self._b, self._c = json.dumps(body).encode(), code

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def getcode(self):
        return self._c

    def read(self):
        return self._b


def test_client_posts_button_and_trusts_ok_field(monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "123:SECRET")
    monkeypatch.setenv("TELEGRAM_CHAT_ID", "42")
    seen = {}

    def fake_urlopen(req, timeout):
        seen["url"], seen["body"] = req.full_url, json.loads(req.data)
        return _Resp({"ok": True})

    monkeypatch.setattr(client.urllib.request, "urlopen", fake_urlopen)
    out = client.send_message("hello", button_url="https://gorefer.in/x", button_label="Open")
    assert out["ok"] is True
    assert seen["url"].endswith("/bot123:SECRET/sendMessage")
    assert seen["body"]["chat_id"] == "42"
    assert seen["body"]["reply_markup"]["inline_keyboard"][0][0]["url"] == "https://gorefer.in/x"


def test_client_non_https_button_is_dropped(monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "t")
    monkeypatch.setenv("TELEGRAM_CHAT_ID", "1")
    seen = {}
    monkeypatch.setattr(
        client.urllib.request, "urlopen",
        lambda req, timeout: seen.update(body=json.loads(req.data)) or _Resp({"ok": True}),
    )
    client.send_message("hello", button_url="http://insecure", button_label="Open")
    assert "reply_markup" not in seen["body"]


def test_client_http_error_never_leaks_token(monkeypatch, caplog):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "123:SECRET")
    monkeypatch.setenv("TELEGRAM_CHAT_ID", "42")

    def boom(req, timeout):
        raise urllib.error.HTTPError(
            req.full_url, 401, "Unauthorized", {}, io.BytesIO(b'{"ok":false,"description":"Unauthorized"}')
        )

    monkeypatch.setattr(client.urllib.request, "urlopen", boom)
    with caplog.at_level("DEBUG"):
        out = client.send_message("hello")
    assert out == {"ok": False, "status": 401, "error": "Unauthorized"}
    assert "SECRET" not in caplog.text and "SECRET" not in json.dumps(out)
