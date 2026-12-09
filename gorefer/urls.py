"""Root URL configuration.

Wires: the server-rendered home page, the Django Ninja API mount, the Django admin
(M7 base), and the redirect routes:
  - GET /r/{client_id}                     -> referral redirect (lazy journey + click)
  - GET /r/{channel}/{client_id}           -> same, channel carried as a PATH PREFIX
    (B1/ADR-028) so a WhatsApp dynamic URL button can keep the client_id LAST
  - GET /open                              -> partner-direct redirect (302, no r=)
  - GET /open/{channel}[/{language}]       -> same, tagged for attribution (a video
    link: /open/yt/hi = YouTube, Hindi); the tags never reach the partner
  - GET /{program}/open, /{program}/r/...  -> program-prefixed twins of the above
    (e.g. /zerodha/r/RJ4521); `{program}` is ReferralProgram.url_prefix — DATA, so
    no partner-named route exists. Registered LAST (see the block at the bottom).
  - GET /{program}/share/{channel}/{client_id} (+ the two recovery forms) -> twin of
    /share/..., behind the same ENABLE_SHARE_INTENT flag (also registered last).

Ordering note: the `{channel}` converter matches only 1–8 lowercase letters, and
the two-segment `/r/X/Y` form is what selects the channel route — so it can never
shadow the single-segment legacy `/r/{client_id}` (or its `/continue`). Within each
form the more specific `/continue` pattern is listed before the bare landing.
"""
from __future__ import annotations

from django.conf import settings
from django.contrib import admin
from django.urls import include, path, register_converter
from django.urls.converters import get_converters
from django.views.generic import TemplateView

from api.router import api
from apps.referrals.views import (
    channel_only_redirect,
    disclosure_page,
    og_card,
    og_card_named,
    partner_direct_redirect,
    prefixed_channel_only_redirect,
    prefixed_partner_direct_redirect,
    prefixed_referral_continue,
    prefixed_referral_prompt_view,
    prefixed_referral_redirect,
    prefixed_referred_intent_redirect,
    prefixed_referred_prompt_view,
    prefixed_share_intent_redirect,
    prefixed_share_prompt_view,
    privacy_policy_view,
    referral_continue,
    referral_prompt_view,
    referral_redirect,
    share_intent_redirect,
    share_prompt_view,
    share_recovery_view,
)
from gorefer.converters import ChannelConverter

# Register the {channel} path converter once. Guarded because this module can be
# imported more than once in a process (test reloads), and re-registering warns
# (RemovedInDjango60Warning) under Django 5.x.
if "channel" not in get_converters():
    register_converter(ChannelConverter, "channel")

urlpatterns = [
    path("", TemplateView.as_view(template_name="home.html"), name="home"),
    path("open", partner_direct_redirect, name="partner_direct"),
    path("open/<channel:channel>", partner_direct_redirect, name="partner_direct_channel"),
    path("open/<channel:channel>/<slug:lang>", partner_direct_redirect, name="partner_direct_channel_lang"),
    # Preview card v2 images (owner 2026-11-03) — public; 404 while the v2 switch is off.
    path("og/card.png", og_card, name="og_card"),
    path("og/card/<str:client_id>.png", og_card_named, name="og_card_named"),
    # Per-sub-broker disclosure page (B2 / ADR-031) — the canonical §4.4 host.
    path("d/<slug:slug>", disclosure_page, name="disclosure_page"),
    # Public, no-login DPDP privacy policy (T-148) — the landing form's consent
    # checkbox links here via the cascade-resolved `privacy_policy_url` config key.
    path("privacy", privacy_policy_view, name="privacy_policy"),
    # Channel-path form (B1): /r/{channel}/{client_id}[/continue]. Listed first; the
    # narrow {channel} converter keeps these from ever matching a legacy single id.
    path("r/<channel:channel>/<str:client_id>/continue", referral_continue, name="referral_continue_channel"),
    path("r/<channel:channel>/<str:client_id>", referral_redirect, name="referral_redirect_channel"),
    # Legacy single-segment form (M2/M3) — unchanged; still honours ?s=.
    # Channel with no client id (owner 2026-10-29): /r/wa/ behaves like /r/open — since
    # 2026-11-02 that is the Kite ID pop-up. The `str` converter never matches an empty
    # segment, so this cannot shadow any route here.
    path("r/<channel:channel>/", channel_only_redirect, name="referral_channel_only"),
    path("r/<str:client_id>/continue", referral_continue, name="referral_continue"),
    path("r/<str:client_id>", referral_redirect, name="referral_redirect"),
    # Bare /r/ and /r (no client_id at all) — the Kite ID pop-up (owner 2026-11-02;
    # was the T-122 soft-landing page), never a 404. Structurally disjoint from every
    # pattern above: the `str` converter never matches an empty segment, so these can't
    # shadow (or be shadowed by) them.
    path("r/", referral_prompt_view, name="referral_recovery_slash"),
    path("r", referral_prompt_view, name="referral_recovery_bare"),
    path("api/", api.urls),
]

# One-tap share endpoint (M-WATI-1). The ENTIRE route exists only when
# ENABLE_SHARE_INTENT is on (Constitution §4 — no dead UI/route when off).
if getattr(settings, "FEATURE_FLAGS", {}).get("ENABLE_SHARE_INTENT", False):
    urlpatterns.append(
        path("share/<channel:channel>/<str:client_id>", share_intent_redirect, name="share_intent")
    )
    # Missing/empty client_id — the sharer's Kite ID pop-up (owner 2026-11-02; was the
    # T-122 recovery page); same flag gate as the route above, since it serves exactly
    # that route's broken links. Both segment shapes
    # (trailing slash and bare) are disjoint from the pattern above, which requires a
    # non-empty client_id segment.
    urlpatterns.append(
        path("share/<channel:channel>/", share_prompt_view, name="share_recovery_slash")
    )
    urlpatterns.append(
        path("share/<channel:channel>", share_prompt_view, name="share_recovery_bare")
    )

# Read-only "Referral Records" page (T-051; client-id shape T-129). The ENTIRE route
# exists only when ENABLE_RECORDS_LINK is on — and it is a single GET; there is
# deliberately no POST sibling, because a link that arrives by forwarded WhatsApp
# message must not be able to change anything.
#
# Bare /rr/ and /rr (no value at all) are the T-122-style soft-landing recovery page
# — reusing `share_recovery_view` verbatim, the same as the /r/ and /r pair above, so
# a stripped-blank URL-button tap (the T-129 root cause) never 404s. Listed BEFORE
# `rr/<str:value>` for the same structural reason as `/r/`: the `str` converter never
# matches an empty segment, so these can't shadow (or be shadowed by) it.
if getattr(settings, "FEATURE_FLAGS", {}).get("ENABLE_RECORDS_LINK", False):
    from apps.accounts.records import records_view

    urlpatterns.append(path("rr/", share_recovery_view, name="records_recovery_slash"))
    urlpatterns.append(path("rr", share_recovery_view, name="records_recovery_bare"))
    urlpatterns.append(path("rr/<str:value>", records_view, name="records_link"))

# Tokened referral SHARE HUB (T-053) — the destination of a [Refer Link] button. Its own
# flag, separate from ENABLE_RECORDS_LINK: the two tokened pages ship independently, and
# the same signed token opens both. Also a single GET, for the same forwardability reason.
#
# T-064 adds the ONE exception to "no POST sibling": `/hub/{token}/opener`, which edits
# the referrer's OWN opening line and nothing else. It is safe to reach by forwarded
# link in the way the records page is not, because the only thing a holder of the token
# can change is text that the composer then appends the credit link and the disclosure
# line to — server-side, unconditionally. See apps/accounts/hub.py:hub_opener_view.
#
# T-075 (Phase 1 of the token -> login retirement) adds the LOGIN-GATED twin at the
# static, token-free `/hub`, mounted only when BOTH ENABLE_SHARE_HUB and
# ENABLE_CUSTOMER_LOGIN are on — it renders the same page from the session's identity,
# and with the login surface off there would be no door to send an anonymous visitor
# to. Listed BEFORE the tokened routes on purpose: `hub/<str:token>` would otherwise
# swallow `/hub/opener` as a token named "opener".
if (
    getattr(settings, "FEATURE_FLAGS", {}).get("ENABLE_SHARE_HUB", False)
    and getattr(settings, "FEATURE_FLAGS", {}).get("ENABLE_CUSTOMER_LOGIN", False)
):
    from apps.accounts.hub import hub_me_opener_view, hub_me_view

    urlpatterns.append(path("hub", hub_me_view, name="share_hub_me"))
    urlpatterns.append(path("hub/opener", hub_me_opener_view, name="share_hub_me_opener"))

if getattr(settings, "FEATURE_FLAGS", {}).get("ENABLE_SHARE_HUB", False):
    from apps.accounts.hub import hub_opener_view, hub_view

    urlpatterns.append(path("hub/<str:token>", hub_view, name="share_hub"))
    urlpatterns.append(path("hub/<str:token>/opener", hub_opener_view, name="share_hub_opener"))

# The M7 admin dashboard (custom, built from the mockups) + Django admin base,
# both gated by the feature flag (no dead UI when off).
if getattr(settings, "FEATURE_FLAGS", {}).get("ENABLE_ADMIN_DASHBOARD", True):
    from apps.tenants.access import is_super_admin

    # S2-06: Django admin is super-admin only too (stock check is just is_staff).
    admin.site.has_permission = lambda request: is_super_admin(request.user)
    urlpatterns.append(path("django-admin/", admin.site.urls))
    urlpatterns.append(path("admin-panel/", include("apps.dashboard.urls")))
    # Messaging-campaign config CRUD (T-124 W1) — same gate, own sub-app so the
    # dashboard app doesn't have to know about apps.campaigns' models.
    urlpatterns.append(path("admin-panel/campaigns/", include("apps.campaigns.urls")))

# Referrer self-service login + My Referrals (M13). The ENTIRE surface exists only
# when ENABLE_CUSTOMER_LOGIN is on (Constitution §4 — no dead UI when off).
if getattr(settings, "FEATURE_FLAGS", {}).get("ENABLE_CUSTOMER_LOGIN", False):
    urlpatterns.append(path("", include("apps.accounts.urls")))

# Program-prefixed twins of /open and /r/... (owner decision 2026-10-29) — e.g.
# /zerodha/open, /zerodha/r/open, /zerodha/r/RJ4521, /zerodha/r/wa/RJ4521. The first
# segment is matched against ReferralProgram.url_prefix in the view (unknown word ->
# 404), so the route itself names no partner. Appended LAST on purpose: a leading
# `<slug>` segment is wide, and Django takes the first match — registering after every
# other pattern means these can only ever catch a URL nothing else claims, so no
# existing link changes behaviour. Same ordering rules as the bare /r/ block above.
urlpatterns += [
    path("<slug:program_prefix>/open", prefixed_partner_direct_redirect, name="partner_direct_prefixed"),
    path("<slug:program_prefix>/open/<channel:channel>", prefixed_partner_direct_redirect,
         name="partner_direct_channel_prefixed"),
    path("<slug:program_prefix>/open/<channel:channel>/<slug:lang>", prefixed_partner_direct_redirect,
         name="partner_direct_channel_lang_prefixed"),
    path(
        "<slug:program_prefix>/r/<channel:channel>/<str:client_id>/continue",
        prefixed_referral_continue, name="referral_continue_channel_prefixed",
    ),
    path(
        "<slug:program_prefix>/r/<channel:channel>/<str:client_id>",
        prefixed_referral_redirect, name="referral_redirect_channel_prefixed",
    ),
    path("<slug:program_prefix>/r/<str:client_id>/continue", prefixed_referral_continue,
         name="referral_continue_prefixed"),
    path("<slug:program_prefix>/r/<str:client_id>", prefixed_referral_redirect,
         name="referral_redirect_prefixed"),
    path("<slug:program_prefix>/r/", prefixed_referral_prompt_view, name="referral_recovery_slash_prefixed"),
    path("<slug:program_prefix>/r", prefixed_referral_prompt_view, name="referral_recovery_bare_prefixed"),
    path("<slug:program_prefix>/r/<channel:channel>/", prefixed_channel_only_redirect,
         name="referral_channel_only_prefixed"),
]

# Program-prefixed twins of /share/... — same ENABLE_SHARE_INTENT gate as the bare
# routes (flag off -> these routes do not exist either) and, like the block above,
# appended after every other pattern so nothing existing can be shadowed.
if getattr(settings, "FEATURE_FLAGS", {}).get("ENABLE_SHARE_INTENT", False):
    urlpatterns += [
        path(
            "<slug:program_prefix>/share/<channel:channel>/<str:client_id>",
            prefixed_share_intent_redirect, name="share_intent_prefixed",
        ),
        path("<slug:program_prefix>/share/<channel:channel>/", prefixed_share_prompt_view,
             name="share_recovery_slash_prefixed"),
        path("<slug:program_prefix>/share/<channel:channel>", prefixed_share_prompt_view,
             name="share_recovery_bare_prefixed"),
        # Referred-person WhatsApp link (owner 2026-12-09). Prefixed only; same flag gate.
        path("<slug:program_prefix>/referred/<channel:channel>/<str:client_id>",
             prefixed_referred_intent_redirect, name="referred_intent_prefixed"),
        path("<slug:program_prefix>/referred/<channel:channel>/", prefixed_referred_prompt_view,
             name="referred_recovery_slash_prefixed"),
        path("<slug:program_prefix>/referred/<channel:channel>", prefixed_referred_prompt_view,
             name="referred_recovery_bare_prefixed"),
    ]
