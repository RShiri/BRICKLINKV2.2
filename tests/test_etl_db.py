import os
import sys

import pytest

psycopg2 = pytest.importorskip("psycopg2")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from etl import db


def fail_with(monkeypatch, message):
    def connect(_url):
        raise psycopg2.OperationalError(message)
    monkeypatch.setenv("DATABASE_URL", "postgresql://example")
    monkeypatch.setattr(db.psycopg2, "connect", connect)


def test_a_paused_project_is_named_as_such(monkeypatch):
    fail_with(monkeypatch, "FATAL:  (ENOTFOUND) tenant/user postgres.abc not found")
    with pytest.raises(SystemExit, match="paused or deleted"):
        with db.connect():
            pass


def test_other_connection_errors_pass_through(monkeypatch):
    fail_with(monkeypatch, "password authentication failed")
    with pytest.raises(psycopg2.OperationalError):
        with db.connect():
            pass
