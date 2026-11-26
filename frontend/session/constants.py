"""Session-state keys for sorting pages."""

from enum import StrEnum


class PageName(StrEnum):
    """Keys used in ``st.session_state`` for each sorting page."""

    INSERTION = "insertion"
    BUBBLE = "bubble"
    SELECTION = "selection"
    QUICK = "quick"
    MERGE = "merge"
