"""Unit tests for ``InsertionSorter.iter_steps``."""

from backend.algorithms.sorting.insertion import InsertionSorter
from backend.domains.base import BaseSortStepValueObject
from backend.domains.constants import SortingStatus
from tests.backend.algorithms.sorting.insertion_sort.cases import (
    EXPECTED_DATA_SYNC_TEST,
    INPUT_DATA_SYNC_TEST,
)


class TestInsertionSortIterSteps:
    """Check step rules and one known golden sequence."""

    def test_iter_steps_two_and_more_elements_invariants(
        self,
        insertion_sorter: InsertionSorter,
        not_sorted_array_with_two_and_more_elements: list[int],
    ) -> None:
        """Each step must sort the current prefix and finish with a full sort."""
        array = not_sorted_array_with_two_and_more_elements
        sorting_steps: list[BaseSortStepValueObject] = list(insertion_sorter.iter_steps(array))
        sorted_array: list[int] = list(sorting_steps[-1].result)
        expected_array_len: int = len(array)
        expected_steps_quantity: int = expected_array_len
        expected_sorted_array: list[int] = sorted(array)

        steps_quantity: int = len(sorting_steps)
        assert steps_quantity == expected_steps_quantity

        for step in sorting_steps:
            assert 0 <= step.index < expected_array_len
            assert step.value == array[step.index]
            assert isinstance(step.result, tuple)
            assert len(step.result) == expected_array_len
            assert isinstance(step.before, tuple)
            assert len(step.before) == expected_array_len

            sorted_part_end_index: int = step.index + 1
            sorted_array_part_left: list[int] = list(step.result[:sorted_part_end_index])
            expected_sorted_part: list[int] = sorted(array[:sorted_part_end_index])
            assert sorted_array_part_left == expected_sorted_part

            if step.index == expected_steps_quantity - 1:
                expected_step_result: tuple[int, ...] = tuple(expected_sorted_array)
                assert step.status == SortingStatus.READY
                assert step.result == expected_step_result
            else:
                assert step.status == SortingStatus.SORTING

        assert sorted_array == expected_sorted_array

    def test_iter_steps_one_element(
        self,
        insertion_sorter: InsertionSorter,
        one_element_array: list[int],
    ) -> None:
        """A single-element list yields one ready snapshot and stays unchanged."""
        sorting_steps: list[BaseSortStepValueObject] = list(insertion_sorter.iter_steps(one_element_array))
        expected_array_len: int = 1
        expected_steps_quantity: int = 1
        expected_sorted_array: list[int] = sorted(one_element_array)
        only_step: BaseSortStepValueObject = sorting_steps[0]
        steps_quantity: int = len(sorting_steps)

        assert steps_quantity == expected_steps_quantity
        assert only_step.index == 0
        assert only_step.value == one_element_array[0]
        assert isinstance(only_step.result, tuple)
        assert len(only_step.result) == expected_array_len
        assert isinstance(only_step.before, tuple)
        assert len(only_step.before) == expected_array_len
        assert only_step.status == SortingStatus.READY
        assert only_step.result == tuple(expected_sorted_array)

    def test_insertion_sort_empty_invariant(
        self,
        insertion_sorter: InsertionSorter,
        empty_list: list[int],
    ) -> None:
        """An empty list yields one ready snapshot and does not invent numbers."""
        sorting_steps: list[BaseSortStepValueObject] = list(insertion_sorter.iter_steps(empty_list))
        expected_array_len: int = 0
        expected_steps_quantity: int = 1
        expected_sorted_array: list[int] = []

        steps_quantity: int = len(sorting_steps)
        assert steps_quantity == expected_steps_quantity

        step: BaseSortStepValueObject = sorting_steps[0]
        assert step.index == 0
        assert step.value == 0
        assert isinstance(step.result, tuple)
        assert len(step.result) == expected_array_len
        assert isinstance(step.before, tuple)
        assert len(step.before) == expected_array_len
        assert step.status == SortingStatus.READY
        assert empty_list == expected_sorted_array

    def test_data_sync(
        self,
        insertion_sorter: InsertionSorter,
    ) -> None:
        """Steps for a fixed case must match the golden expected list."""
        array: list[int] = INPUT_DATA_SYNC_TEST
        expected_sorted_array: list[int] = sorted(array)
        expected_steps: list[BaseSortStepValueObject] = EXPECTED_DATA_SYNC_TEST
        steps_container: list[BaseSortStepValueObject] = list(insertion_sorter.iter_steps(array))
        sorted_array: list[int] = list(steps_container[-1].result)

        assert steps_container == expected_steps
        assert sorted_array == expected_sorted_array
