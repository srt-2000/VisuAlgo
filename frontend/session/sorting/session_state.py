"""Helpers that read/write sorting page state in Streamlit session."""

from typing import cast

import streamlit as st

from frontend.domains.session import SortingPageStateDomain


def get_sorting_page_state(page_name: str) -> SortingPageStateDomain:
    """Return the sorting state for one page, creating it on first use.

    Args:
        page_name: Session key from ``PageName`` (for example ``"bubble"``).

    Returns:
        The ``SortingPageStateDomain`` stored under that key.
    """
    if page_name not in st.session_state:
        st.session_state[page_name] = SortingPageStateDomain()

    return cast(SortingPageStateDomain, st.session_state[page_name])
