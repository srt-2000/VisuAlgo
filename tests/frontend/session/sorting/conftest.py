"""Fixtures for sorting session-state unit tests."""

import pytest

from frontend.session.sorting import session_state


@pytest.fixture
def fake_session_state(monkeypatch: pytest.MonkeyPatch) -> dict[str, object]:
    """Replace ``st.session_state`` with an isolated dict for one test."""
    state: dict[str, object] = {}
    monkeypatch.setattr(session_state.st, "session_state", state)

    return state
