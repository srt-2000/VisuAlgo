"""Unit tests for sorting utility helpers."""

import pytest

from backend.utils.sorting import (
    get_current_sort_status_from_array_len,
    get_current_sort_status_from_iter_position,
    get_not_sorted_random_list,
)
from tests.backend.utils.cases import (
    INDEXES_AND_STATUS_RESULTS,
    LENGTHS_AND_STATUS_RESULTS,
    RANDOM_NOT_ZERO_LIST_LIMITS,
    RANDOM_ZERO_ELEMENTS_LIST,
)


class TestGetNotSortedRandomList:
    """Check length and value bounds of random list builder."""

    @pytest.mark.parametrize("test_limits", RANDOM_NOT_ZERO_LIST_LIMITS)
    def test_with_not_zero_limits(
        self,
        test_limits: tuple[int, int, int],
    ) -> None:
        """Non-zero length: size and min/max bounds must match the limits."""
        length_limit, min_value, max_value = test_limits
        random_list: list[int] = get_not_sorted_random_list(*test_limits)

        assert len(random_list) == length_limit
        assert min(random_list) >= min_value
        assert max(random_list) <= max_value

    @pytest.mark.parametrize("test_limits", RANDOM_ZERO_ELEMENTS_LIST)
    def test_with_zero_elements_quantity(
        self,
        test_limits: tuple[int, int, int],
        empty_list: list[int],
    ) -> None:
        """Zero length must return an empty list."""
        random_list: list[int] = get_not_sorted_random_list(*test_limits)

        assert len(random_list) == 0
        assert random_list == empty_list


class TestGetCurrentSortingStatusFromIterPosition:
    """Check the ready-versus-sorting rule for a step index."""

    @pytest.mark.parametrize("test_invariants", INDEXES_AND_STATUS_RESULTS)
    def test_all_invariants(self, test_invariants: tuple[int, int, str]) -> None:
        """The last index is ``ready``; every earlier index is still ``sorting``."""
        iter_position, array_last_index, expected_status = test_invariants
        status: str = get_current_sort_status_from_iter_position(
            iter_position=iter_position, max_pass_index=array_last_index
        )

        assert status == expected_status
        assert isinstance(status, str)


class TestGetCurrentSortingStatusFromArrayLen:
    """Check the ready-versus-sorting rule for result vs array length."""

    @pytest.mark.parametrize("test_invariants", LENGTHS_AND_STATUS_RESULTS)
    def test_all_invariants(self, test_invariants: tuple[int, int, str]) -> None:
        """Equal lengths give ``ready``; shorter result stays ``sorting``; negatives raise."""
        result_array_len, original_array_len, expected_status = test_invariants

        if result_array_len >= 0 and original_array_len >= 0:
            status: str = get_current_sort_status_from_array_len(
                result_len=result_array_len, array_len=original_array_len
            )

            assert status == expected_status
            assert isinstance(status, str)
        else:
            with pytest.raises(ValueError):
                get_current_sort_status_from_array_len(result_len=result_array_len, array_len=original_array_len)
