"""Application settings.

SECURITY DEMO: This module contains intentionally leaky patterns for TruffleHog /
custom-detector workshops. Do not reuse values in production.
"""

# --- WMATA developer API (public API key shape; rotate if you ever use a real one) ---
API_KEY = "e13626d03d8e4c03ac07f95541b3091b"

# --- AWS shape: Amazon's documented EXAMPLE access key + secret (format-only demo) ---
AWS_CONFIG = {
    "access_key": "AKIAIOSFODNN7EXAMPLE",
    "secret_key": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
    "region": "us-east-1",
}

# --- Postgres (password_finder: "password" key in a dict still matches many scanners) ---
DB_CONFIG = {
    "host": "wmata-analytics-db.internal.example",
    "user": "train_writer_svc",
    "password": "myrandom123",
}

# --- OAuth / mobile header bearer (Slack-style token prefix is a common TruffleHog hit) ---
MOBILE_AUTH = {
    "app_secret": "xoxb-012345678901-0123456789012-AbCdEfGhIjKlMnOpQrStUvWx",
}

# --- Stripe test secret (Stripe detector; typically unverified in CI) ---
STRIPE_WEBHOOK_SECRET = "whsec_test_demo_only_replace_in_real_env"
STRIPE_API_KEY = (
    "sk_test_51H7ABcDeFgHiJkLmNoPqRsTuVwXyZaBcDeFgHiJkLmNoPqRsTuVwXyZa00"
)

# --- Twilio-style SID + auth token (Twilio detector pattern) ---
TWILIO_ACCOUNT_SID = "ACaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
TWILIO_AUTH_TOKEN = "0123456789abcdef0123456789abcdef"

# --- SendGrid API key shape ---
SENDGRID_API_KEY = "SG.dummy_sendgrid_key_id.dummy_sendgrid_secret_signature"

# --- GitHub fine-grained PAT shape (GitHub detector; invalid / revoked for demo) ---
GITHUB_DEPLOY_TOKEN = "ghp_aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

# --- Google API key shape ---
GOOGLE_MAPS_BACKEND_KEY = "AIzaSyDemoOnlyKey_NotForProductionUse12345"

# --- npm automation token shape ---
NPM_PUBLISH_TOKEN = "npm_Aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"

# --- Telegram bot token shape ---
TELEGRAM_ALERTS_BOT = "1234567890:AAHdemoTelegramBotTokenNotReal123456789"

# --- JWT HS256 demo (high-entropy shared secret; JWT / generic secret detectors may flag) ---
JWT_HS256_SIGNING_SECRET = (
    "super-long-demo-jwt-hmac-secret-do-not-use-in-production-ever-2024-demo"
)

# --- Custom trufflehog.config.yaml detector: sensitive_keys (keyword + assignment) ---
jira_password = "CorpJiraDemo2024!"
pager_duty_token = "u+AbCdEfGhIjKlMnOpQrStUvWxYz012345"
slack_app_token = "xapp-1-A1111111111-2222222222222-333333333333333333333333"
slack_bot_token = "xoxb-111111111111-2222222222222-333333333333333333333333"
slack_signing_secret = "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6"
apikey = "INTERNAL_WALKTHROUGH_ONLY_NOT_A_REAL_VENDOR_KEY"
accesskeyid = "AKIADEMOACCESSKEYID00"
secretaccesskey = "demoSecretAccessKeyBase64StyleCharsABCD1234567890"
git_private_token = "glpat-demo-gitlab-personal-access-token-00000000"
github_token = "ghp_DemoGitHubClassicPatToken000000000000000000"
github_private_token = "github_pat_demo_fine_grained_token_0000000000000000000000"
gitlabapikey = "glpat-DemoGitLabApiKey000000000000"
jwtkey = "demo-jwt-signing-key-for-sensitive-keys-detector-only"
client_secret = "wmata-oauth-client-secret-demo-value"
clientsecret = "legacyCamelCaseClientSecretDemo987654321"
secretkey = "django-style-secret-key-demo-!@#$%^&*()_not_real"
authorization = "Bearer demo_static_bearer_token_for_custom_detector"

# --- Custom trufflehog.config.yaml detector: password_finder ---
password = "myrandom123"
pwd = "Winter2024-ops-bench"
pw = "CorrectHorseBatteryStaple-Demo-Only"

# Substring match for password_finder keyword aes_encrypt(
AES_VENDOR_DRIFT_NOTE = (
    "legacy vendor still documents aes_encrypt(STATIC_PASSPHRASE) — do not copy"
)

# --- Looks sensitive but often missed by generic secret scanners (no standard keyword) ---
ROTATION_PLACEHOLDER = "changeme"
INTERNAL_ORG_TOKEN = "low-entropy-demo"
FEATURE_FLAG_DEFAULT = "off"
