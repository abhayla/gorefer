"""Thin, zero-dependency Telegram Bot API client for the daily report.

One call: `send_message`. It never raises (a dead Telegram must not break the schedule
loop) and never logs or returns the bot token. Credentials come from env only —
TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID — never from config or the repo.
"""
from __future__ import annotations

import json
import logging
import os
import urllib.error
import urllib.request

logger = logging.getLogger("gorefer.telegram")

API_BASE = "https://api.telegram.org"
TIMEOUT_SECONDS = 10


def configured() -> bool:
    return bool(os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID"))


def send_message(text: str, *, button_url: str = "", button_label: str = "") -> dict:
    """Send one plain-text message (optionally with one URL button) to the configured chat.

    Returns {"ok": bool, "status": int|None, "error": str}. Success means Telegram's own
    reply said ok=true (the API confirms delivery to the chat synchronously).
    """
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat_id:
        logger.warning("TELEGRAM_BOT_TOKEN/TELEGRAM_CHAT_ID not set — report not sent")
        return {"ok": False, "status": None, "error": "not configured"}

    payload: dict = {"chat_id": chat_id, "text": text[:4000], "disable_web_page_preview": True}
    if button_url and button_label and button_url.startswith("https://"):
        payload["reply_markup"] = {"inline_keyboard": [[{"text": button_label[:60], "url": button_url}]]}

    req = urllib.request.Request(
        f"{API_BASE}/bot{token}/sendMessage",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
            status = resp.getcode()
            body = json.loads(resp.read().decode("utf-8", "replace") or "{}")
        ok = bool(body.get("ok"))
        return {"ok": ok, "status": status, "error": "" if ok else str(body.get("description", ""))[:200]}
    except urllib.error.HTTPError as exc:
        # Do not echo the URL (it contains the token); the status + Telegram's reason suffice.
        reason = ""
        try:
            reason = str(json.loads(exc.read().decode("utf-8", "replace")).get("description", ""))[:200]
        except Exception:
            pass
        logger.warning("telegram send rejected: HTTP %s %s", exc.code, reason)
        return {"ok": False, "status": exc.code, "error": reason or "http error"}
    except Exception as exc:  # network down, timeout, bad JSON
        logger.warning("telegram send failed: %s", type(exc).__name__)
        return {"ok": False, "status": None, "error": type(exc).__name__}
