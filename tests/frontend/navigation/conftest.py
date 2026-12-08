import pytest
import streamlit
from streamlit.navigation.page import StreamlitPage

from frontend.navigation.pages_containers import BasePagesContainer


class EmptyPages(BasePagesContainer):
    """Empty page container with no pages loaded."""


class SinglePage(BasePagesContainer):
    """Single page container with one page loaded."""

    one_page: StreamlitPage = streamlit.Page(
        page="one_page.py",
        title="Page One",
    )


class MultiPage(BasePagesContainer):
    """Multipage container with pages loaded."""

    one_page: StreamlitPage = streamlit.Page(
        page="one_page.py",
        title="Page One",
    )
    two_page: StreamlitPage = streamlit.Page(
        page="two_page.py",
        title="Page Two",
    )
    three_page: StreamlitPage = streamlit.Page(
        page="three_page.py",
        title="Page Three",
    )


class MixedAttrs(BasePagesContainer):
    """Mix of pages, callables and plain attributes."""

    page: StreamlitPage = streamlit.Page(page="page.py", title="Page")
    label: str = "not-a-page"
    count: int = 42

    @staticmethod
    def helper() -> str:
        """Callable that must be ignored by ``get_pages``."""
        return "ignored"


class ParentWithPage(BasePagesContainer):
    """Parent that declares a page (must NOT leak into child ``__dict__``)."""

    parent_page: StreamlitPage = streamlit.Page(page="parent.py", title="Parent")


class ChildWithoutOwnPages(ParentWithPage):
    """Child with no own page attrs — exposes ``__dict__``-only behavior."""


class ChildWithOwnPage(ParentWithPage):
    """Child that adds its own page on top of parent."""

    child_page: StreamlitPage = streamlit.Page(page="child.py", title="Child")


@pytest.fixture
def empty_pages() -> type[EmptyPages]:
    """Return empty container class."""
    return EmptyPages


@pytest.fixture
def single_page() -> type[SinglePage]:
    """Return single-page container class."""
    return SinglePage


@pytest.fixture
def multi_pages() -> type[MultiPage]:
    """Return multipage container class."""
    return MultiPage


@pytest.fixture
def mixed_attrs_pages() -> type[MixedAttrs]:
    """Return container with mixed attribute kinds."""
    return MixedAttrs


@pytest.fixture
def child_without_own_pages() -> type[ChildWithoutOwnPages]:
    """Return child that inherits page but declares none."""
    return ChildWithoutOwnPages


@pytest.fixture
def child_with_own_page() -> type[ChildWithOwnPage]:
    """Return child that declares its own page."""
    return ChildWithOwnPage
