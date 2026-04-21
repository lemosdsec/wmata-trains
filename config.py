"""Application settings.

SECURITY DEMO: No credential literals here — values come from the environment.
`deploy/production.env` is loaded automatically when present (see _load_demo_env).
"""

import base64
import os
from pathlib import Path


def _load_demo_env() -> None:
    """Load `deploy/production.env` if it exists (local / workshop checkout)."""
    env_path = Path(__file__).resolve().parent / "deploy" / "production.env"
    if not env_path.is_file():
        return
    try:
        from dotenv import load_dotenv
    except ImportError:
        return
    load_dotenv(env_path)


_load_demo_env()


def _req(name: str) -> str:
    v = os.environ.get(name)
    if v is None or v == "":
        raise RuntimeError(
            f"Missing required environment variable {name!r}. "
            "For the demo checkout, ensure deploy/production.env exists or export vars."
        )
    return v


def _opt(name: str, default: str = "") -> str:
    return os.environ.get(name, default)


# --- WMATA (required for CLI / web demo) ---
API_KEY = _req("WMATA_API_KEY")

# --- AWS (standard env names; demo values live in deploy/production.env) ---
AWS_CONFIG = {
    "access_key": _opt("AWS_ACCESS_KEY_ID"),
    "secret_key": _opt("AWS_SECRET_ACCESS_KEY"),
    "region": _opt("AWS_DEFAULT_REGION", "us-east-1"),
}

# --- Postgres ---
DB_CONFIG = {
    "host": _opt("DB_HOST"),
    "user": _opt("DB_USER"),
    "password": _opt("DB_PASSWORD"),
}

# --- Mobile / Slack header ---
MOBILE_AUTH = {
    "app_secret": _opt("SLACK_BOT_TOKEN"),
}

# --- Other demo integrations (workshop / TruffleHog targets live in the env file) ---
STRIPE_WEBHOOK_SECRET = _opt("STRIPE_WEBHOOK_SECRET")
STRIPE_API_KEY = _opt("STRIPE_API_KEY")
TWILIO_ACCOUNT_SID = _opt("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = _opt("TWILIO_AUTH_TOKEN")
SENDGRID_API_KEY = _opt("SENDGRID_API_KEY")
GITHUB_DEPLOY_TOKEN = _opt("GITHUB_DEPLOY_TOKEN")
GOOGLE_MAPS_BACKEND_KEY = _opt("GOOGLE_MAPS_BACKEND_KEY")
NPM_PUBLISH_TOKEN = _opt("NPM_PUBLISH_TOKEN")
TELEGRAM_ALERTS_BOT = _opt("TELEGRAM_ALERTS_BOT")
JWT_HS256_SIGNING_SECRET = _opt("JWT_HS256_SIGNING_SECRET")


def _slack_incident_webhook_url() -> str:
    """Decode `SLACK_INCIDENT_WEBHOOK_B64` to the incident webhook URL."""
    b64 = _opt("SLACK_INCIDENT_WEBHOOK_B64")
    if b64:
        return base64.b64decode(b64).decode()
    return _opt("SLACK_INCIDENT_WEBHOOK_URL")


INCIDENT_WEBHOOK_URL = _slack_incident_webhook_url()

# --- Non-secret flags (still overridable via env for realism) ---
ROTATION_PLACEHOLDER = _opt("ROTATION_PLACEHOLDER", "changeme")
INTERNAL_ORG_TOKEN = _opt("INTERNAL_ORG_TOKEN", "low-entropy-demo")
FEATURE_FLAG_DEFAULT = _opt("FEATURE_FLAG_DEFAULT", "off")

# --- Vendor-doc substring demo (password_finder keyword), not a credential ---
AES_VENDOR_DRIFT_NOTE = (
    "legacy vendor still documents aes_encrypt(STATIC_PASSPHRASE) — do not copy"
)
