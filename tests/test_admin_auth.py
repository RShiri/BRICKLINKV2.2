import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from admin_auth import admin_password_configured, check_admin_password


def test_no_password_configured_lets_nobody_in(monkeypatch):
    for value in (None, ""):
        if value is None:
            monkeypatch.delenv("ADMIN_PASSWORD", raising=False)
        else:
            monkeypatch.setenv("ADMIN_PASSWORD", value)
        assert not admin_password_configured()
        assert not check_admin_password("")
        assert not check_admin_password("7399")  # the old public default


def test_only_the_configured_password_works(monkeypatch):
    monkeypatch.setenv("ADMIN_PASSWORD", "סוד-ארוך")
    assert admin_password_configured()
    assert check_admin_password("סוד-ארוך")
    assert not check_admin_password("wrong")
    assert not check_admin_password("")
