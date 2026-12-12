"""Telegram delivery adapter (vendor side of the integrations boundary, ADR-045).

Domain code never imports this package directly; it calls
`apps.integrations.services.send_telegram_report`.
"""
