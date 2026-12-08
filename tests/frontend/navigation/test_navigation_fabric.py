"""Smoke tests for ``get_pages_container`` wiring."""

from streamlit.navigation.page import StreamlitPage, Page

from frontend.navigation.element_settings import LeftNavigationSubMenuNames
from frontend.navigation.navigation_fabric import get_pages_container


class TestGetPagesContainer:
    """Smoke-check sidebar section keys and page objects."""

    def test_has_expected_sections_with_streamlit_pages(self) -> None:
        """Real containers expose the three sidebar sections with ``StreamlitPage`` entries."""
        pages: dict[str, list[Page]] = get_pages_container()
        sections: set[str] = set(pages)
        expected_sections: set[str] = {
            LeftNavigationSubMenuNames.EMPTY,
            LeftNavigationSubMenuNames.SEARCHING,
            LeftNavigationSubMenuNames.SORTING,
        }

        assert sections == expected_sections

        for section in expected_sections:
            assert section in pages

        for section_pages in pages.values():
            for page in section_pages:
                assert isinstance(page, StreamlitPage)
