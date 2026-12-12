# Telegram daily report delivery

Owner decision 2026-12-12: the daily report moves from WhatsApp to Telegram. Mock-up (tabs 1 and 2) approved by the owner the same day.

| | |
|---|---|
| Setting | `report_delivery_channel` (cascade, Preferences > Messaging engine): `whatsapp` (default, unchanged), `telegram`, `off` |
| Send time | the existing `messaging_digest_send_hour_ist` (hour only; the mock-up showed HH:MM, not built) |
| Cascade-only keys | `report_page_url` (button target, default the report page), `report_telegram_button_label`, `report_telegram_title` |
| Secrets (server env only) | `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` — never config, never committed |
| Code | `apps/integrations/telegram/client.py` (Bot API, urllib, never raises, never logs the token); domain code calls `apps.integrations.services.send_telegram_report` |
| Content | plain text, same numbers as the WhatsApp digest, one URL button to `/admin-panel/report` (staff Google sign-in lands on that page) |
| Observability | one PII-free Event per send: `kind=funnel_digest`, `channel=telegram`, `outcome=sent|failed` |

## Owner steps (once)
1. In Telegram message @BotFather, send `/newbot`, choose a name and a username ending in `bot`, copy the token.
2. Open the new bot and press Start. Open `https://api.telegram.org/bot<TOKEN>/getUpdates` and note `chat.id`.
3. Put both values in the prod `.env`, restart `gorefer-qcluster`.
4. Set `report_delivery_channel` to `telegram` on the Preferences screen.
5. The 9 AM schedule `funnel_digest_daily` was switched off on 2026-12-12 (`repeats=0`). Set `repeats` back to `-1` for it to run.

## Not covered
Delivery to the chat is confirmed by Telegram's own `ok:true` reply. There is no read receipt.
