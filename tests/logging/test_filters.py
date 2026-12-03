"""Tests for logging filters."""

from cloudrl.logging.filters import redact_secrets
from cloudrl.logging.context import set_run_context, clear_run_context


def test_redact_secrets() -> None:
    event = {
        "msg": "Login attempt",
        "password": "supersecret",
        "api_key": "abc123",
        "user": "admin"
    }
    redacted = redact_secrets(None, "info", event)  # type: ignore
    
    assert redacted["password"] == "***"
    assert redacted["api_key"] == "***"
    assert redacted["user"] == "admin"


def test_add_context() -> None:
    from cloudrl.logging.filters import add_context
    clear_run_context()
    set_run_context(run_id="r1")
    
    event = {"msg": "test"}
    enriched = add_context(None, "info", event)  # type: ignore
    
    assert enriched["run_id"] == "r1"
    assert enriched["msg"] == "test"