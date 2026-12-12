"""Preference config keys — the tenant-tier settings the Preferences screen owns.

One home for the key NAMES + their central defaults (config-over-code: no scattered
string literals in views/templates). Each key is a plain (unlocked) cascade key, so a
tenant override at the GLOBAL tier wins over the central default (ADR-022, ADR-034).
Compliance-locked keys (the incentive claim, AP disclosure block, NSE AP no.) are NOT
here — they resolve from central only and the screen never writes them.

`LANDING_MODE` is set THROUGH the Preferences screen, never a backend override
(ADR-034). The ADR-032 disclosure coupling (`direct` only when a live /d/{slug}
exists) is enforced at the screen (see apps/referrals/landing_mode.has_live_disclosure_page).
"""
from __future__ import annotations

from django.conf import settings

from .cascade import resolve

# --- Key names (single source; referenced everywhere by constant, never literal) ---
LANDING_MODE = "landing_mode"
SHARE_SHOW_REWARD = "share_show_reward"
REFERRER_REWARD_CLAIM = "referrer_reward_claim"
SUPPORT_HELPLINE_PHONE = "support_helpline_phone"
WATI_BUSINESS_NUMBER = "wati_business_number"
SHARE_CHANNELS_ALLOWLIST = "share_channels_allowlist"
ENABLE_ASSISTED_REFERRAL = "enable_assisted_referral"

# --- Share/redirect recovery page (T-122) -------------------------------------------
# GET /share/{channel}/ (missing client_id), GET /r/, GET /r — the soft-landing page
# for a link that fell out of its client_id (Zoho field-mapping bug sent WhatsApp
# template URL buttons with a blank {{client_id}}). Copy + the wa.me pre-fill are
# cascade keys (rail E-6 / §6d) so the owner can reword the recovery message without a
# deploy; the WATI business NUMBER is not duplicated here — it reuses WATI_BUSINESS_NUMBER
# above. Defaults are the shipped literals, so an unseeded database renders identically.
SHARE_RECOVERY_HEADLINE = "share_recovery_headline"
SHARE_RECOVERY_HEADLINE_DEFAULT = "We couldn't load your personal referral link"

SHARE_RECOVERY_BODY = "share_recovery_body"
SHARE_RECOVERY_BODY_DEFAULT = (
    "The link you followed is missing a piece. Message us on WhatsApp and we'll send "
    "you your referral link right away."
)

SHARE_RECOVERY_BUTTON_LABEL = "share_recovery_button_label"
SHARE_RECOVERY_BUTTON_LABEL_DEFAULT = "Message us on WhatsApp"

SHARE_RECOVERY_PREFILL = "share_recovery_prefill_text"
SHARE_RECOVERY_PREFILL_DEFAULT = "Hi, I need my referral link"

# --- Kite ID pop-up (owner decision 2026-11-02) ---------------------------------------
# A referral or share link whose id is missing, malformed or an obvious placeholder
# (/r/wa/KITEID, /share/wa/YOUR_KITE_ID, /r/wa/) shows a pop-up asking for the Kite ID
# instead of a dead end. Every word on it is a cascade key (rail E-6 / §6d), edited in the
# Preferences "Kite ID pop-up" section. `{program_brand}` renders the program's brand
# (T-059), so the copy is partner-neutral. Two audiences: on /r/ links the visitor is the
# FRIEND (asked for the referrer's id); on /share/ links it is the REFERRER (own id).
# `{channel}` renders the share platform's name (WhatsApp, Facebook, X, Telegram).
KITE_PROMPT_REF_TITLE = "kite_prompt_referral_title"
KITE_PROMPT_REF_TITLE_DEFAULT = "Who referred you?"
KITE_PROMPT_REF_TEXT = "kite_prompt_referral_text"
KITE_PROMPT_REF_TEXT_DEFAULT = (
    "Enter the Kite ID of the friend who shared this link, so they get credit when you "
    "open your {program_brand} account."
)
KITE_PROMPT_REF_LABEL = "kite_prompt_referral_label"
KITE_PROMPT_REF_LABEL_DEFAULT = "Your friend's Kite ID"
KITE_PROMPT_REF_BUTTON = "kite_prompt_referral_button"
KITE_PROMPT_REF_BUTTON_DEFAULT = "Continue to {program_brand}"
KITE_PROMPT_REF_SKIP = "kite_prompt_referral_skip"
KITE_PROMPT_REF_SKIP_DEFAULT = "I don't have one, continue"
KITE_PROMPT_REF_FOOT = "kite_prompt_referral_footnote"
KITE_PROMPT_REF_FOOT_DEFAULT = "You can open your account either way."

KITE_PROMPT_SHARE_TITLE = "kite_prompt_share_title"
KITE_PROMPT_SHARE_TITLE_DEFAULT = "Enter your Kite ID"
KITE_PROMPT_SHARE_TEXT = "kite_prompt_share_text"
KITE_PROMPT_SHARE_TEXT_DEFAULT = (
    "Your referral link needs your Kite ID, so you get credit when friends open an "
    "account through it."
)
KITE_PROMPT_SHARE_LABEL = "kite_prompt_share_label"
KITE_PROMPT_SHARE_LABEL_DEFAULT = "Your Kite ID"
KITE_PROMPT_SHARE_BUTTON = "kite_prompt_share_button"
KITE_PROMPT_SHARE_BUTTON_DEFAULT = "Share on {channel}"  # {channel}: WhatsApp, Facebook, X, Telegram
KITE_PROMPT_SHARE_SKIP = "kite_prompt_share_skip"
KITE_PROMPT_SHARE_SKIP_DEFAULT = "Share without my ID"
KITE_PROMPT_SHARE_FOOT = "kite_prompt_share_footnote"
KITE_PROMPT_SHARE_FOOT_DEFAULT = (
    "Without your ID, friends can still open an account, but you won't be credited."
)

KITE_PROMPT_HINT = "kite_prompt_hint"
KITE_PROMPT_HINT_DEFAULT = (
    "6 characters, starting with a letter. It's on the profile screen of the Kite app."
)
KITE_PROMPT_ERROR_EMPTY = "kite_prompt_error_empty"
KITE_PROMPT_ERROR_EMPTY_DEFAULT = "Enter a Kite ID, or use the link below to continue without one."
KITE_PROMPT_ERROR_SHAPE = "kite_prompt_error_shape"
KITE_PROMPT_ERROR_SHAPE_DEFAULT = (
    "This doesn't look like a Kite ID. It has 6 characters and starts with a letter, like AB1234."
)
KITE_PROMPT_ERROR_PLACEHOLDER = "kite_prompt_error_placeholder"
KITE_PROMPT_ERROR_PLACEHOLDER_DEFAULT = "That is an example, not a real ID. Enter the actual Kite ID."

# Obvious placeholder words that are never a real id (read by
# apps.referrals.validators.validate_client_id_for). JSON list, or comma-separated text
# when saved from the Preferences screen; compared uppercase, letters and digits only.
CLIENT_ID_PLACEHOLDER_WORDS = "client_id_placeholder_words"
CLIENT_ID_PLACEHOLDER_WORDS_DEFAULT = [
    "KITEID", "YOURID", "MYID", "CLIENT", "CLIENTID", "USERID", "KITEUSERID",
    "ZERODHAID", "REFERRALID", "REFID", "XXXXXX", "ABCDEF",
]

# The rows the Preferences "Kite ID pop-up" section renders + persists, in display order
# (same data-driven shape as MESSAGING_ENGINE_FIELDS: a new string is a row, not markup).
KITE_PROMPT_FIELDS = [
    (KITE_PROMPT_REF_TITLE, "Referral link: heading", KITE_PROMPT_REF_TITLE_DEFAULT),
    (KITE_PROMPT_REF_TEXT, "Referral link: message", KITE_PROMPT_REF_TEXT_DEFAULT),
    (KITE_PROMPT_REF_LABEL, "Referral link: box label", KITE_PROMPT_REF_LABEL_DEFAULT),
    (KITE_PROMPT_REF_BUTTON, "Referral link: button", KITE_PROMPT_REF_BUTTON_DEFAULT),
    (KITE_PROMPT_REF_SKIP, "Referral link: skip link", KITE_PROMPT_REF_SKIP_DEFAULT),
    (KITE_PROMPT_REF_FOOT, "Referral link: footnote", KITE_PROMPT_REF_FOOT_DEFAULT),
    (KITE_PROMPT_SHARE_TITLE, "Share link: heading", KITE_PROMPT_SHARE_TITLE_DEFAULT),
    (KITE_PROMPT_SHARE_TEXT, "Share link: message", KITE_PROMPT_SHARE_TEXT_DEFAULT),
    (KITE_PROMPT_SHARE_LABEL, "Share link: box label", KITE_PROMPT_SHARE_LABEL_DEFAULT),
    (KITE_PROMPT_SHARE_BUTTON, "Share link: button", KITE_PROMPT_SHARE_BUTTON_DEFAULT),
    (KITE_PROMPT_SHARE_SKIP, "Share link: skip link", KITE_PROMPT_SHARE_SKIP_DEFAULT),
    (KITE_PROMPT_SHARE_FOOT, "Share link: footnote", KITE_PROMPT_SHARE_FOOT_DEFAULT),
    (KITE_PROMPT_HINT, "Hint under the box", KITE_PROMPT_HINT_DEFAULT),
    (KITE_PROMPT_ERROR_EMPTY, "Error: nothing entered", KITE_PROMPT_ERROR_EMPTY_DEFAULT),
    (KITE_PROMPT_ERROR_SHAPE, "Error: wrong shape", KITE_PROMPT_ERROR_SHAPE_DEFAULT),
    (KITE_PROMPT_ERROR_PLACEHOLDER, "Error: placeholder entered", KITE_PROMPT_ERROR_PLACEHOLDER_DEFAULT),
    (
        CLIENT_ID_PLACEHOLDER_WORDS,
        "Placeholder words (comma-separated; never treated as a real ID)",
        ", ".join(CLIENT_ID_PLACEHOLDER_WORDS_DEFAULT),
    ),
]


# --- Link preview card v2 (owner 2026-11-03) ----------------------------------------
# Two tenant switches, both default OFF: with v2 off every public output is byte-identical
# to the v1 card. The name switch only matters when v2 is on.
PREVIEW_CARD_V2_ENABLED = "preview_card_v2_enabled"
PREVIEW_CARD_NAME_ENABLED = "preview_card_referrer_name_enabled"
# Which Zoho `Account_Type` counts as "a client of this program's broker" for the name
# rule (owner 2026-11-03: every Zoho client with a Zerodha account). Config, not code.
PREVIEW_CARD_NAME_ACCOUNT_TYPE = "preview_card_name_account_type"
PREVIEW_CARD_NAME_ACCOUNT_TYPE_DEFAULT = "Zerodha"
# Every word on the card and in its preview title is a key (rail E-6). `{first_name}` is
# substituted with a plain str.replace, so a stray brace in operator copy cannot break it.
PREVIEW_CARD_EYEBROW = "preview_card_eyebrow"
PREVIEW_CARD_EYEBROW_DEFAULT = "YOU'VE BEEN PERSONALLY INVITED"
PREVIEW_CARD_NAMED_EYEBROW = "preview_card_named_eyebrow"
PREVIEW_CARD_NAMED_EYEBROW_DEFAULT = "{first_name} INVITED YOU"
PREVIEW_CARD_HEADLINE = "preview_card_headline"
PREVIEW_CARD_HEADLINE_DEFAULT = "Open your Zerodha account online"
PREVIEW_CARD_PRICE_BIG = "preview_card_price_big"
PREVIEW_CARD_PRICE_BIG_DEFAULT = "₹0"
PREVIEW_CARD_PRICE_REST = "preview_card_price_rest"
PREVIEW_CARD_PRICE_REST_DEFAULT = "account opening"
PREVIEW_CARD_DOCS_LINE = "preview_card_docs_line"
PREVIEW_CARD_DOCS_LINE_DEFAULT = "Keep PAN, Aadhaar-linked mobile & bank details ready."
PREVIEW_CARD_CTA = "preview_card_cta"
PREVIEW_CARD_CTA_DEFAULT = "Tap to start  →"
PREVIEW_CARD_OG_TITLE = "preview_card_og_title"
PREVIEW_CARD_OG_TITLE_DEFAULT = "Open your Zerodha account online — ₹0 account opening"
PREVIEW_CARD_OG_TITLE_NAMED = "preview_card_og_title_named"
PREVIEW_CARD_OG_TITLE_NAMED_DEFAULT = "{first_name} invited you — open your Zerodha account online"
PREVIEW_CARD_OG_DESCRIPTION = "preview_card_og_description"
PREVIEW_CARD_OG_DESCRIPTION_DEFAULT = (
    "You've been personally invited. Keep PAN, Aadhaar-linked mobile & bank details ready. "
    + settings.MARKET_RISK_WARNING
)
PREVIEW_CARD_OG_SITE_NAME = "preview_card_og_site_name"
PREVIEW_CARD_OG_SITE_NAME_DEFAULT = "GoRefer"

PREVIEW_CARD_FIELDS = [
    (PREVIEW_CARD_EYEBROW, "Card: top line", PREVIEW_CARD_EYEBROW_DEFAULT),
    (PREVIEW_CARD_NAMED_EYEBROW, "Card: top line with the referrer's name",
     PREVIEW_CARD_NAMED_EYEBROW_DEFAULT),
    (PREVIEW_CARD_HEADLINE, "Card: headline", PREVIEW_CARD_HEADLINE_DEFAULT),
    (PREVIEW_CARD_PRICE_BIG, "Card: price (big)", PREVIEW_CARD_PRICE_BIG_DEFAULT),
    (PREVIEW_CARD_PRICE_REST, "Card: price (rest)", PREVIEW_CARD_PRICE_REST_DEFAULT),
    (PREVIEW_CARD_DOCS_LINE, "Card: documents line", PREVIEW_CARD_DOCS_LINE_DEFAULT),
    (PREVIEW_CARD_CTA, "Card: tap button", PREVIEW_CARD_CTA_DEFAULT),
    (PREVIEW_CARD_OG_TITLE, "Preview title", PREVIEW_CARD_OG_TITLE_DEFAULT),
    (PREVIEW_CARD_OG_TITLE_NAMED, "Preview title with the referrer's name",
     PREVIEW_CARD_OG_TITLE_NAMED_DEFAULT),
    (PREVIEW_CARD_OG_DESCRIPTION, "Preview description", PREVIEW_CARD_OG_DESCRIPTION_DEFAULT),
    (PREVIEW_CARD_OG_SITE_NAME, "Preview site name", PREVIEW_CARD_OG_SITE_NAME_DEFAULT),
]

# My Referrals "Your link preview" box (shown only when both switches are on).
MY_PREVIEW_HEADING = "my_preview_heading"
MY_PREVIEW_HELP = "my_preview_help"
MY_PREVIEW_NAME_LABEL = "my_preview_name_label"
MY_PREVIEW_SWITCH_LABEL = "my_preview_switch_label"
MY_PREVIEW_SAVE = "my_preview_save"
MY_PREVIEW_SAVED = "my_preview_saved"
MY_PREVIEW_ERROR = "my_preview_error"
MY_PREVIEW_FIELDS = [
    (MY_PREVIEW_HEADING, "My Referrals: heading", "Your link preview"),
    (MY_PREVIEW_HELP, "My Referrals: help text",
     "Friends see this card when you share your link. Turn the switch off to show the card "
     "without your name."),
    (MY_PREVIEW_NAME_LABEL, "My Referrals: name box label", "First name to show"),
    (MY_PREVIEW_SWITCH_LABEL, "My Referrals: switch label", "Show my first name on my link preview"),
    (MY_PREVIEW_SAVE, "My Referrals: save button", "Save"),
    (MY_PREVIEW_SAVED, "My Referrals: saved message", "Saved. New shares will show this card."),
    (MY_PREVIEW_ERROR, "My Referrals: error message",
     "Use your first name in English letters only (2–15 letters)."),
]


def preview_card_fields_view(tenant_id: int | None = None) -> list[dict]:
    """Rows for the Preferences 'Link preview card' section: form key, label, current value."""
    return [
        {"form_key": key, "label": label, "default": default,
         "value": resolve(key, tenant_id=tenant_id, default=default)}
        for key, label, default in PREVIEW_CARD_FIELDS + MY_PREVIEW_FIELDS
    ]


def kite_prompt_fields_view(tenant_id: int | None = None) -> list[dict]:
    """Rows for the Preferences 'Kite ID pop-up' section: form key, label, current value."""
    rows = []
    for key, label, default in KITE_PROMPT_FIELDS:
        value = resolve(key, tenant_id=tenant_id, default=default)
        if isinstance(value, (list, tuple)):
            value = ", ".join(str(v) for v in value)
        rows.append({"form_key": key, "label": label, "value": value, "default": default})
    return rows


# --- Records magic link (T-051; behind ENABLE_RECORDS_LINK) ------------------------
# How long a WhatsApp [Referral Records] link stays usable. A cascade key, not a
# literal (rail E-6 / §6d): shortening the window has to take effect on links ALREADY
# in people's chat history, which a code constant could never do without a re-send.
# Not on the Preferences screen yet — the surface it governs ships flag-OFF.
RECORDS_LINK_TTL_DAYS = "records_link_ttl_days"
RECORDS_LINK_TTL_DAYS_DEFAULT = 90

# --- Token mint (T-054) -----------------------------------------------------------
# `record_date` in a mint response is pasted straight into a message body ("as per our
# records dated …"), so the strftime pattern that renders it is a cascade key, not a
# literal (rail E-6 / §6d): the owner can switch "07 Aug 2026" to "07/08/2026" without
# a deploy. A pattern strftime rejects falls back to this default (api/records_tokens).
RECORDS_MINT_DATE_FORMAT = "records_mint_date_format"
RECORDS_MINT_DATE_FORMAT_DEFAULT = "%d %b %Y"

# --- Records-link operator send (T-057; `send_records_links` management command) --
# The approved UTILITY template the command sends — a cascade key (rail E-6 / §6d) so
# a re-cut template name swaps in with no deploy, exactly like `notify_template_name`.
RECORDS_LINK_TEMPLATE_EN = "records_link_template_en"
RECORDS_LINK_TEMPLATE_EN_DEFAULT = "gr_platform_gorefer_refrecord_en_2026_08_07"

# Per-run send cap. A literal here would mean a bad `--client-ids` list could only be
# bounded by a deploy; a cascade key lets the owner tighten/loosen it without one.
RECORDS_LINK_SEND_MAX_PER_RUN = "records_link_send_max_per_run"
RECORDS_LINK_SEND_MAX_PER_RUN_DEFAULT = 50

# Minimum days between two records-link sends to the same client_id — the anti-spam
# floor mirroring `followup_min_gap_minutes`'s reasoning at a slower cadence.
RECORDS_LINK_SEND_MIN_GAP_DAYS = "records_link_send_min_gap_days"
RECORDS_LINK_SEND_MIN_GAP_DAYS_DEFAULT = 7

# --- Referral invite per-recipient send (T-073; `send_invite_links` command) -------
# The invite template carries a SERVER-COMPUTED {{token}} behind its share-hub URL
# button, so it can only be sent by a sender that mints one PER RECIPIENT — a
# dashboard broadcast would fill that variable from a contact attribute nobody sets
# and ship a dead `…/hub/` link to every recipient. Three cascade keys (rail E-6 /
# §6d), matching the records-link family's shape: template name, per-run cap, and
# the anti-spam min-gap. The template named here is a DRAFT at Meta today, and the
# sender refuses to send an unapproved template — this ships as CAPABILITY only, it
# fires no blast.
INVITE_TEMPLATE_EN = "invite_template_en"
INVITE_TEMPLATE_EN_DEFAULT = "gr_brokers_zerodha_referandearn_invite_en_2026_08_10"

INVITE_SEND_MAX_PER_RUN = "invite_send_max_per_run"
INVITE_SEND_MAX_PER_RUN_DEFAULT = 50

INVITE_SEND_MIN_GAP_DAYS = "invite_send_min_gap_days"
INVITE_SEND_MIN_GAP_DAYS_DEFAULT = 30

# --- Referrer conversion congrats (T-058; P-01/Gap 5) ------------------------------
# The one-time "your referral just opened their account" notification to the CREDITED
# referrer, fired once per conversion from the Zoho ingest path
# (apps.integrations.congrats). Two cascade keys (rail E-6 / §6d): the in-session copy
# (used when the referrer's own 24h WhatsApp window is open) and the WhatsApp template
# name (used otherwise). The template default is EMPTY — this feature ships DORMANT
# on the template leg until the owner configures an approved name; template
# creation/submission is NOT this task (owner ruling 2026-08-08, CLAUDE.md). The body
# never names the prospect (generic descriptor only, §6.1 precedent) and states no
# reward amount (Gap 4: GoRefer never computes rewards).
REFERRER_CONVERSION_CONGRATS_TEMPLATE_EN = "referrer_conversion_congrats_template_en"
REFERRER_CONVERSION_CONGRATS_TEMPLATE_EN_DEFAULT = ""

REFERRER_CONVERSION_CONGRATS_BODY_EN = "referrer_conversion_congrats_body_en"
REFERRER_CONVERSION_CONGRATS_BODY_EN_DEFAULT = (
    "Great news {name}! A referral of yours just completed their account opening. "
    "Thank you for referring — view your records anytime from your GoRefer link."
)

# --- Verification-outcome notifications (T-158) -------------------------------------
# `apps.accounts.service.approve_verification`/`reject_verification` decide a pending
# ADR-027/ADR-035 verification, but until now told nobody: an approved referrer only
# found out by re-trying login, and a rejected one heard nothing at all. Two legs, both
# config (rail E-6 / §6d):
#   * EMAIL — always attempted (channel ships now via the T-078 mail infra); skipped
#     cleanly when the request carries no on-file email.
#   * WHATSAPP — an ADDITION, gated behind its own enabled flag (default OFF) AND a
#     cascade-resolved template name. No template exists at Meta yet — T-159 owns the
#     map card + submission — so this leg must stay INERT until both the flag is
#     flipped and a real approved name is configured. Defaults below are T-159's
#     PENDING (not yet approved) names, wired now so flipping the flag later needs no
#     code change — only a config edit once Meta approves.
VERIFICATION_OUTCOME_APPROVED_EMAIL_SUBJECT = "verification_outcome_approved_email_subject"
VERIFICATION_OUTCOME_APPROVED_EMAIL_SUBJECT_DEFAULT = "You're verified — sign in to GoRefer"

VERIFICATION_OUTCOME_APPROVED_EMAIL_BODY = "verification_outcome_approved_email_body"
VERIFICATION_OUTCOME_APPROVED_EMAIL_BODY_DEFAULT = (
    "Hi{name_suffix},\n\n"
    "Your referrer account is verified and ready to use. Sign in here: {login_url}\n\n"
    "— GoRefer"
)

VERIFICATION_OUTCOME_REJECTED_EMAIL_SUBJECT = "verification_outcome_rejected_email_subject"
VERIFICATION_OUTCOME_REJECTED_EMAIL_SUBJECT_DEFAULT = "Update on your GoRefer verification request"

VERIFICATION_OUTCOME_REJECTED_EMAIL_BODY = "verification_outcome_rejected_email_body"
VERIFICATION_OUTCOME_REJECTED_EMAIL_BODY_DEFAULT = (
    "Hi{name_suffix},\n\n"
    "We weren't able to verify your referrer account this time.\n"
    "Reason: {reason}\n\n"
    "You're welcome to try again any time — sign in and re-submit your details: "
    "{login_url}\n\n"
    "— GoRefer"
)

VERIFICATION_OUTCOME_WHATSAPP_ENABLED = "verification_outcome_whatsapp_enabled"
VERIFICATION_OUTCOME_WHATSAPP_ENABLED_DEFAULT = False

VERIFICATION_OUTCOME_APPROVED_TEMPLATE_EN = "verification_outcome_approved_template_en"
VERIFICATION_OUTCOME_APPROVED_TEMPLATE_EN_DEFAULT = "gr_platform_gorefer_verify_approved_en_2026_08_16"

VERIFICATION_OUTCOME_NEEDSREVIEW_TEMPLATE_EN = "verification_outcome_needsreview_template_en"
VERIFICATION_OUTCOME_NEEDSREVIEW_TEMPLATE_EN_DEFAULT = (
    "gr_platform_gorefer_verify_needsreview_en_2026_08_16"
)

# HI twins (T-158 checker fix) — same "config, not code" reasoning as the lead-time
# NOTIFY_TEMPLATE_DEFAULTS pair below: a separate key per (outcome, lang), not a
# bi_text-style copy fallback, because a template NAME is not translatable text — an
# HI referrer must get the actual HI-approved template, never the EN one silently.
# Selection follows the EXISTING `referrer_language` cascade key (doc 15 §8, resolved
# via `apps.config.i18n.resolve_stored_referrer_language`), falling back to EN when
# unset/unknown — same convention as every other referrer-facing template send.
VERIFICATION_OUTCOME_APPROVED_TEMPLATE_HI = "verification_outcome_approved_template_hi"
VERIFICATION_OUTCOME_APPROVED_TEMPLATE_HI_DEFAULT = (
    "gr_platform_gorefer_verify_approved_hi_2026_08_16_v2"
)

VERIFICATION_OUTCOME_NEEDSREVIEW_TEMPLATE_HI = "verification_outcome_needsreview_template_hi"
VERIFICATION_OUTCOME_NEEDSREVIEW_TEMPLATE_HI_DEFAULT = (
    "gr_platform_gorefer_verify_needsreview_hi_2026_08_16"
)

# --- Referral share hub (T-053; behind ENABLE_SHARE_HUB) ---------------------------
# Every word this page says, and the brand image its link preview uses, is a cascade
# key rather than a template literal (rail E-6 / §6d). Two reasons, both concrete:
#   * the shipped copy below is a PLACEHOLDER pending the owner's compliance review —
#     it has to be replaceable without a deploy, and it will be replaced;
#   * the incentive claim is NOT here. It resolves from REFERRER_REWARD_CLAIM (whose
#     central default is flags.REFERRAL_INCENTIVE_CLAIM), so the "10%" wording stays
#     in the ONE editable field CLAUDE.md §4 requires and is never restated.
SHARE_HUB_HEADLINE = "share_hub_headline"
SHARE_HUB_INTRO = "share_hub_intro"
SHARE_HUB_BENEFITS_HEADING = "share_hub_benefits_heading"
SHARE_HUB_BENEFITS = "share_hub_benefits"              # JSON list of bullet strings
SHARE_HUB_GUIDANCE_HEADING = "share_hub_guidance_heading"
SHARE_HUB_GUIDANCE = "share_hub_guidance"              # JSON list of bullet strings
SHARE_HUB_OG_IMAGE_URL = "share_hub_og_image_url"

# The PIFS attribution line under the partner header (T-055, owner review 2026-08-08).
# The PARTNER NAME itself is never here — it comes from the Partner DB record via the
# identity (renaming the row must change the header with no deploy, ADR-014/§4). This
# key only carries the fixed PIFS-attribution wording, which is config per rail E-6.
SHARE_HUB_PARTNER_ATTRIBUTION = "share_hub_partner_attribution"
SHARE_HUB_PARTNER_ATTRIBUTION_DEFAULT = "via PIFS - Authorised Person"

#: Static brand card for the hub's link preview. A committed placeholder asset — an
#: operator swaps in the owner-approved image by pointing this key at a new static
#: path or an absolute CDN URL, with no deploy (§6d).
SHARE_HUB_OG_IMAGE_DEFAULT = "img/referral-preview-card.png"

SHARE_HUB_HEADLINE_DEFAULT = "Your referral link is ready"
SHARE_HUB_INTRO_DEFAULT = (
    "Send it to one person today. When someone opens an account through this link, "
    "the referral is recorded against your Client ID."
)
SHARE_HUB_BENEFITS_HEADING_DEFAULT = "What you get"
SHARE_HUB_BENEFITS_DEFAULT = [
    "Any reward comes from the broker's own referral programme, on their terms. We "
    "record the referral against your Client ID and pass it on — we never calculate, "
    "hold or add to the amount.",
    "Every referral is tracked against your Client ID automatically. No forms, no "
    "follow-up calls, nothing to remember.",
    "Your friend is guided through account opening end to end by PIFS. PIFS charges "
    "your friend nothing for this help; PIFS is paid by the broker as its Authorised "
    "Person. Account and brokerage charges are the broker's own.",
    "Open your record any time to see exactly where each person has reached.",
]
SHARE_HUB_GUIDANCE_HEADING_DEFAULT = "How to share so it actually works"
SHARE_HUB_GUIDANCE_DEFAULT = [
    "One direct message beats ten group posts. Send it to a person, not to a crowd.",
    "Say why YOU use it in your own words — your own experience of opening and using "
    "the account. Do not promise returns or advise anyone on what to invest in; leave "
    "that to them and their own research.",
    "Start with family and friends who have already asked you about investing.",
    "If someone shows interest but goes quiet, one short reminder the next day helps "
    "far more than sending the link again.",
]

# --- Share hub HI twins (T-061) -----------------------------------------------------
# `apps.config.i18n.bi_text`/`bi_lines` resolve `{key}_hi` beside the EN key above and
# fall back to EN whenever the HI value is unset/blank — a missing HI row can never
# blank the page. Drafts below are a faithful translation of the PR #124
# compliance-reviewed EN copy (owner review pending, CLAUDE.md pre-made decision #3;
# copy is config, so a wording edit needs no deploy).
SHARE_HUB_HEADLINE_HI_DEFAULT = "आपका रेफ़रल लिंक तैयार है"
SHARE_HUB_INTRO_HI_DEFAULT = (
    "आज ही किसी एक व्यक्ति को यह भेजें। जब कोई इस लिंक से खाता खोलता है, तो रेफ़रल आपकी "
    "क्लाइंट आईडी पर दर्ज होता है।"
)
SHARE_HUB_BENEFITS_HEADING_HI_DEFAULT = "आपको क्या मिलता है"
SHARE_HUB_BENEFITS_HI_DEFAULT = [
    "कोई भी रिवॉर्ड ब्रोकर के अपने रेफ़रल प्रोग्राम से, उन्हीं की शर्तों पर आता है। हम रेफ़रल "
    "को आपकी क्लाइंट आईडी पर दर्ज कर आगे पहुंचाते हैं — हम कभी राशि की गणना, होल्ड या उसमें "
    "जोड़ नहीं करते।",
    "हर रेफ़रल आपकी क्लाइंट आईडी पर अपने-आप ट्रैक होता है। कोई फ़ॉर्म नहीं, कोई फॉलो-अप कॉल "
    "नहीं, याद रखने को कुछ नहीं।",
    "आपके मित्र को खाता खोलने की पूरी प्रक्रिया में PIFS द्वारा शुरू से अंत तक मदद दी जाती है। "
    "PIFS आपके मित्र से इसके लिए कोई शुल्क नहीं लेता; PIFS को ब्रोकर द्वारा उसके ऑथराइज़्ड "
    "पर्सन के रूप में भुगतान किया जाता है। खाता और ब्रोकरेज शुल्क ब्रोकर के अपने हैं।",
    "किसी भी समय अपना रिकॉर्ड खोलकर देखें कि हर व्यक्ति कहां तक पहुंचा है।",
]
SHARE_HUB_GUIDANCE_HEADING_HI_DEFAULT = "असरदार तरीके से कैसे शेयर करें"
SHARE_HUB_GUIDANCE_HI_DEFAULT = [
    "दस ग्रुप पोस्ट से बेहतर है एक सीधा मैसेज। इसे किसी व्यक्ति को भेजें, भीड़ को नहीं।",
    "अपने शब्दों में बताएं कि आप इसे क्यों इस्तेमाल करते हैं — खाता खोलने और इस्तेमाल करने का "
    "अपना अनुभव साझा करें। किसी को रिटर्न का वादा न करें या निवेश की सलाह न दें; यह उन पर और "
    "उनकी अपनी रिसर्च पर छोड़ दें।",
    "उन परिवार और दोस्तों से शुरुआत करें जिन्होंने पहले ही आपसे निवेश के बारे में पूछा है।",
    "अगर कोई दिलचस्पी दिखाकर चुप हो जाए, तो अगले दिन एक छोटा-सा रिमाइंडर लिंक दोबारा भेजने "
    "से कहीं ज़्यादा असरदार होता है।",
]
SHARE_HUB_PARTNER_ATTRIBUTION_HI_DEFAULT = "PIFS - ऑथराइज़्ड पर्सन के माध्यम से"

# HI cascade key names (`{key}_hi`, resolved by apps.config.i18n against the EN key
# above). Named explicitly rather than string-built at every call site.
SHARE_HUB_HEADLINE_HI = "share_hub_headline_hi"
SHARE_HUB_INTRO_HI = "share_hub_intro_hi"
SHARE_HUB_BENEFITS_HEADING_HI = "share_hub_benefits_heading_hi"
SHARE_HUB_BENEFITS_HI = "share_hub_benefits_hi"
SHARE_HUB_GUIDANCE_HEADING_HI = "share_hub_guidance_heading_hi"
SHARE_HUB_GUIDANCE_HI = "share_hub_guidance_hi"
SHARE_HUB_PARTNER_ATTRIBUTION_HI = "share_hub_partner_attribution_hi"

# --- Records page (T-051) + share-hub chrome bilingual copy (T-061) ----------------
# The `/rr/{token}` page copy (RECORDS_CONFIG in apps.accounts.records) and the
# `/hub/{token}` chrome labels (HUB_CHROME in apps.accounts.hub) were plain module
# dicts — page furniture, not owner-editable via the Preferences screen, but still
# text a Hindi-first referrer reads. Rail E-6 / §6d already treats SHARE_HUB_* the
# same way; these keys extend the identical cascade-key pattern to the remaining
# strings on both pages so every one of them gets an EN default + an `_hi` twin.
RECORDS_TITLE = "records_title"
RECORDS_NOT_ON_FILE = "records_not_on_file"
RECORDS_MASKED_NOTE = "records_masked_note"
RECORDS_LOGIN_CTA = "records_login_cta"
RECORDS_EXPIRED_TITLE = "records_expired_title"
RECORDS_EXPIRED_BODY = "records_expired_body"
RECORDS_EMPTY = "records_empty"
RECORDS_HUB_CTA = "records_hub_cta"
RECORDS_STAT_REFERRED = "records_stat_referred"
RECORDS_STAT_CONVERTED = "records_stat_converted"
RECORDS_STAT_PENDING = "records_stat_pending"
RECORDS_COL_NAME = "records_col_name"
RECORDS_COL_MOBILE = "records_col_mobile"
RECORDS_COL_STATUS = "records_col_status"
RECORDS_COL_REFERRED = "records_col_referred"
RECORDS_STATUS_OPENED = "records_status_opened"
RECORDS_STATUS_IN_PROGRESS = "records_status_in_progress"

RECORDS_TITLE_DEFAULT = "Your referral records"
RECORDS_NOT_ON_FILE_DEFAULT = "— not on file —"
RECORDS_MASKED_NOTE_DEFAULT = (
    "Names and numbers are partly hidden on this link because it can be forwarded. "
    "Log in to see full details."
)
RECORDS_LOGIN_CTA_DEFAULT = "Log in for full details"
RECORDS_EXPIRED_TITLE_DEFAULT = "This link has expired"
RECORDS_EXPIRED_BODY_DEFAULT = "Referral-record links stop working after a while. Log in to see your records."
RECORDS_EMPTY_DEFAULT = "No referrals recorded yet."
RECORDS_HUB_CTA_DEFAULT = "Share your referral link"
RECORDS_STAT_REFERRED_DEFAULT = "Referred"
RECORDS_STAT_CONVERTED_DEFAULT = "Accounts opened"
RECORDS_STAT_PENDING_DEFAULT = "In progress"
RECORDS_COL_NAME_DEFAULT = "Name"
RECORDS_COL_MOBILE_DEFAULT = "Mobile"
RECORDS_COL_STATUS_DEFAULT = "Status"
RECORDS_COL_REFERRED_DEFAULT = "Referred"
RECORDS_STATUS_OPENED_DEFAULT = "Account opened"
RECORDS_STATUS_IN_PROGRESS_DEFAULT = "In progress"

RECORDS_TITLE_HI = "records_title_hi"
RECORDS_NOT_ON_FILE_HI = "records_not_on_file_hi"
RECORDS_MASKED_NOTE_HI = "records_masked_note_hi"
RECORDS_LOGIN_CTA_HI = "records_login_cta_hi"
RECORDS_EXPIRED_TITLE_HI = "records_expired_title_hi"
RECORDS_EXPIRED_BODY_HI = "records_expired_body_hi"
RECORDS_EMPTY_HI = "records_empty_hi"
RECORDS_HUB_CTA_HI = "records_hub_cta_hi"
RECORDS_STAT_REFERRED_HI = "records_stat_referred_hi"
RECORDS_STAT_CONVERTED_HI = "records_stat_converted_hi"
RECORDS_STAT_PENDING_HI = "records_stat_pending_hi"
RECORDS_COL_NAME_HI = "records_col_name_hi"
RECORDS_COL_MOBILE_HI = "records_col_mobile_hi"
RECORDS_COL_STATUS_HI = "records_col_status_hi"
RECORDS_COL_REFERRED_HI = "records_col_referred_hi"
RECORDS_STATUS_OPENED_HI = "records_status_opened_hi"
RECORDS_STATUS_IN_PROGRESS_HI = "records_status_in_progress_hi"

RECORDS_TITLE_HI_DEFAULT = "आपके रेफ़रल रिकॉर्ड"
RECORDS_NOT_ON_FILE_HI_DEFAULT = "— उपलब्ध नहीं —"
RECORDS_MASKED_NOTE_HI_DEFAULT = (
    "इस लिंक को आगे भेजा जा सकता है, इसलिए नाम और नंबर आंशिक रूप से छिपाए गए हैं। पूरी "
    "जानकारी देखने के लिए लॉग इन करें।"
)
RECORDS_LOGIN_CTA_HI_DEFAULT = "पूरी जानकारी के लिए लॉग इन करें"
RECORDS_EXPIRED_TITLE_HI_DEFAULT = "यह लिंक समाप्त हो गया है"
RECORDS_EXPIRED_BODY_HI_DEFAULT = (
    "रेफ़रल-रिकॉर्ड लिंक कुछ समय बाद काम करना बंद कर देते हैं। अपने रिकॉर्ड देखने के लिए लॉग इन करें।"
)
RECORDS_EMPTY_HI_DEFAULT = "अभी तक कोई रेफ़रल दर्ज नहीं हुआ है।"
RECORDS_HUB_CTA_HI_DEFAULT = "अपना रेफ़रल लिंक शेयर करें"
RECORDS_STAT_REFERRED_HI_DEFAULT = "रेफ़र किए गए"
RECORDS_STAT_CONVERTED_HI_DEFAULT = "खाते खुले"
RECORDS_STAT_PENDING_HI_DEFAULT = "प्रगति में"
RECORDS_COL_NAME_HI_DEFAULT = "नाम"
RECORDS_COL_MOBILE_HI_DEFAULT = "मोबाइल"
RECORDS_COL_STATUS_HI_DEFAULT = "स्थिति"
RECORDS_COL_REFERRED_HI_DEFAULT = "रेफ़र किया गया"
RECORDS_STATUS_OPENED_HI_DEFAULT = "खाता खुल गया"
RECORDS_STATUS_IN_PROGRESS_HI_DEFAULT = "प्रगति में"

# --- Share hub chrome (button labels, section furniture — T-061 HI twins) ----------
HUB_YOUR_LINK_LABEL = "hub_your_link_label"
HUB_SHARE_HEADING = "hub_share_heading"
HUB_COPY_LABEL = "hub_copy_label"
HUB_COPY_DONE_LABEL = "hub_copy_done_label"
HUB_MORE_LABEL = "hub_more_label"
HUB_RECORDS_CTA = "hub_records_cta"
HUB_DOWNLOAD_LABEL = "hub_download_label"

HUB_YOUR_LINK_LABEL_DEFAULT = "Your referral link"
HUB_SHARE_HEADING_DEFAULT = "Share it"
HUB_COPY_LABEL_DEFAULT = "Copy link"
HUB_COPY_DONE_LABEL_DEFAULT = "Copied"
HUB_MORE_LABEL_DEFAULT = "More…"
HUB_RECORDS_CTA_DEFAULT = "See your referral records"
HUB_DOWNLOAD_LABEL_DEFAULT = "Download poster"

HUB_YOUR_LINK_LABEL_HI = "hub_your_link_label_hi"
HUB_SHARE_HEADING_HI = "hub_share_heading_hi"
HUB_COPY_LABEL_HI = "hub_copy_label_hi"
HUB_COPY_DONE_LABEL_HI = "hub_copy_done_label_hi"
HUB_MORE_LABEL_HI = "hub_more_label_hi"
HUB_RECORDS_CTA_HI = "hub_records_cta_hi"
HUB_DOWNLOAD_LABEL_HI = "hub_download_label_hi"

HUB_YOUR_LINK_LABEL_HI_DEFAULT = "आपका रेफ़रल लिंक"
HUB_SHARE_HEADING_HI_DEFAULT = "इसे शेयर करें"
HUB_COPY_LABEL_HI_DEFAULT = "लिंक कॉपी करें"
HUB_COPY_DONE_LABEL_HI_DEFAULT = "कॉपी हो गया"
HUB_MORE_LABEL_HI_DEFAULT = "और…"
HUB_RECORDS_CTA_HI_DEFAULT = "अपने रेफ़रल रिकॉर्ड देखें"
HUB_DOWNLOAD_LABEL_HI_DEFAULT = "पोस्टर डाउनलोड करें"

# --- Share hub images (T-063) — up to two configurable share-poster image slots ----
# EMPTY by default so no image UI renders anywhere until the owner points these at a
# compliance-reviewed asset (Constitution §4: no dead buttons). Consumed by
# `apps.accounts.hub.resolve_share_image_url`, which enforces same-origin (a
# cross-origin value is rejected, never rendered — see that function's docstring for
# the reasoning) both when the Preferences screen saves a value and when the hub
# renders one, so a value written directly to the DB can't slip past the render-time
# check either.
SHARE_HUB_IMAGE_1_URL = "share_hub_image_1_url"
SHARE_HUB_IMAGE_2_URL = "share_hub_image_2_url"
SHARE_HUB_IMAGE_1_URL_DEFAULT = ""
SHARE_HUB_IMAGE_2_URL_DEFAULT = ""

# --- Referrer-personalized share opener (T-064) -------------------------------------
# A referrer may replace the OPENING sentence of the message they forward — nothing
# more. The credit link and the compliance disclosure line are appended SERVER-SIDE
# after whatever the referrer wrote (apps.referrals.share_intent_service.kit_message),
# so no text a referrer can type is able to remove or reorder them.
#
# Both knobs are cascade keys (rail E-6 / §6d) rather than literals:
#   * `..._enabled` — the surface's own gate. Default TRUE because the feature ships
#     COMPLETE (edit + reset + composition + admin reset), so a False default would
#     mean shipping a finished surface nobody can see; an owner who wants it off flips
#     one tenant row, with no deploy.
#   * `..._max_chars` — the server-side length cap. 300 is the owner's figure
#     (2026-08-10): long enough for a real personal note, short enough that the link
#     and disclosure line stay visible in a WhatsApp preview without a "read more" tap.
REFERRER_SHARE_OPENER_ENABLED = "referrer_share_opener_enabled"
REFERRER_SHARE_OPENER_ENABLED_DEFAULT = True
REFERRER_SHARE_OPENER_MAX_CHARS = "referrer_share_opener_max_chars"
REFERRER_SHARE_OPENER_MAX_CHARS_DEFAULT = 300

# Hub copy for the opener editor — bilingual (T-061 contract: every base key has an
# `_hi` twin that falls back to EN when unset/blank).
HUB_OPENER_HEADING = "hub_opener_heading"
HUB_OPENER_HEADING_DEFAULT = "Your personal message"
HUB_OPENER_HEADING_HI = "hub_opener_heading_hi"
HUB_OPENER_HEADING_HI_DEFAULT = "आपका निजी संदेश"

HUB_OPENER_HELP = "hub_opener_help"
HUB_OPENER_HELP_DEFAULT = "Write your own opening line. Leave it empty to use the standard message."
HUB_OPENER_HELP_HI = "hub_opener_help_hi"
HUB_OPENER_HELP_HI_DEFAULT = "अपनी शुरुआती पंक्ति लिखें। खाली छोड़ने पर सामान्य संदेश भेजा जाएगा।"

HUB_OPENER_LOCKED_NOTE = "hub_opener_locked_note"
HUB_OPENER_LOCKED_NOTE_DEFAULT = (
    "Your referral link and the disclosure line are always added automatically."
)
HUB_OPENER_LOCKED_NOTE_HI = "hub_opener_locked_note_hi"
HUB_OPENER_LOCKED_NOTE_HI_DEFAULT = (
    "आपका रेफ़रल लिंक और डिस्क्लोज़र लाइन हमेशा अपने आप जोड़ दी जाती है।"
)

HUB_OPENER_SAVE_LABEL = "hub_opener_save_label"
HUB_OPENER_SAVE_LABEL_DEFAULT = "Save message"
HUB_OPENER_SAVE_LABEL_HI = "hub_opener_save_label_hi"
HUB_OPENER_SAVE_LABEL_HI_DEFAULT = "संदेश सेव करें"

HUB_OPENER_RESET_LABEL = "hub_opener_reset_label"
HUB_OPENER_RESET_LABEL_DEFAULT = "Use the standard message"
HUB_OPENER_RESET_LABEL_HI = "hub_opener_reset_label_hi"
HUB_OPENER_RESET_LABEL_HI_DEFAULT = "सामान्य संदेश इस्तेमाल करें"

# --- Login-gated hub: the "no linked referral record yet" state (T-075) ------------
# `GET /hub` resolves the referrer from the SESSION, so it can be reached by someone
# who has proved who they are but has no `ReferralIdentity` row yet (bound at login,
# never clicked, no Zoho-imported conversion). Identities are created at CLICK time
# (ADR-008) and rendering a page must not create one — so that visitor gets this
# explicit "link your account" state instead of a blank or broken hub.
#
# Copy is cascade keys, not literals (rail E-6 / §6d), with the T-061 `_hi` twins.
HUB_UNLINKED_TITLE = "hub_unlinked_title"
HUB_UNLINKED_TITLE_DEFAULT = "Your referral link isn't ready yet"
HUB_UNLINKED_TITLE_HI = "hub_unlinked_title_hi"
HUB_UNLINKED_TITLE_HI_DEFAULT = "आपका रेफ़रल लिंक अभी तैयार नहीं है"

HUB_UNLINKED_BODY = "hub_unlinked_body"
HUB_UNLINKED_BODY_DEFAULT = (
    "We could not find a referral record for your account yet. "
    "Verify your account details and we will set it up for you."
)
HUB_UNLINKED_BODY_HI = "hub_unlinked_body_hi"
HUB_UNLINKED_BODY_HI_DEFAULT = (
    "आपके खाते के लिए अभी कोई रेफ़रल रिकॉर्ड नहीं मिला। "
    "अपना विवरण सत्यापित करें, हम इसे सेट कर देंगे।"
)

HUB_UNLINKED_CTA = "hub_unlinked_cta"
HUB_UNLINKED_CTA_DEFAULT = "Verify your account"
HUB_UNLINKED_CTA_HI = "hub_unlinked_cta_hi"
HUB_UNLINKED_CTA_HI_DEFAULT = "अपना खाता सत्यापित करें"

# --- Language toggle label (T-061) --------------------------------------------------
LANG_TOGGLE_TO_HI_LABEL = "lang_toggle_to_hi_label"
LANG_TOGGLE_TO_EN_LABEL = "lang_toggle_to_en_label"
LANG_TOGGLE_TO_HI_LABEL_DEFAULT = "हिंदी में देखें"
LANG_TOGGLE_TO_EN_LABEL_DEFAULT = "View in English"

# --- Compliance — market-risk warning HI twin (T-061) -------------------------------
# The EN `market_risk_warning` key stays COMPLIANCE-LOCKED and untouched (D-1 rail,
# central-only, ADR-014) — this is a SEPARATE, unlocked cascade key carrying only the
# Hindi wording, so it can never weaken or replace the locked EN claim; the two render
# together (this string + the verbatim-EN AP_DISCLOSURE_BLOCK/NSE reg. no., which are
# regulator-registered identifiers and are never translated). Default is the exact
# wording already approved and live in the HI WhatsApp templates (owner precedent,
# Wati-Project docs) — not a fresh translation.
MARKET_RISK_WARNING_HI = "market_risk_warning_hi"
MARKET_RISK_WARNING_HI_DEFAULT = (
    "प्रतिभूति बाज़ार में निवेश बाज़ार जोखिमों के अधीन है।"
)

# --- Share-kit message, EN + HI (T-062 self-serve editing) -------------------------
# The one-tap /share/{channel}/{client_id} + referral share hub prefill (a referrer's
# forward-to-a-prospect message). Editable through Preferences (rail E-6 / §6d) — it is
# customer-facing copy, so the owner edits it directly, no deploy. Key name MUST match
# apps.referrals.share_intent_service.SHARE_KIT_MESSAGE_KEY exactly; kept as a literal
# here (not imported) to avoid a preferences<->share_intent_service import cycle —
# tests/test_t062_share_message_prefs.py pin the two strings equal.
#
# Placeholders the template supports (read from kit_message() — never guessed):
#   {link}          the referrer's own tracked referral link
#   {program_brand} the resolved partner/program brand name (T-059)
# The compliance disclosure line (`Disclosures: https://…/d/{slug}`) is appended by
# kit_message() automatically and is NOT part of this editable template — an operator
# cannot drop it by rewording.
SHARE_KIT_MESSAGE_TEMPLATE = "share_kit_message_template"

# HI twin — same {link}/{program_brand} placeholders, resolved by kit_message() when
# the caller's lang is "hi". Falls back to the EN template when unset (apps.config.i18n
# contract).
SHARE_KIT_MESSAGE_TEMPLATE_HI = "share_kit_message_template_hi"
SHARE_KIT_MESSAGE_TEMPLATE_HI_DEFAULT = (
    "एक मुफ़्त {program_brand} खाता खोलें — मेरा रेफ़रल लिंक:\n{link}"
)

# X (Twitter) share message, EN (owner 2026-11-02). X allows 280 characters, so the
# one-tap /share/x/{client_id} uses its own shorter message; same {link}/{program_brand}
# placeholders, disclosure line appended by kit_message() as always. The default carries
# the NSE/COMP/55482 §4.2 market-risk warning VERBATIM (compliance review 2026-11-02): it
# fits inside 280 characters with the link and the disclosure line. Key shape
# `share_kit_message_template__{channel}` — any channel can get its own message the same
# way, blank = the shared message above.
SHARE_KIT_MESSAGE_TEMPLATE_X = "share_kit_message_template__x"
SHARE_KIT_MESSAGE_TEMPLATE_X_DEFAULT = (
    "Open a free {program_brand} account with my referral link:\n{link}\n\n"
    "Investments in securities market are subject to market risks, read all the related "
    "documents carefully before investing."
)

# One-tap WhatsApp share link /{prefix}/share/wa/{client_id} (owner 2026-11-04) — its
# OWN message, separate from the shared message above, so My Referrals, the share hub and
# Telegram keep theirs. Only the one-tap WhatsApp link reads these four keys:
#   * SHARE_ONETAP_WA_LINK  — which link the message carries: "open" = the program's plain
#     no-referrer link (/{prefix}/open -> the partner's sign-up page, PIFS credited, the
#     referrer NOT), "referrer" = the referrer's own link (/{prefix}/r/wa/{id}), as before.
#   * SHARE_ONETAP_WA_MESSAGE / _HI — the English / Hindi two-step text ({register_link},
#     {open_link}, {program_brand}; {link} still works for a rollback). Saving either blank
#     resets it to the default below. A blank Hindi value falls back to the English text.
#   * SHARE_ONETAP_WA_REGISTER_PATH — the step-1 path when "Share without my ID" (no referrer).
#   * SHARE_ONETAP_WA_DISCLOSURE — the disclosure tail, `{url}` = the /d/{slug} page.
# The referrer's own opening line still replaces the text (decision D2), and the pop-up's
# "Share without my ID" uses the same message and link (decision D1).
SHARE_ONETAP_WA_LINK = "share_onetap_wa_link"
SHARE_ONETAP_WA_LINK_OPEN = "open"
SHARE_ONETAP_WA_LINK_REFERRER = "referrer"
SHARE_ONETAP_WA_LINK_CHOICES = (SHARE_ONETAP_WA_LINK_OPEN, SHARE_ONETAP_WA_LINK_REFERRER)
SHARE_ONETAP_WA_LINK_DEFAULT = SHARE_ONETAP_WA_LINK_OPEN
SHARE_ONETAP_WA_MESSAGE = "share_onetap_wa_message"
# The PR #197 default (single /zerodha/open link). Kept ONLY so seed_program can tell an
# untouched central row from an operator edit; it is never used to build a message.
SHARE_ONETAP_WA_MESSAGE_PR197_DEFAULT = (
    "*Open a free {program_brand} account online:*\n{link}\n\n"
    "*Keep ready:*\nPAN, Aadhaar-linked mobile number, bank details, Cancelled Cheque or "
    "Passbook, Picture of your Signature\n\n"
    "*How-to-Open {program_brand} Account video:*\n"
    "https://www.youtube.com/watch?v=JTZ-ebu2vyA\n\n"
    "Investments in securities market are subject to market risks, read all the related "
    "documents carefully before investing."
)
# Two-step text (owner 2026-11-04): {register_link} = step 1 (the referrer's own wa link, or
# the no-ID register link), {open_link} = step 2 (the program's plain open link). {link}
# still works for a rollback to the PR #197 text. The risk line stays English in Hindi.
# The PR #199 defaults (no first line). Kept ONLY so seed_program can tell an untouched
# central row from an operator edit; never used to build a message.
SHARE_ONETAP_WA_MESSAGE_PR199_DEFAULT = (
    "*Step 1 - Register your details*\n{register_link}\n\n"
    "*Step 2 - Open a free {program_brand} account online:*\n{open_link}\n\n"
    "*Keep ready:*\nPAN, Aadhaar-linked mobile number, bank details, Cancelled Cheque or Passbook, Picture of your Signature\n\n"  # noqa: E501
    "*How-to-Open {program_brand} Account video:*\nhttps://youtu.be/JFx9tzhBrjE\n\n"
    "Investments in securities market are subject to market risks, read all the related documents carefully before investing."  # noqa: E501
)
SHARE_ONETAP_WA_MESSAGE_HI_PR199_DEFAULT = (
    "*स्टेप 1 - अपनी जानकारी रजिस्टर करें*\n{register_link}\n\n"
    "*स्टेप 2 - ऑनलाइन मुफ़्त {program_brand} खाता खोलें:*\n{open_link}\n\n"
    "*तैयार रखें:*\nPAN, आधार से जुड़ा मोबाइल नंबर, बैंक डिटेल्स, कैंसल्ड चेक या पासबुक, आपके सिग्नेचर की फ़ोटो\n\n"
    "*{program_brand} खाता कैसे खोलें - वीडियो:*\nhttps://youtu.be/JTZ-ebu2vyA\n\n"
    "Investments in securities market are subject to market risks, read all the related documents carefully before investing."  # noqa: E501
)
# First line added (owner 2026-11-05): bold title + blank line before step 1, EN and HI.
SHARE_ONETAP_WA_MESSAGE_DEFAULT = (
    "*Follow these steps to Open {program_brand} Account*\n\n"
    "*Step 1 - Register your details*\n{register_link}\n\n"
    "*Step 2 - Open a free {program_brand} account online:*\n{open_link}\n\n"
    "*Keep ready:*\nPAN, Aadhaar-linked mobile number, bank details, Cancelled Cheque or Passbook, Picture of your Signature\n\n"  # noqa: E501
    "*How-to-Open {program_brand} Account video:*\nhttps://youtu.be/JFx9tzhBrjE\n\n"
    "Investments in securities market are subject to market risks, read all the related documents carefully before investing."  # noqa: E501
)
SHARE_ONETAP_WA_MESSAGE_HI_DEFAULT = (
    "*{program_brand} खाता खोलने के लिए ये स्टेप्स फ़ॉलो करें*\n\n"
    "*स्टेप 1 - अपनी जानकारी रजिस्टर करें*\n{register_link}\n\n"
    "*स्टेप 2 - ऑनलाइन मुफ़्त {program_brand} खाता खोलें:*\n{open_link}\n\n"
    "*तैयार रखें:*\nPAN, आधार से जुड़ा मोबाइल नंबर, बैंक डिटेल्स, कैंसल्ड चेक या पासबुक, आपके सिग्नेचर की फ़ोटो\n\n"
    "*{program_brand} खाता कैसे खोलें - वीडियो:*\nhttps://youtu.be/JTZ-ebu2vyA\n\n"
    "Investments in securities market are subject to market risks, read all the related documents carefully before investing."  # noqa: E501
)
SHARE_ONETAP_WA_MESSAGE_HI = "share_onetap_wa_message_hi"
SHARE_ONETAP_WA_REGISTER_PATH = "share_onetap_wa_register_path"
SHARE_ONETAP_WA_REGISTER_PATH_DEFAULT = "/r/wa"
SHARE_ONETAP_WA_DISCLOSURE = "share_onetap_wa_disclosure"
# Step 2 / the "open" link of the one-tap message (owner 2026-11-27, T-link-tracking): the
# path is given the program's link word like every other generated link (/open/wa ->
# /zerodha/open/wa). The /wa tag lands on the SAME partner page as /open (tags never reach
# the partner) but lets the daily digest count friends tapping Step 2 apart from the plain
# /open link PIFS posts itself. Set "/open" to send the untagged link again (no deploy).
SHARE_ONETAP_WA_OPEN_PATH = "share_onetap_wa_open_path"
SHARE_ONETAP_WA_OPEN_PATH_DEFAULT = "/open/wa"
SHARE_ONETAP_WA_DISCLOSURE_DEFAULT = "*Disclosures:*\n{url}"

# "Referred person" WhatsApp link (owner 2026-12-09): /{prefix}/referred/wa/{client_id} —
# a referrer sends account-opening steps to someone they already referred. Cascade keys
# (rail E-6 / §6d) so the copy and both link shapes change without a deploy:
#   * REFERRED_WA_MESSAGE — the text; {process_link} = the online-process link,
#     {program_brand} = the brand. The disclosure tail is appended if absent.
#   * REFERRED_WA_PROCESS_PATH — process link when the referrer's ID is known. {client_id} is
#     replaced; the default /r/wa/{client_id}/continue lets Zoho credit the referrer.
#   * REFERRED_WA_PROCESS_PATH_NO_ID — process link when no ID was given (nobody credited).
REFERRED_WA_MESSAGE = "referred_wa_message"
REFERRED_WA_MESSAGE_DEFAULT = (
    "*Complete this 5 minute process to Open your Zerodha Demat Account*\n\n"
    "*Watch this video - How-to-Open Zerodha Account video:*\nhttps://youtu.be/JFx9tzhBrjE\n\n"
    "*Complete online Process*\n{process_link}\n\n"
    "*Documents required:*\nPAN, Aadhaar-linked mobile number, bank details, "
    "Cancelled Cheque or Passbook, Picture of your Signature, Mother's name\n\n"
    "*For any questions, Call or WhatsApp on*\n7388882020"
)
REFERRED_WA_PROCESS_PATH = "referred_wa_process_path"
REFERRED_WA_PROCESS_PATH_DEFAULT = "/r/wa/{client_id}/continue"
REFERRED_WA_PROCESS_PATH_NO_ID = "referred_wa_process_path_no_id"
REFERRED_WA_PROCESS_PATH_NO_ID_DEFAULT = "/open/wa"

# --- WhatsApp notification routing (Tier 2, admin) ---------------------------------
# Which of the three lead-time notifications actually go out (doc-08 A6 a/b/c).
# Routing only: turning one OFF suppresses that recipient; it never changes WHAT is
# sent, and it never overrides the harder gates that already exist upstream —
# ENABLE_WATI_SEND (log-only when off), opt-out state, and "referrer phone unknown ⇒
# skip, never guess". This is the admin saying "don't route this one", not a way to
# force a send past a suppression.
NOTIFY_OFFICE = "notify_office"      # (a) the office alert
NOTIFY_PROSPECT = "notify_prospect"  # (b) the new person (warm UTILITY, opt-in-aware)
NOTIFY_REFERRER = "notify_referrer"  # (c) the referrer thank-you (only if phone known)

# Role code -> routing key. The roles match notify.queue_lead_notifications, so a new
# recipient is a row here + a notify call, not a new branch in the screen.
NOTIFY_ROLE_KEYS = {
    "office": NOTIFY_OFFICE,
    "prospect": NOTIFY_PROSPECT,
    "referrer": NOTIFY_REFERRER,
}


# --- My Referrals self-view (T-054 door to the share hub) --------------------------
# The CTA label on the referrer's own "go to your share hub" button/link — a rail E-6
# cascade key (T-060 checker finding, COORDINATION.md 2026-08-08) rather than a
# template/view literal, so the owner can re-word it with no deploy.
MY_REFERRALS_HUB_CTA = "my_referrals_hub_cta"
MY_REFERRALS_HUB_CTA_DEFAULT = "Share your link"

# --- Per-referrer (Tier 3) — STAGED, dormant until ENABLE_CUSTOMER_LOGIN ----------
# These resolve at the USER tier of the cascade (ADR-022), which the resolver only
# consults when ENABLE_CUSTOMER_LOGIN is on — so they are inert today by construction,
# not merely hidden. The screen renders them only when that flag is on (Constitution
# §4: no dead UI). Defaults below are what every referrer gets until they choose.
REFERRER_LANDING_MODE = "referrer_landing_mode"        # "" = inherit the tenant default
REFERRER_NOTIFICATIONS_ON = "referrer_notifications_on"
REFERRER_LANGUAGE = "referrer_language"
REFERRER_PROMO_OPT_OUT = "referrer_promo_opt_out"

LANG_EN = "en"
LANG_HI = "hi"
REFERRER_LANGUAGE_CHOICES = [(LANG_EN, "English"), (LANG_HI, "Hindi")]
_VALID_LANGUAGES = {code for code, _ in REFERRER_LANGUAGE_CHOICES}

# --- Lead-time WATI template names (config-over-code) -------------------------------
# The Meta-approved template each (role, language) send uses. Config-driven so a new
# approved template version (or a new partner) is swapped through config with NO deploy
# — never hardcoded in notify.py (the earlier bug: notify.py named templates that did
# not exist in Wati). Key = "notify_template_<role>_<lang>". Office is English-only
# (internal alert); prospect/referrer carry both. Central defaults are the names
# APPROVED 2026-07-17 (see Wati-Project/docs/wati-templates.json + docs/integrations/
# WATI-TEMPLATE-INVENTORY.md). A tenant override wins per the cascade.
def _notify_template_key(role: str, lang: str) -> str:
    return f"notify_template_{role}_{lang}"


# These defaults MUST name templates that actually exist at Meta.
#
# They are the fallback when no config override is set, so a default naming a deleted or
# never-created template is a live landmine: sends fail and cascade silently. That is exactly
# the P0 found 2026-07-26 — `otp_whatsapp_template` pointed at `gorefer_login_otp`, a name
# that had never existed, so every WhatsApp login OTP got HTTP 400 and silently degraded to
# the `manual` channel while the flag still read ON.
#
# Realigned 2026-07-26 to the values production actually resolves, so that deleting the
# genuinely-superseded older templates (owner decision D6) cannot resurrect that failure mode.
NOTIFY_TEMPLATE_DEFAULTS = {
    # office has no Hindi variant → both map to the English office alert.
    _notify_template_key("office", LANG_EN): "gr_brokers_zerodha_office_lead_alert_en_2026_07_19",
    _notify_template_key("office", LANG_HI): "gr_brokers_zerodha_office_lead_alert_en_2026_07_19",
    # prospect: use the v2 UTILITY re-cut (the v1 pair reclassified to MARKETING, which
    # is capped — wrong for a must-arrive welcome). v2 dropped the promo phrasing.
    _notify_template_key("prospect", LANG_EN): "gr_brokers_zerodha_prospect_welcome_en_2026_07_17_v2",
    _notify_template_key("prospect", LANG_HI): "gr_brokers_zerodha_prospect_welcome_hi_2026_07_17_v2",
    # referrer: the live path sends the "your referral has started" UPDATE, not the older
    # thank-you. The thank-you templates still exist at Meta and are a genuinely DIFFERENT
    # message (not a superseded version), so they are kept — just not the default.
    _notify_template_key("referrer", LANG_EN): "gr_brokers_zerodha_referrer_update_en_2026_07_19",
    _notify_template_key("referrer", LANG_HI): "gr_brokers_zerodha_referrer_update_hin_2026_07_19",
}


def notify_template_name(role: str, *, lang: str = LANG_EN, tenant_id: int | None = None) -> str:
    """Resolve the Meta template name for a (role, language) lead-time notification.

    Config-driven (cascade), defaulting to the approved names. Unknown language falls
    back to English; an unknown role raises (a new role must register a default).
    """
    lang = lang if lang in _VALID_LANGUAGES else LANG_EN
    key = _notify_template_key(role, lang)
    default = NOTIFY_TEMPLATE_DEFAULTS.get(key) or NOTIFY_TEMPLATE_DEFAULTS.get(
        _notify_template_key(role, LANG_EN)
    )
    if default is None:
        raise KeyError(f"no notify template default for role={role!r}")
    return resolve(key, tenant_id=tenant_id, default=default)


# The (role, lang, label) rows the Settings screen renders + persists, in display
# order. One row per editable template-name field. Office is en-only (its hi key maps
# to the same en name, so the screen shows a single office field).
NOTIFY_TEMPLATE_FIELDS = [
    ("office", LANG_EN, "Office alert (English)"),
    ("prospect", LANG_EN, "Prospect welcome (English)"),
    ("prospect", LANG_HI, "Prospect welcome (Hindi)"),
    ("referrer", LANG_EN, "Referrer thank-you (English)"),
    ("referrer", LANG_HI, "Referrer thank-you (Hindi)"),
]


def notify_template_fields_view(tenant_id: int | None = None) -> list[dict]:
    """Rows for the Settings 'WhatsApp Templates' section: each editable field with its
    form key, label, currently-resolved value, and whether it is an override or default."""
    rows = []
    for role, lang, label in NOTIFY_TEMPLATE_FIELDS:
        key = _notify_template_key(role, lang)
        default = NOTIFY_TEMPLATE_DEFAULTS[key]
        current = resolve(key, tenant_id=tenant_id, default=default)
        rows.append({
            "form_key": key,          # e.g. notify_template_prospect_en
            "label": label,
            "value": current,
            "default": default,
            "is_override": current != default,
        })
    return rows

# A referrer may only pick a landing mode the TENANT allows; "" means inherit. The
# ADR-032 coupling (direct needs a live /d/{slug}) is a tenant-level fact, so a
# per-referrer `direct` can never bypass it — it is re-checked on resolve.
REFERRER_LANDING_INHERIT = ""

# --- Messaging engine (T-124 W1) — digest/alert knobs on the Preferences screen ----
# Campaign CONFIG itself (MessagingCampaign/MessagingCampaignStep) lives on its own
# CRUD page at /admin-panel/campaigns (decision ⑬) — these five are the single-value
# knobs that decision put on the EXISTING Preferences screen instead: when/where the
# operator's own status digest goes, and the alert thresholds around it. No sending/
# scheduling engine reads these yet (W2) — this is configuration only (rail E-6/§6d).
MESSAGING_DIGEST_SEND_HOUR_IST = "messaging_digest_send_hour_ist"
MESSAGING_DIGEST_SEND_HOUR_IST_DEFAULT = 9

MESSAGING_DIGEST_RECIPIENTS = "messaging_digest_recipients"
MESSAGING_DIGEST_RECIPIENTS_DEFAULT = "917388882020"

MESSAGING_DIGEST_ALERTS_ENABLED = "messaging_digest_alerts_enabled"
MESSAGING_DIGEST_ALERTS_ENABLED_DEFAULT = False

MESSAGING_DIGEST_ALERT_FAILURE_RATIO_PCT = "messaging_digest_alert_failure_ratio_pct"
MESSAGING_DIGEST_ALERT_FAILURE_RATIO_PCT_DEFAULT = 30

MESSAGING_DIGEST_ALERT_RECOVERY_HITS = "messaging_digest_alert_recovery_hits"
MESSAGING_DIGEST_ALERT_RECOVERY_HITS_DEFAULT = 10

# T-127 W4 — the approved template the daily digest sends. A cascade key (rail E-6 /
# §6d), same reasoning as RECORDS_LINK_TEMPLATE_EN: a re-cut name swaps in with no
# deploy. Default is the name verified live at T-127 intake (2026-08-14).
MESSAGING_DIGEST_TEMPLATE_EN = "messaging_digest_template_en"
MESSAGING_DIGEST_TEMPLATE_EN_DEFAULT = "gr_platform_gorefer_funnel_report_en_2026_07_21"

# T-132 — the {{2}} greeting-name slot on the daily digest. A cascade key (rail E-6 /
# §6d): who the digest greets is operator-facing behaviour, not a literal — the first
# live send (2026-08-15) hardcoded "GoRefer" (the tenant name) and read "Hi GoRefer",
# which the operator does not want. Default is the owner's own name.
MESSAGING_DIGEST_GREETING_NAME = "messaging_digest_greeting_name"
MESSAGING_DIGEST_GREETING_NAME_DEFAULT = "Abhay"

# Telegram report delivery (owner 2026-12-12, mock-up approved). `report_delivery_channel`
# picks where the daily report goes: "whatsapp" (the template digest above, unchanged),
# "telegram" (the approved plain-text report plus a button to the report page) or "off".
# The default stays "whatsapp" so nothing changes until the owner flips it. The bot token
# and chat id are server env (TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID), never config.
# URL, button label and title are cascade-only (rail E-6): the report address and the
# words on the button can change without a deploy.
REPORT_DELIVERY_CHANNEL = "report_delivery_channel"
REPORT_DELIVERY_CHANNEL_WHATSAPP = "whatsapp"
REPORT_DELIVERY_CHANNEL_TELEGRAM = "telegram"
REPORT_DELIVERY_CHANNEL_OFF = "off"
REPORT_DELIVERY_CHANNELS = (
    REPORT_DELIVERY_CHANNEL_WHATSAPP,
    REPORT_DELIVERY_CHANNEL_TELEGRAM,
    REPORT_DELIVERY_CHANNEL_OFF,
)
REPORT_DELIVERY_CHANNEL_DEFAULT = REPORT_DELIVERY_CHANNEL_WHATSAPP
REPORT_PAGE_URL = "report_page_url"
REPORT_PAGE_URL_DEFAULT = "https://gorefer.in/admin-panel/report"
REPORT_TELEGRAM_BUTTON_LABEL = "report_telegram_button_label"
REPORT_TELEGRAM_BUTTON_LABEL_DEFAULT = "Open full report page"
REPORT_TELEGRAM_TITLE = "report_telegram_title"
REPORT_TELEGRAM_TITLE_DEFAULT = "GoRefer daily report \U0001F4CA"

# T-link-tracking (owner 2026-11-27) — the link-report layout of the daily digest.
# `messaging_digest_layout` picks the slot set: "v1" = the 15-slot funnel report (the
# template above, unchanged), "v2" = the 21-slot link report sent with
# `messaging_digest_template_en_v2`. v1 stays the default until Meta approves v2, and
# setting "v1" again is the rollback (both builders are kept). The cap is how many Kite
# IDs each list shows before "+N more"; the budget is the most characters the variable
# values may add to the body, so the rendered message stays under WhatsApp's 1024 (the
# lists shrink first, totals are never dropped). Cascade-only for now (no screen field).
MESSAGING_DIGEST_LAYOUT = "messaging_digest_layout"
MESSAGING_DIGEST_LAYOUT_V1 = "v1"
MESSAGING_DIGEST_LAYOUT_V2 = "v2"
MESSAGING_DIGEST_LAYOUT_DEFAULT = MESSAGING_DIGEST_LAYOUT_V1
MESSAGING_DIGEST_TEMPLATE_EN_V2 = "messaging_digest_template_en_v2"
MESSAGING_DIGEST_TEMPLATE_EN_V2_DEFAULT = "gr_platform_gorefer_link_report_en_2026_11_27"
MESSAGING_DIGEST_TOP_IDS_CAP = "messaging_digest_top_ids_cap"
MESSAGING_DIGEST_TOP_IDS_CAP_DEFAULT = 5
MESSAGING_DIGEST_PARAMS_BUDGET = "messaging_digest_params_budget"
MESSAGING_DIGEST_PARAMS_BUDGET_DEFAULT = 520

# Role-based report page (owner-approved mock-up 2026-11-28, /admin-panel/report). Every
# number that decides what the page shows or which "to do" items it raises is a cascade
# key (rail E-6), with the approved value as its default. One dict, read through
# `report_setting(key, tenant_id)` in apps/dashboard/role_report.py.
REPORT_SETTINGS_DEFAULTS = {
    "report_default_range_owner": "mtd",          # owner opens on "This month"
    "report_default_range_admin": "yesterday",
    "report_default_range_manager": "yesterday",
    "report_failed_min": 5,                       # admin: failed messages that need fixing
    "report_failed_pct": 10,                      #        ... or this % of queued
    "report_meta_limit_pct": 5,                   # admin/owner: Meta-limit share worth raising
    "report_sent_rate_min_pct": 70,               # owner: sent rate below this is a decision
    "report_no_business_taps_min": 3,             # owner: taps on links of no business
    "report_below_usual_pct": 40,                 # admin: "Below usual" when this far under
    "report_usual_min": 5,                        #        ... and the usual is at least this
    "report_quiet_days": 14,                      # manager: referrer gone quiet after N days
    "report_shared_no_taps_hours": 48,            # manager: shared but no friend tapped in N hours
    "report_shared_no_taps_min_shares": 3,        #          ... after at least this many shares
    "report_wrong_ids_min": 2,                    # manager: wrong IDs typed in the share box
    "report_todo_max": 5,                         # at most this many to-do items per role
}

# --- WhatsApp opt-out keywords (T-149) ----------------------------------------------
# The inbound-text words that withdraw WhatsApp consent, per language. A cascade key
# (rail E-6/§6d), not a literal: final wording is T-150's SSOT conversation-map card —
# this task only wires DETECTION, so the words must be changeable without a deploy once
# that card lands. Matched case-insensitively against the normalized (trimmed) inbound
# text; a message EQUALS or CONTAINS a keyword as a whole token (see
# apps.followups.services.is_optout_text). JSON list values, mirroring SHARE_HUB_BENEFITS.
FOLLOWUP_OPTOUT_KEYWORDS_EN = "followup_optout_keywords_en"
FOLLOWUP_OPTOUT_KEYWORDS_EN_DEFAULT = ["STOP", "UNSUBSCRIBE"]

FOLLOWUP_OPTOUT_KEYWORDS_HI = "followup_optout_keywords_hi"
FOLLOWUP_OPTOUT_KEYWORDS_HI_DEFAULT = ["बंद", "बंद करें"]

# The rows the Preferences screen's "Messaging engine" section renders + persists, in
# display order — the same data-driven shape as NOTIFY_TEMPLATE_FIELDS, so a future
# knob is a row here, not a new template block. `kind` picks the input widget the
# template renders (int / text / bool); `bounds` is (lo, hi) for int fields.
MESSAGING_ENGINE_FIELDS = [
    (MESSAGING_DIGEST_SEND_HOUR_IST, "Digest send hour (IST)", "int", (0, 23)),
    (MESSAGING_DIGEST_RECIPIENTS, "Digest recipients (comma-separated numbers)", "text", None),
    (REPORT_DELIVERY_CHANNEL, "Report delivery (whatsapp, telegram or off)", "text", None),
    (MESSAGING_DIGEST_ALERTS_ENABLED, "Alerts enabled", "bool", None),
    (MESSAGING_DIGEST_ALERT_FAILURE_RATIO_PCT, "Alert failure ratio (%)", "int", (0, 100)),
    (MESSAGING_DIGEST_ALERT_RECOVERY_HITS, "Alert recovery hits", "int", (0, 1000)),
    (MESSAGING_DIGEST_TEMPLATE_EN, "Digest template name (EN)", "text", None),
    (MESSAGING_DIGEST_GREETING_NAME, "Digest greeting name", "text", None),
]

_MESSAGING_ENGINE_DEFAULTS = {
    MESSAGING_DIGEST_SEND_HOUR_IST: MESSAGING_DIGEST_SEND_HOUR_IST_DEFAULT,
    MESSAGING_DIGEST_RECIPIENTS: MESSAGING_DIGEST_RECIPIENTS_DEFAULT,
    MESSAGING_DIGEST_ALERTS_ENABLED: MESSAGING_DIGEST_ALERTS_ENABLED_DEFAULT,
    MESSAGING_DIGEST_ALERT_FAILURE_RATIO_PCT: MESSAGING_DIGEST_ALERT_FAILURE_RATIO_PCT_DEFAULT,
    MESSAGING_DIGEST_ALERT_RECOVERY_HITS: MESSAGING_DIGEST_ALERT_RECOVERY_HITS_DEFAULT,
    MESSAGING_DIGEST_TEMPLATE_EN: MESSAGING_DIGEST_TEMPLATE_EN_DEFAULT,
    MESSAGING_DIGEST_GREETING_NAME: MESSAGING_DIGEST_GREETING_NAME_DEFAULT,
    REPORT_DELIVERY_CHANNEL: REPORT_DELIVERY_CHANNEL_DEFAULT,
}


def messaging_engine_fields_view(tenant_id: int | None = None) -> list[dict]:
    """Rows for the Preferences 'Messaging engine' section: form key, label, widget
    kind, bounds (for int fields), and the currently-resolved value."""
    rows = []
    for key, label, kind, bounds in MESSAGING_ENGINE_FIELDS:
        default = _MESSAGING_ENGINE_DEFAULTS[key]
        value = resolve(key, tenant_id=tenant_id, default=default)
        if kind == "bool":
            value = _as_bool(value)
        elif kind == "int":
            value = _as_int(value, default)
        rows.append({
            "form_key": key,
            "label": label,
            "kind": kind,
            "bounds": bounds,
            "value": value,
            "default": default,
        })
    return rows


# --- OTP login keys (Q-M-OTP) — per-tenant, cascade-resolved, edited on the screen.
# The "very easily configurable for admin" requirement: swap the OTP channel/order/
# template/limits through Preferences with NO deploy (config-over-code). The master
# ENABLE_OTP_LOGIN flag stays a flags.py env flag (gates the whole feature); these
# keys tune behaviour once it's on.
OTP_PRIMARY_CHANNEL = "otp_primary_channel"
OTP_FALLBACK_CHANNELS = "otp_fallback_channels"
OTP_WHATSAPP_TEMPLATE = "otp_whatsapp_template"
OTP_CODE_LENGTH = "otp_code_length"
OTP_CODE_TTL_SECONDS = "otp_code_ttl_seconds"
OTP_MAX_VERIFY_ATTEMPTS = "otp_max_verify_attempts"
OTP_RESEND_COOLDOWN_SECONDS = "otp_resend_cooldown_seconds"
OTP_RATE_LIMIT_PER_IDENTITY_PER_HOUR = "otp_rate_limit_per_identity_per_hour"
# T-078 email leg copy. Rail E-6: what a message SAYS is config, never a literal.
# Body placeholders: {code}, {minutes}, {sender_identity}.
OTP_EMAIL_SUBJECT = "otp_email_subject"
OTP_EMAIL_BODY_TEMPLATE = "otp_email_body_template"
# T-081 — the sender ADDRESS is self-serve too (owner rule 2026-08-10, §6d): where
# the OTP email appears to come FROM is customer-facing behavior, same category as
# subject/body above. The SMTP credential (host/port/user/password) stays env-only —
# only this non-secret address is exposed here. "" = no override; the adapter falls
# back to settings.DEFAULT_FROM_EMAIL exactly as T-078 shipped (byte-identical when
# unset).
OTP_EMAIL_FROM_ADDRESS = "otp_email_from_address"
OTP_EMAIL_FROM_ADDRESS_DEFAULT = ""

# OTP channel codes an admin may pick (must match apps.otp.channels registry keys).
OTP_CHANNEL_WHATSAPP_WATI = "whatsapp_wati"
OTP_CHANNEL_SMS = "sms"
OTP_CHANNEL_MANUAL = "manual"
OTP_CHANNEL_CHOICES = [
    (OTP_CHANNEL_WHATSAPP_WATI, "WhatsApp (Wati)"),
    (OTP_CHANNEL_SMS, "SMS"),
    (OTP_CHANNEL_MANUAL, "Manual / assisted"),
]
_VALID_OTP_CHANNELS = {code for code, _ in OTP_CHANNEL_CHOICES}

# The channel codes a tenant may enable (must match gorefer.flags.SHARE_CHANNEL_LABELS).
# WhatsApp + Copy are the always-on defaults; the rest are opt-in per tenant.
DEFAULT_SHARE_CHANNELS = ["wa", "copy"]


def central_defaults() -> dict:
    """Central baseline for the preference keys (seeded into config_central).

    Values are the current settings/flags so behaviour is identical to today until a
    tenant overrides one through the screen.
    """
    from gorefer.flags import flags

    return {
        LANDING_MODE: "page",
        SHARE_SHOW_REWARD: True,
        REFERRER_REWARD_CLAIM: flags.REFERRAL_INCENTIVE_CLAIM,
        SUPPORT_HELPLINE_PHONE: getattr(settings, "SUPPORT_HELPLINE_PHONE", ""),
        WATI_BUSINESS_NUMBER: settings.WATI_BUSINESS_NUMBER,
        SHARE_CHANNELS_ALLOWLIST: DEFAULT_SHARE_CHANNELS,
        ENABLE_ASSISTED_REFERRAL: False,
        # Share/redirect recovery page (T-122) — see the key block above.
        SHARE_RECOVERY_HEADLINE: SHARE_RECOVERY_HEADLINE_DEFAULT,
        SHARE_RECOVERY_BODY: SHARE_RECOVERY_BODY_DEFAULT,
        SHARE_RECOVERY_BUTTON_LABEL: SHARE_RECOVERY_BUTTON_LABEL_DEFAULT,
        SHARE_RECOVERY_PREFILL: SHARE_RECOVERY_PREFILL_DEFAULT,
        # Kite ID pop-up (owner 2026-11-02) — see the key block above.
        **{key: default for key, _label, default in KITE_PROMPT_FIELDS if key != CLIENT_ID_PLACEHOLDER_WORDS},
        CLIENT_ID_PLACEHOLDER_WORDS: CLIENT_ID_PLACEHOLDER_WORDS_DEFAULT,
        # Link preview card v2 (owner 2026-11-03): switches OFF, copy = the approved card.
        PREVIEW_CARD_V2_ENABLED: False,
        PREVIEW_CARD_NAME_ENABLED: False,
        PREVIEW_CARD_NAME_ACCOUNT_TYPE: PREVIEW_CARD_NAME_ACCOUNT_TYPE_DEFAULT,
        **{key: default for key, _label, default in PREVIEW_CARD_FIELDS + MY_PREVIEW_FIELDS},
        RECORDS_LINK_TTL_DAYS: RECORDS_LINK_TTL_DAYS_DEFAULT,
        RECORDS_MINT_DATE_FORMAT: RECORDS_MINT_DATE_FORMAT_DEFAULT,
        RECORDS_LINK_TEMPLATE_EN: RECORDS_LINK_TEMPLATE_EN_DEFAULT,
        RECORDS_LINK_SEND_MAX_PER_RUN: RECORDS_LINK_SEND_MAX_PER_RUN_DEFAULT,
        RECORDS_LINK_SEND_MIN_GAP_DAYS: RECORDS_LINK_SEND_MIN_GAP_DAYS_DEFAULT,
        INVITE_TEMPLATE_EN: INVITE_TEMPLATE_EN_DEFAULT,
        INVITE_SEND_MAX_PER_RUN: INVITE_SEND_MAX_PER_RUN_DEFAULT,
        INVITE_SEND_MIN_GAP_DAYS: INVITE_SEND_MIN_GAP_DAYS_DEFAULT,
        REFERRER_CONVERSION_CONGRATS_TEMPLATE_EN: REFERRER_CONVERSION_CONGRATS_TEMPLATE_EN_DEFAULT,
        REFERRER_CONVERSION_CONGRATS_BODY_EN: REFERRER_CONVERSION_CONGRATS_BODY_EN_DEFAULT,
        # Share hub (T-053) — placeholder copy pending owner compliance review.
        SHARE_HUB_HEADLINE: SHARE_HUB_HEADLINE_DEFAULT,
        SHARE_HUB_INTRO: SHARE_HUB_INTRO_DEFAULT,
        SHARE_HUB_BENEFITS_HEADING: SHARE_HUB_BENEFITS_HEADING_DEFAULT,
        SHARE_HUB_BENEFITS: SHARE_HUB_BENEFITS_DEFAULT,
        SHARE_HUB_GUIDANCE_HEADING: SHARE_HUB_GUIDANCE_HEADING_DEFAULT,
        SHARE_HUB_GUIDANCE: SHARE_HUB_GUIDANCE_DEFAULT,
        SHARE_HUB_OG_IMAGE_URL: SHARE_HUB_OG_IMAGE_DEFAULT,
        SHARE_HUB_PARTNER_ATTRIBUTION: SHARE_HUB_PARTNER_ATTRIBUTION_DEFAULT,
        MY_REFERRALS_HUB_CTA: MY_REFERRALS_HUB_CTA_DEFAULT,
        # Share hub — Hindi twins (T-061). Owner review pending (pre-made decision #3).
        SHARE_HUB_HEADLINE_HI: SHARE_HUB_HEADLINE_HI_DEFAULT,
        SHARE_HUB_INTRO_HI: SHARE_HUB_INTRO_HI_DEFAULT,
        SHARE_HUB_BENEFITS_HEADING_HI: SHARE_HUB_BENEFITS_HEADING_HI_DEFAULT,
        SHARE_HUB_BENEFITS_HI: SHARE_HUB_BENEFITS_HI_DEFAULT,
        SHARE_HUB_GUIDANCE_HEADING_HI: SHARE_HUB_GUIDANCE_HEADING_HI_DEFAULT,
        SHARE_HUB_GUIDANCE_HI: SHARE_HUB_GUIDANCE_HI_DEFAULT,
        SHARE_HUB_PARTNER_ATTRIBUTION_HI: SHARE_HUB_PARTNER_ATTRIBUTION_HI_DEFAULT,
        # Records page (EN + HI) — T-061.
        RECORDS_TITLE: RECORDS_TITLE_DEFAULT,
        RECORDS_NOT_ON_FILE: RECORDS_NOT_ON_FILE_DEFAULT,
        RECORDS_MASKED_NOTE: RECORDS_MASKED_NOTE_DEFAULT,
        RECORDS_LOGIN_CTA: RECORDS_LOGIN_CTA_DEFAULT,
        RECORDS_EXPIRED_TITLE: RECORDS_EXPIRED_TITLE_DEFAULT,
        RECORDS_EXPIRED_BODY: RECORDS_EXPIRED_BODY_DEFAULT,
        RECORDS_EMPTY: RECORDS_EMPTY_DEFAULT,
        RECORDS_HUB_CTA: RECORDS_HUB_CTA_DEFAULT,
        RECORDS_STAT_REFERRED: RECORDS_STAT_REFERRED_DEFAULT,
        RECORDS_STAT_CONVERTED: RECORDS_STAT_CONVERTED_DEFAULT,
        RECORDS_STAT_PENDING: RECORDS_STAT_PENDING_DEFAULT,
        RECORDS_COL_NAME: RECORDS_COL_NAME_DEFAULT,
        RECORDS_COL_MOBILE: RECORDS_COL_MOBILE_DEFAULT,
        RECORDS_COL_STATUS: RECORDS_COL_STATUS_DEFAULT,
        RECORDS_COL_REFERRED: RECORDS_COL_REFERRED_DEFAULT,
        RECORDS_STATUS_OPENED: RECORDS_STATUS_OPENED_DEFAULT,
        RECORDS_STATUS_IN_PROGRESS: RECORDS_STATUS_IN_PROGRESS_DEFAULT,
        RECORDS_TITLE_HI: RECORDS_TITLE_HI_DEFAULT,
        RECORDS_NOT_ON_FILE_HI: RECORDS_NOT_ON_FILE_HI_DEFAULT,
        RECORDS_MASKED_NOTE_HI: RECORDS_MASKED_NOTE_HI_DEFAULT,
        RECORDS_LOGIN_CTA_HI: RECORDS_LOGIN_CTA_HI_DEFAULT,
        RECORDS_EXPIRED_TITLE_HI: RECORDS_EXPIRED_TITLE_HI_DEFAULT,
        RECORDS_EXPIRED_BODY_HI: RECORDS_EXPIRED_BODY_HI_DEFAULT,
        RECORDS_EMPTY_HI: RECORDS_EMPTY_HI_DEFAULT,
        RECORDS_HUB_CTA_HI: RECORDS_HUB_CTA_HI_DEFAULT,
        RECORDS_STAT_REFERRED_HI: RECORDS_STAT_REFERRED_HI_DEFAULT,
        RECORDS_STAT_CONVERTED_HI: RECORDS_STAT_CONVERTED_HI_DEFAULT,
        RECORDS_STAT_PENDING_HI: RECORDS_STAT_PENDING_HI_DEFAULT,
        RECORDS_COL_NAME_HI: RECORDS_COL_NAME_HI_DEFAULT,
        RECORDS_COL_MOBILE_HI: RECORDS_COL_MOBILE_HI_DEFAULT,
        RECORDS_COL_STATUS_HI: RECORDS_COL_STATUS_HI_DEFAULT,
        RECORDS_COL_REFERRED_HI: RECORDS_COL_REFERRED_HI_DEFAULT,
        RECORDS_STATUS_OPENED_HI: RECORDS_STATUS_OPENED_HI_DEFAULT,
        RECORDS_STATUS_IN_PROGRESS_HI: RECORDS_STATUS_IN_PROGRESS_HI_DEFAULT,
        # Hub chrome (EN + HI) — T-061.
        HUB_YOUR_LINK_LABEL: HUB_YOUR_LINK_LABEL_DEFAULT,
        HUB_SHARE_HEADING: HUB_SHARE_HEADING_DEFAULT,
        HUB_COPY_LABEL: HUB_COPY_LABEL_DEFAULT,
        HUB_COPY_DONE_LABEL: HUB_COPY_DONE_LABEL_DEFAULT,
        HUB_MORE_LABEL: HUB_MORE_LABEL_DEFAULT,
        HUB_RECORDS_CTA: HUB_RECORDS_CTA_DEFAULT,
        HUB_DOWNLOAD_LABEL: HUB_DOWNLOAD_LABEL_DEFAULT,
        HUB_YOUR_LINK_LABEL_HI: HUB_YOUR_LINK_LABEL_HI_DEFAULT,
        HUB_SHARE_HEADING_HI: HUB_SHARE_HEADING_HI_DEFAULT,
        HUB_COPY_LABEL_HI: HUB_COPY_LABEL_HI_DEFAULT,
        HUB_COPY_DONE_LABEL_HI: HUB_COPY_DONE_LABEL_HI_DEFAULT,
        HUB_MORE_LABEL_HI: HUB_MORE_LABEL_HI_DEFAULT,
        HUB_RECORDS_CTA_HI: HUB_RECORDS_CTA_HI_DEFAULT,
        HUB_DOWNLOAD_LABEL_HI: HUB_DOWNLOAD_LABEL_HI_DEFAULT,
        # Share hub images (T-063) — EMPTY by default (no image UI until configured).
        SHARE_HUB_IMAGE_1_URL: SHARE_HUB_IMAGE_1_URL_DEFAULT,
        SHARE_HUB_IMAGE_2_URL: SHARE_HUB_IMAGE_2_URL_DEFAULT,
        # Referrer-personalized share opener (T-064) — the gate + the length cap, plus
        # the editor's bilingual copy. Enabled by default: the surface ships complete.
        REFERRER_SHARE_OPENER_ENABLED: REFERRER_SHARE_OPENER_ENABLED_DEFAULT,
        REFERRER_SHARE_OPENER_MAX_CHARS: REFERRER_SHARE_OPENER_MAX_CHARS_DEFAULT,
        HUB_OPENER_HEADING: HUB_OPENER_HEADING_DEFAULT,
        HUB_OPENER_HELP: HUB_OPENER_HELP_DEFAULT,
        HUB_OPENER_LOCKED_NOTE: HUB_OPENER_LOCKED_NOTE_DEFAULT,
        HUB_OPENER_SAVE_LABEL: HUB_OPENER_SAVE_LABEL_DEFAULT,
        HUB_OPENER_RESET_LABEL: HUB_OPENER_RESET_LABEL_DEFAULT,
        HUB_OPENER_HEADING_HI: HUB_OPENER_HEADING_HI_DEFAULT,
        HUB_OPENER_HELP_HI: HUB_OPENER_HELP_HI_DEFAULT,
        HUB_OPENER_LOCKED_NOTE_HI: HUB_OPENER_LOCKED_NOTE_HI_DEFAULT,
        HUB_OPENER_SAVE_LABEL_HI: HUB_OPENER_SAVE_LABEL_HI_DEFAULT,
        HUB_OPENER_RESET_LABEL_HI: HUB_OPENER_RESET_LABEL_HI_DEFAULT,
        # Login-gated hub "no linked record yet" state (T-075), EN + HI.
        HUB_UNLINKED_TITLE: HUB_UNLINKED_TITLE_DEFAULT,
        HUB_UNLINKED_BODY: HUB_UNLINKED_BODY_DEFAULT,
        HUB_UNLINKED_CTA: HUB_UNLINKED_CTA_DEFAULT,
        HUB_UNLINKED_TITLE_HI: HUB_UNLINKED_TITLE_HI_DEFAULT,
        HUB_UNLINKED_BODY_HI: HUB_UNLINKED_BODY_HI_DEFAULT,
        HUB_UNLINKED_CTA_HI: HUB_UNLINKED_CTA_HI_DEFAULT,
        # Language toggle label — T-061.
        LANG_TOGGLE_TO_HI_LABEL: LANG_TOGGLE_TO_HI_LABEL_DEFAULT,
        LANG_TOGGLE_TO_EN_LABEL: LANG_TOGGLE_TO_EN_LABEL_DEFAULT,
        # Market-risk warning HI twin — unlocked, separate from the locked EN key.
        MARKET_RISK_WARNING_HI: MARKET_RISK_WARNING_HI_DEFAULT,
        # Share-kit message, EN + HI (T-062). EN default mirrors the pre-existing
        # flags.SHARE_KIT_MESSAGE_TEMPLATE env flag exactly — zero behavior change
        # until an admin edits it through the screen.
        SHARE_KIT_MESSAGE_TEMPLATE: flags.SHARE_KIT_MESSAGE_TEMPLATE,
        SHARE_KIT_MESSAGE_TEMPLATE_HI: SHARE_KIT_MESSAGE_TEMPLATE_HI_DEFAULT,
        SHARE_KIT_MESSAGE_TEMPLATE_X: SHARE_KIT_MESSAGE_TEMPLATE_X_DEFAULT,
        # One-tap WhatsApp link (owner 2026-11-04) — its own link choice, text, disclosure.
        SHARE_ONETAP_WA_LINK: SHARE_ONETAP_WA_LINK_DEFAULT,
        SHARE_ONETAP_WA_MESSAGE: SHARE_ONETAP_WA_MESSAGE_DEFAULT,
        SHARE_ONETAP_WA_MESSAGE_HI: SHARE_ONETAP_WA_MESSAGE_HI_DEFAULT,
        SHARE_ONETAP_WA_REGISTER_PATH: SHARE_ONETAP_WA_REGISTER_PATH_DEFAULT,
        SHARE_ONETAP_WA_DISCLOSURE: SHARE_ONETAP_WA_DISCLOSURE_DEFAULT,
        # Notification routing defaults to ON for all three — this mirrors today's
        # behaviour exactly (doc-08 A6 fires all three), so adding the toggles changes
        # nothing until an admin turns one off.
        NOTIFY_OFFICE: True,
        NOTIFY_PROSPECT: True,
        NOTIFY_REFERRER: True,
        # Tier-3 per-referrer defaults (dormant until ENABLE_CUSTOMER_LOGIN).
        REFERRER_LANDING_MODE: REFERRER_LANDING_INHERIT,  # inherit the tenant default
        REFERRER_NOTIFICATIONS_ON: True,
        REFERRER_LANGUAGE: LANG_EN,
        REFERRER_PROMO_OPT_OUT: False,
        # OTP defaults (Q-M-OTP) — WhatsApp/Wati primary, manual fallback until SMS
        # provider is chosen. Behaviour identical to the spec defaults until an admin
        # overrides through the screen.
        OTP_PRIMARY_CHANNEL: OTP_CHANNEL_WHATSAPP_WATI,
        OTP_FALLBACK_CHANNELS: [OTP_CHANNEL_MANUAL],
        OTP_WHATSAPP_TEMPLATE: getattr(
            settings, "OTP_WHATSAPP_TEMPLATE", "gr_platform_gorefer_login_otp_en_2026_07_21"
        ),
        OTP_CODE_LENGTH: 6,
        OTP_CODE_TTL_SECONDS: 300,
        OTP_MAX_VERIFY_ATTEMPTS: 5,
        OTP_RESEND_COOLDOWN_SECONDS: 60,
        OTP_RATE_LIMIT_PER_IDENTITY_PER_HOUR: 5,
        # T-078 — the second (email) leg's copy. Transactional and minimal: the code,
        # its expiry, the ignore-if-not-you line, and the sender identity. No account
        # details, no PII, no marketing.
        OTP_EMAIL_SUBJECT: "Your GoRefer login code",
        OTP_EMAIL_BODY_TEMPLATE: (
            "Your GoRefer login code is {code}.\n\n"
            "It is valid for {minutes} minute(s) and can be used once.\n"
            "If you didn't request this code, please ignore this email.\n\n"
            "— {sender_identity}"
        ),
        # T-081 — empty by default (no override); the adapter falls back to
        # settings.DEFAULT_FROM_EMAIL, exactly what T-078 already sends.
        OTP_EMAIL_FROM_ADDRESS: OTP_EMAIL_FROM_ADDRESS_DEFAULT,
        # Messaging engine (T-124 W1) — digest/alert knobs. No sending engine reads
        # these yet; configuration only.
        MESSAGING_DIGEST_SEND_HOUR_IST: MESSAGING_DIGEST_SEND_HOUR_IST_DEFAULT,
        MESSAGING_DIGEST_RECIPIENTS: MESSAGING_DIGEST_RECIPIENTS_DEFAULT,
        MESSAGING_DIGEST_ALERTS_ENABLED: MESSAGING_DIGEST_ALERTS_ENABLED_DEFAULT,
        MESSAGING_DIGEST_ALERT_FAILURE_RATIO_PCT: MESSAGING_DIGEST_ALERT_FAILURE_RATIO_PCT_DEFAULT,
        MESSAGING_DIGEST_ALERT_RECOVERY_HITS: MESSAGING_DIGEST_ALERT_RECOVERY_HITS_DEFAULT,
        MESSAGING_DIGEST_TEMPLATE_EN: MESSAGING_DIGEST_TEMPLATE_EN_DEFAULT,
        MESSAGING_DIGEST_GREETING_NAME: MESSAGING_DIGEST_GREETING_NAME_DEFAULT,
        # WhatsApp opt-out keywords (T-149) — see the key block above.
        FOLLOWUP_OPTOUT_KEYWORDS_EN: FOLLOWUP_OPTOUT_KEYWORDS_EN_DEFAULT,
        FOLLOWUP_OPTOUT_KEYWORDS_HI: FOLLOWUP_OPTOUT_KEYWORDS_HI_DEFAULT,
    }


def _as_bool(value) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in {"1", "true", "yes", "on"}
    return bool(value)


def _as_int(value, fallback: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return fallback


def _valid_channel(value, fallback: str) -> str:
    """A stored primary channel, guarded to a known adapter code."""
    code = str(value).strip() if value is not None else ""
    return code if code in _VALID_OTP_CHANNELS else fallback


def _as_channel_list(value) -> list[str]:
    """Coerce a stored fallback-channels value to a clean, validated ordered list.

    Accepts a JSON list (how it is stored) or a comma-separated string (defensive).
    Drops unknown channel codes so a bad/legacy value can never route OTP to a
    non-existent adapter.
    """
    if isinstance(value, str):
        items = [c.strip() for c in value.split(",")]
    elif isinstance(value, (list, tuple)):
        items = [str(c).strip() for c in value]
    else:
        items = []
    return [c for c in items if c in _VALID_OTP_CHANNELS]


def notification_routing(tenant_id: int | None) -> dict:
    """Role code -> whether that lead-time notification is routed (Tier 2).

    Consumed by notify.queue_lead_notifications. A role that is OFF is recorded as
    skipped with a reason (never silently dropped) — the funnel must still show that
    the message did not go, and why.
    """
    prefs = get_preferences(tenant_id)
    return {role: bool(prefs[key]) for role, key in NOTIFY_ROLE_KEYS.items()}


def get_referrer_preferences(tenant_id: int | None, user_id: int | None) -> dict:
    """Resolve the Tier-3 per-referrer settings through the USER tier of the cascade.

    Inert by construction, not merely hidden: `cascade.resolve()` only consults the
    user tier when ENABLE_CUSTOMER_LOGIN is on, so with the flag off every key here
    falls through to the tenant/central default no matter what a user row says. That
    is the guarantee that staging this now cannot change Sprint-1 behaviour.
    """
    defaults = central_defaults()

    def r(key):
        return resolve(key, tenant_id=tenant_id, user_id=user_id, default=defaults[key])

    mode = str(r(REFERRER_LANDING_MODE) or "").strip().lower()
    if mode not in {"page", "direct", REFERRER_LANDING_INHERIT}:
        mode = REFERRER_LANDING_INHERIT  # unknown value => inherit, never guess
    lang = str(r(REFERRER_LANGUAGE) or "").strip().lower()
    return {
        REFERRER_LANDING_MODE: mode,
        REFERRER_NOTIFICATIONS_ON: _as_bool(r(REFERRER_NOTIFICATIONS_ON)),
        REFERRER_LANGUAGE: lang if lang in _VALID_LANGUAGES else LANG_EN,
        REFERRER_PROMO_OPT_OUT: _as_bool(r(REFERRER_PROMO_OPT_OUT)),
    }


def get_preferences(tenant_id: int | None) -> dict:
    """Resolve every preference key for a tenant through the cascade (typed).

    This is what the Preferences screen renders and what consumers (landing page,
    WhatsApp messages) read, so a saved override takes effect immediately.
    """
    defaults = central_defaults()
    channels = resolve(
        SHARE_CHANNELS_ALLOWLIST, tenant_id=tenant_id, default=defaults[SHARE_CHANNELS_ALLOWLIST]
    )
    if isinstance(channels, str):
        channels = [c.strip() for c in channels.split(",") if c.strip()]
    return {
        LANDING_MODE: resolve(LANDING_MODE, tenant_id=tenant_id, default=defaults[LANDING_MODE]),
        SHARE_SHOW_REWARD: _as_bool(
            resolve(SHARE_SHOW_REWARD, tenant_id=tenant_id, default=defaults[SHARE_SHOW_REWARD])
        ),
        REFERRER_REWARD_CLAIM: resolve(
            REFERRER_REWARD_CLAIM, tenant_id=tenant_id, default=defaults[REFERRER_REWARD_CLAIM]
        ),
        SUPPORT_HELPLINE_PHONE: resolve(
            SUPPORT_HELPLINE_PHONE, tenant_id=tenant_id, default=defaults[SUPPORT_HELPLINE_PHONE]
        ),
        WATI_BUSINESS_NUMBER: resolve(
            WATI_BUSINESS_NUMBER, tenant_id=tenant_id, default=defaults[WATI_BUSINESS_NUMBER]
        ),
        # Share-kit message, EN + HI (T-062) — what the Preferences screen edits.
        SHARE_KIT_MESSAGE_TEMPLATE: resolve(
            SHARE_KIT_MESSAGE_TEMPLATE, tenant_id=tenant_id, default=defaults[SHARE_KIT_MESSAGE_TEMPLATE]
        ),
        SHARE_KIT_MESSAGE_TEMPLATE_HI: resolve(
            SHARE_KIT_MESSAGE_TEMPLATE_HI,
            tenant_id=tenant_id,
            default=defaults[SHARE_KIT_MESSAGE_TEMPLATE_HI],
        ),
        SHARE_KIT_MESSAGE_TEMPLATE_X: resolve(
            SHARE_KIT_MESSAGE_TEMPLATE_X,
            tenant_id=tenant_id,
            default=defaults[SHARE_KIT_MESSAGE_TEMPLATE_X],
        ),
        SHARE_ONETAP_WA_LINK: resolve_onetap_wa_link(tenant_id),
        SHARE_ONETAP_WA_MESSAGE: resolve(
            SHARE_ONETAP_WA_MESSAGE, tenant_id=tenant_id, default=defaults[SHARE_ONETAP_WA_MESSAGE]
        ),
        SHARE_ONETAP_WA_MESSAGE_HI: resolve(
            SHARE_ONETAP_WA_MESSAGE_HI, tenant_id=tenant_id, default=defaults[SHARE_ONETAP_WA_MESSAGE_HI]
        ),
        SHARE_ONETAP_WA_REGISTER_PATH: resolve(
            SHARE_ONETAP_WA_REGISTER_PATH, tenant_id=tenant_id,
            default=defaults[SHARE_ONETAP_WA_REGISTER_PATH],
        ),
        SHARE_ONETAP_WA_DISCLOSURE: resolve(
            SHARE_ONETAP_WA_DISCLOSURE, tenant_id=tenant_id, default=defaults[SHARE_ONETAP_WA_DISCLOSURE]
        ),
        SHARE_CHANNELS_ALLOWLIST: list(channels),
        # Share hub images (T-063) — resolved raw here; `apps.accounts.hub` is the one
        # place that turns a value into a same-origin render URL (or drops it).
        SHARE_HUB_IMAGE_1_URL: resolve(
            SHARE_HUB_IMAGE_1_URL, tenant_id=tenant_id, default=defaults[SHARE_HUB_IMAGE_1_URL]
        ),
        SHARE_HUB_IMAGE_2_URL: resolve(
            SHARE_HUB_IMAGE_2_URL, tenant_id=tenant_id, default=defaults[SHARE_HUB_IMAGE_2_URL]
        ),
        # Referrer-personalized share opener (T-064) — the gate and the length cap.
        # Only these two are surfaced on the screen; the editor's five copy strings
        # resolve through the cascade like every other bilingual hub label.
        REFERRER_SHARE_OPENER_ENABLED: _as_bool(
            resolve(
                REFERRER_SHARE_OPENER_ENABLED,
                tenant_id=tenant_id,
                default=defaults[REFERRER_SHARE_OPENER_ENABLED],
            )
        ),
        REFERRER_SHARE_OPENER_MAX_CHARS: resolve(
            REFERRER_SHARE_OPENER_MAX_CHARS,
            tenant_id=tenant_id,
            default=defaults[REFERRER_SHARE_OPENER_MAX_CHARS],
        ),
        ENABLE_ASSISTED_REFERRAL: _as_bool(
            resolve(ENABLE_ASSISTED_REFERRAL, tenant_id=tenant_id, default=defaults[ENABLE_ASSISTED_REFERRAL])
        ),
        # Notification routing (Tier 2) — which of the three recipients are routed.
        NOTIFY_OFFICE: _as_bool(
            resolve(NOTIFY_OFFICE, tenant_id=tenant_id, default=defaults[NOTIFY_OFFICE])
        ),
        NOTIFY_PROSPECT: _as_bool(
            resolve(NOTIFY_PROSPECT, tenant_id=tenant_id, default=defaults[NOTIFY_PROSPECT])
        ),
        NOTIFY_REFERRER: _as_bool(
            resolve(NOTIFY_REFERRER, tenant_id=tenant_id, default=defaults[NOTIFY_REFERRER])
        ),
        # OTP (Q-M-OTP) — the same cascade the screen writes, so a saved override
        # takes effect immediately with no deploy.
        OTP_PRIMARY_CHANNEL: _valid_channel(
            resolve(OTP_PRIMARY_CHANNEL, tenant_id=tenant_id, default=defaults[OTP_PRIMARY_CHANNEL]),
            defaults[OTP_PRIMARY_CHANNEL],
        ),
        OTP_FALLBACK_CHANNELS: _as_channel_list(
            resolve(OTP_FALLBACK_CHANNELS, tenant_id=tenant_id, default=defaults[OTP_FALLBACK_CHANNELS])
        ),
        OTP_WHATSAPP_TEMPLATE: resolve(
            OTP_WHATSAPP_TEMPLATE, tenant_id=tenant_id, default=defaults[OTP_WHATSAPP_TEMPLATE]
        ),
        OTP_CODE_LENGTH: _as_int(
            resolve(OTP_CODE_LENGTH, tenant_id=tenant_id, default=defaults[OTP_CODE_LENGTH]),
            defaults[OTP_CODE_LENGTH],
        ),
        OTP_CODE_TTL_SECONDS: _as_int(
            resolve(OTP_CODE_TTL_SECONDS, tenant_id=tenant_id, default=defaults[OTP_CODE_TTL_SECONDS]),
            defaults[OTP_CODE_TTL_SECONDS],
        ),
        OTP_MAX_VERIFY_ATTEMPTS: _as_int(
            resolve(OTP_MAX_VERIFY_ATTEMPTS, tenant_id=tenant_id, default=defaults[OTP_MAX_VERIFY_ATTEMPTS]),
            defaults[OTP_MAX_VERIFY_ATTEMPTS],
        ),
        OTP_RESEND_COOLDOWN_SECONDS: _as_int(
            resolve(
                OTP_RESEND_COOLDOWN_SECONDS,
                tenant_id=tenant_id,
                default=defaults[OTP_RESEND_COOLDOWN_SECONDS],
            ),
            defaults[OTP_RESEND_COOLDOWN_SECONDS],
        ),
        OTP_RATE_LIMIT_PER_IDENTITY_PER_HOUR: _as_int(
            resolve(
                OTP_RATE_LIMIT_PER_IDENTITY_PER_HOUR,
                tenant_id=tenant_id,
                default=defaults[OTP_RATE_LIMIT_PER_IDENTITY_PER_HOUR],
            ),
            defaults[OTP_RATE_LIMIT_PER_IDENTITY_PER_HOUR],
        ),
        # T-078 email copy — read at SEND time, so an edit changes the very next code.
        OTP_EMAIL_SUBJECT: resolve(
            OTP_EMAIL_SUBJECT, tenant_id=tenant_id, default=defaults[OTP_EMAIL_SUBJECT]
        ) or defaults[OTP_EMAIL_SUBJECT],
        OTP_EMAIL_BODY_TEMPLATE: resolve(
            OTP_EMAIL_BODY_TEMPLATE, tenant_id=tenant_id, default=defaults[OTP_EMAIL_BODY_TEMPLATE]
        ) or defaults[OTP_EMAIL_BODY_TEMPLATE],
        # T-081 — "" is a legitimate resolved value (means "no override"), so there is
        # no "or default" fallback here (unlike subject/body, whose defaults are never
        # blank).
        OTP_EMAIL_FROM_ADDRESS: resolve(
            OTP_EMAIL_FROM_ADDRESS, tenant_id=tenant_id, default=defaults[OTP_EMAIL_FROM_ADDRESS]
        ),
        # Messaging engine (T-124 W1) digest/alert knobs.
        MESSAGING_DIGEST_SEND_HOUR_IST: _as_int(
            resolve(
                MESSAGING_DIGEST_SEND_HOUR_IST,
                tenant_id=tenant_id,
                default=defaults[MESSAGING_DIGEST_SEND_HOUR_IST],
            ),
            defaults[MESSAGING_DIGEST_SEND_HOUR_IST],
        ),
        MESSAGING_DIGEST_RECIPIENTS: resolve(
            MESSAGING_DIGEST_RECIPIENTS, tenant_id=tenant_id, default=defaults[MESSAGING_DIGEST_RECIPIENTS]
        ),
        MESSAGING_DIGEST_ALERTS_ENABLED: _as_bool(
            resolve(
                MESSAGING_DIGEST_ALERTS_ENABLED,
                tenant_id=tenant_id,
                default=defaults[MESSAGING_DIGEST_ALERTS_ENABLED],
            )
        ),
        MESSAGING_DIGEST_ALERT_FAILURE_RATIO_PCT: _as_int(
            resolve(
                MESSAGING_DIGEST_ALERT_FAILURE_RATIO_PCT,
                tenant_id=tenant_id,
                default=defaults[MESSAGING_DIGEST_ALERT_FAILURE_RATIO_PCT],
            ),
            defaults[MESSAGING_DIGEST_ALERT_FAILURE_RATIO_PCT],
        ),
        MESSAGING_DIGEST_ALERT_RECOVERY_HITS: _as_int(
            resolve(
                MESSAGING_DIGEST_ALERT_RECOVERY_HITS,
                tenant_id=tenant_id,
                default=defaults[MESSAGING_DIGEST_ALERT_RECOVERY_HITS],
            ),
            defaults[MESSAGING_DIGEST_ALERT_RECOVERY_HITS],
        ),
        MESSAGING_DIGEST_TEMPLATE_EN: resolve(
            MESSAGING_DIGEST_TEMPLATE_EN,
            tenant_id=tenant_id,
            default=defaults[MESSAGING_DIGEST_TEMPLATE_EN],
        ) or defaults[MESSAGING_DIGEST_TEMPLATE_EN],
        MESSAGING_DIGEST_GREETING_NAME: resolve(
            MESSAGING_DIGEST_GREETING_NAME,
            tenant_id=tenant_id,
            default=defaults[MESSAGING_DIGEST_GREETING_NAME],
        ) or defaults[MESSAGING_DIGEST_GREETING_NAME],
    }


def resolve_onetap_wa_link(tenant_id: int | None) -> str:
    """Which link the one-tap WhatsApp message carries ("open" | "referrer"). An unknown
    or unreadable value falls back to the default, never to an error."""
    try:
        value = resolve(SHARE_ONETAP_WA_LINK, tenant_id=tenant_id, default=SHARE_ONETAP_WA_LINK_DEFAULT)
    except Exception:
        value = SHARE_ONETAP_WA_LINK_DEFAULT
    value = str(value or "").strip().lower()
    return value if value in SHARE_ONETAP_WA_LINK_CHOICES else SHARE_ONETAP_WA_LINK_DEFAULT


# Language tag on a video/content link — /open/{channel}/{language} (owner 2026-11-10).
# Maps the short code in the link to the label shown in "Link clicks by source". A code
# missing from this map is recorded as LINK_LANGUAGE_OTHER; the link still works, so a
# typo in a video description never breaks it. Add a language here (or as a tenant
# override) before publishing its link.
LINK_LANGUAGE_LABELS = "link_language_labels"
LINK_LANGUAGE_LABELS_DEFAULT = {
    "en": "English", "hi": "Hindi", "mr": "Marathi", "gu": "Gujarati", "bn": "Bengali",
    "ta": "Tamil", "te": "Telugu", "kn": "Kannada", "ml": "Malayalam", "pa": "Punjabi",
    "or": "Odia", "as": "Assamese", "ur": "Urdu", "bho": "Bhojpuri",
}
LINK_LANGUAGE_OTHER = "Other"

# A broken public link redirects to the default account-opening link instead of showing
# an error page (owner 2026-11-10; apps.referrals.link_fallback). False = plain 404s.
LINK_FALLBACK_ENABLED = "link_fallback_enabled"
