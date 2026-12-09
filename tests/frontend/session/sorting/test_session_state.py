"""Unit tests for ``get_sorting_page_state``."""
from backend.domains.base import BaseAlgorithmLogDTO
from frontend.domains.session import SortingPageStateDomain
from frontend.session.constants import PageName
from frontend.session.sorting import session_state as state


class TestGetSortingPageState:
    """Lazy-init and reuse of per-page sorting state."""

    def test_creates_default_domain_when_missing(
        self,
        fake_session_state: dict[str, object],
    ) -> None:
        """Missing key creates a fresh ``SortingPageStateDomain`` with defaults."""
        expected_state_page_object: SortingPageStateDomain = state.get_sorting_page_state(PageName.BUBBLE)
        expected_not_sorted_array: list[int] | None = expected_state_page_object.not_sorted_array
        expected_sorted_array: list[int] | None = expected_state_page_object.sorted_array
        expected_process_data: BaseAlgorithmLogDTO | None = expected_state_page_object.process_data
        session_state_page_object: object = fake_session_state[PageName.BUBBLE]


        assert isinstance(expected_state_page_object, SortingPageStateDomain)
        assert expected_not_sorted_array is None
        assert expected_sorted_array is None
        assert expected_process_data is None
        assert session_state_page_object is expected_state_page_object

    def test_returns_same_instance_on_second_call(
        self,
        fake_session_state: dict[str, object],
    ) -> None:
        """Second call with the same page key returns the identical object."""
        first_page_state: SortingPageStateDomain = state.get_sorting_page_state(PageName.INSERTION)
        second_page_state: SortingPageStateDomain = state.get_sorting_page_state(PageName.INSERTION)
        state_keys_count: int = len(fake_session_state)
        expected_keys_count: int = 1

        assert first_page_state is second_page_state
        assert state_keys_count == expected_keys_count

    def test_mutations_persist_across_calls(
        self,
        fake_session_state: dict[str, object],
    ) -> None:
        """Mutations on the domain survive a subsequent ``get_sorting_page_state``."""
        page_state: SortingPageStateDomain = state.get_sorting_page_state(PageName.QUICK)
        expected_array: list[int] = [3, 1, 2]
        page_state.not_sorted_array = expected_array

        reloaded_state: SortingPageStateDomain = state.get_sorting_page_state(PageName.QUICK)
        reloaded_not_sorted_array: list[int] = reloaded_state.not_sorted_array

        assert reloaded_not_sorted_array == expected_array

    def test_different_page_keys_are_isolated(
        self,
        fake_session_state: dict[str, object],
    ) -> None:
        """Distinct ``PageName`` keys do not share the same domain instance."""
        bubble_page_state: SortingPageStateDomain = state.get_sorting_page_state(PageName.BUBBLE)
        merge_page_state: SortingPageStateDomain = state.get_sorting_page_state(PageName.MERGE)
        bubble_page_state.not_sorted_array = [1]
        merge_not_sorted_array: list[int] = merge_page_state.not_sorted_array
        expected_keys: set[str] = {PageName.BUBBLE, PageName.MERGE}
        keys: set[str] = set(fake_session_state)

        assert bubble_page_state is not merge_page_state
        assert merge_not_sorted_array is None
        assert keys == expected_keys
