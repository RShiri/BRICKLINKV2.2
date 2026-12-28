"""Admin password check for the Streamlit dashboard."""
import hmac
import os


def admin_password_configured() -> bool:
    return bool(os.getenv("ADMIN_PASSWORD"))


def check_admin_password(attempt: str) -> bool:
    """True only for the configured password; with none configured, never."""
    expected = os.getenv("ADMIN_PASSWORD")
    if not expected or not attempt:
        return False
    return hmac.compare_digest(attempt.encode("utf-8"), expected.encode("utf-8"))
