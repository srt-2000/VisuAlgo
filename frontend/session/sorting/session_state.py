"""Helpers that read/write sorting page state in Streamlit session."""

from typing import cast

import streamlit as st

from frontend.domains.session import SortingPageStateDTO


def get_sorting_page_state(page_name: str) -> SortingPageStateDTO:
    """Return the sorting state for one page, creating it on first use.

    Args:
        page_name: Session key from ``PageName`` (for example ``"bubble"``).

    Returns:
        The ``SortingPageStateDTO`` stored under that key.
    """
    if page_name not in st.session_state:
        st.session_state[page_name] = SortingPageStateDTO()

    return cast(SortingPageStateDTO, st.session_state[page_name])
