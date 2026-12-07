"""Unit tests for ``BasePagesContainer.get_pages``."""

from __future__ import annotations

from streamlit.navigation.page import StreamlitPage

from tests.frontend.navigation.conftest import SinglePage, MultiPage, MixedAttrs, \
    ChildWithOwnPage, ChildWithoutOwnPages, ParentWithPage, EmptyPages


class TestBasePagesContainerGetPages:
    """Cover filtering and ``cls.__dict__``-only collection."""

    def test_empty_container_returns_empty_list(
        self,
        empty_pages: EmptyPages,
    ) -> None:
        """No page attrs → empty list."""
        expected_empty_pages: list[StreamlitPage] = []
        pages: list[StreamlitPage] = empty_pages.get_pages()

        assert pages == expected_empty_pages

    def test_single_page(
        self,
        single_page: SinglePage,
    ) -> None:
        """One page attr is returned as the only element."""
        pages: list[StreamlitPage] = single_page.get_pages()
        page: StreamlitPage = pages[0]
        pages_len: int = len(pages)
        expected_page: StreamlitPage = single_page.one_page
        expected_pages_len: int = 1

        assert pages_len == expected_pages_len
        assert isinstance(page, StreamlitPage)
        assert page is expected_page

    def test_multiple_pages_preserve_declaration_order(
        self,
        multi_pages: MultiPage,
    ) -> None:
        """Several pages keep class-body declaration order."""
        pages: list[StreamlitPage] = multi_pages.get_pages()
        expected_pages: list[StreamlitPage] = [
            multi_pages.one_page,
            multi_pages.two_page,
            multi_pages.three_page,
        ]

        assert pages == expected_pages

    def test_ignores_non_streamlit_page_and_callables(
        self,
        mixed_attrs_pages: MixedAttrs,
    ) -> None:
        """Only ``StreamlitPage`` non-callables survive the filter."""
        pages: list[StreamlitPage] = mixed_attrs_pages.get_pages()
        expected_pages: list[StreamlitPage] = [mixed_attrs_pages.page]
        not_expected_attr_label: str = mixed_attrs_pages.label
        not_expected_attr_count: int = mixed_attrs_pages.count

        assert pages == expected_pages
        assert not_expected_attr_label not in pages
        assert not_expected_attr_count not in pages

    def test_not_collect_inherited_parent_pages(
        self,
        child_without_own_pages: ChildWithoutOwnPages,
    ) -> None:
        """Inherited parent page is invisible via ``cls.__dict__``."""
        pages: list[StreamlitPage] = child_without_own_pages.get_pages()
        expected_pages: list[StreamlitPage] = []
        parent_pages: list[StreamlitPage] = ParentWithPage.get_pages()
        expected_parent_pages: list[StreamlitPage] = [ParentWithPage.parent_page]

        assert pages == expected_pages
        assert parent_pages == expected_parent_pages

    def test_child_collects_only_own_pages(
        self,
        child_with_own_page: ChildWithOwnPage,
    ) -> None:
        """Child returns only attrs declared on the child class."""
        pages: list[StreamlitPage] = child_with_own_page.get_pages()
        expected_pages: list[StreamlitPage] = [child_with_own_page.child_page]
        not_expected_parent_page: StreamlitPage = child_with_own_page.parent_page

        assert pages == expected_pages
        assert not_expected_parent_page not in pages

    def test_return_type_is_list_of_streamlit_page(
        self,
        multi_pages: MultiPage,
    ) -> None:
        """Return type contract: ``list[StreamlitPage]``."""
        pages: list[StreamlitPage] = multi_pages.get_pages()

        assert isinstance(pages, list)

        for page in pages:
            assert isinstance(page, StreamlitPage)
