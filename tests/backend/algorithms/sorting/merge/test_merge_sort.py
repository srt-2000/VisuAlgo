"""Unit tests for ``MergeSorter._merge_left_right`` and ``MergeSorter.iter_steps``."""

from collections.abc import Generator

import pytest

from backend.algorithms.sorting.constants import RecursionTreeSide
from backend.algorithms.sorting.merge import MergeSorter
from backend.domains.constants import SortingStatus
from backend.domains.sorting import MergeSortStepValueObject
from tests.backend.algorithms.sorting.merge.cases import (
    ALREADY_SORTED_ARRAY,
    EXPECTED_DATA_SYNC_TEST,
    INPUT_DATA_SYNC_TEST,
    MERGE_LEFT_RIGHT_CASES,
    TWO_ELEMENT_ARRAY,
)


class TestMergeLeftRight:
    """Check that two sorted halves merge into one sorted list."""

    @pytest.mark.parametrize(
        ("left_part", "right_part", "expected_merged"),
        MERGE_LEFT_RIGHT_CASES,
    )
    def test_merge_left_right_cases(
        self,
        merge_sorter: MergeSorter,
        left_part: list[int],
        right_part: list[int],
        expected_merged: list[int],
    ) -> None:
        """Merged output must match the expected sorted combination."""
        left_copy: list[int] = left_part.copy()
        right_copy: list[int] = right_part.copy()

        result: list[int] = merge_sorter._merge_left_right(left_part, right_part)

        assert left_part == left_copy
        assert right_part == right_copy
        assert result == expected_merged
        assert result == sorted(left_copy + right_copy)

    def test_merge_left_right_does_not_reuse_input_lists(
        self,
        merge_sorter: MergeSorter,
    ) -> None:
        """Returned list must be a new object, not an alias of an input half."""
        left_part: list[int] = [1, 4]
        right_part: list[int] = [2, 3]
        expected_result: list[int] = [1, 2, 3, 4]

        result: list[int] = merge_sorter._merge_left_right(left_part, right_part)

        assert result == expected_result
        assert result is not left_part
        assert result is not right_part


class TesttIterSteps:
    """Check step rules and one known golden sequence for merge sort."""

    def _flatten_before(self, before: tuple[list[int], ...]) -> list[int]:
        """Flatten left/right (or singleton) ``before`` buckets into one list.

        Args:
            before: Partition buckets from a merge-sort step.

        Returns:
            Values in left-to-right bucket order.
        """
        return [element for part in before for element in part]

    def _drain_steps(
        self,
        generator: Generator[MergeSortStepValueObject, None, list[int]],
    ) -> tuple[list[MergeSortStepValueObject], list[int]]:
        """Collect yielded steps and the generator return value.

        Args:
            generator: ``MergeSorter.iter_steps`` generator.

        Returns:
            Yielded snapshots and the final sorted list from ``return``.
        """
        steps: list[MergeSortStepValueObject] = []
        try:
            while True:
                steps.append(next(generator))
        except StopIteration as stop:
            sorted_array: list[int] = stop.value if stop.value is not None else []
            return steps, sorted_array

    def test_iter_steps_not_empty_invariants(
        self,
        merge_sorter: MergeSorter,
        not_sorted_array_with_two_and_more_elements: list[int],
    ) -> None:
        """Merge steps must keep a permutation and finish fully sorted."""
        array: list[int] = not_sorted_array_with_two_and_more_elements
        array_copy: list[int] = array.copy()
        expected_sorted_array: list[int] = sorted(array)
        steps: list[MergeSortStepValueObject] = list(merge_sorter.iter_steps(array))
        steps_quantity: int = len(steps)

        assert array == array_copy
        assert steps_quantity > 0
        assert steps != []
        assert steps[-1].side == RecursionTreeSide.ROOT
        assert steps[-1].depth == 0
        assert steps[-1].status == SortingStatus.READY
        assert all(step.status == SortingStatus.SORTING for step in steps[:-1])

        for step in steps:
            flat_before: list[int] = self._flatten_before(step.before)
            result_list: list[int] = list(step.result)

            assert step.side in {
                RecursionTreeSide.ROOT,
                RecursionTreeSide.LEFT,
                RecursionTreeSide.RIGHT,
            }
            assert step.depth >= 0
            assert (step.side == RecursionTreeSide.ROOT) == (step.depth == 0)
            assert len(step.before) == 2
            assert sorted(flat_before) == sorted(result_list)
            assert result_list == sorted(result_list)
            assert result_list == merge_sorter._merge_left_right(
                step.before[0],
                step.before[1],
            )
            if len(result_list) == len(array_copy):
                assert step.status == SortingStatus.READY
            else:
                assert step.status == SortingStatus.SORTING

        assert list(steps[-1].result) == expected_sorted_array

    def test_iter_steps_two_elements(
        self,
        merge_sorter: MergeSorter,
    ) -> None:
        """A two-element list yields one ready merge of the two singletons."""
        array: list[int] = TWO_ELEMENT_ARRAY.copy()
        array_copy: list[int] = array.copy()
        steps: list[MergeSortStepValueObject] = list(merge_sorter.iter_steps(array))

        assert array == array_copy
        assert len(steps) == 1
        assert steps[0].depth == 0
        assert steps[0].side == RecursionTreeSide.ROOT
        assert steps[0].before == ([2], [1])
        assert steps[0].result == (1, 2)
        assert steps[0].status == SortingStatus.READY

    def test_iter_steps_already_sorted(
        self,
        merge_sorter: MergeSorter,
    ) -> None:
        """An already sorted list still yields merges and a ready root result."""
        array: list[int] = ALREADY_SORTED_ARRAY.copy()
        steps: list[MergeSortStepValueObject] = list(merge_sorter.iter_steps(array))

        assert steps
        assert steps[-1].status == SortingStatus.READY
        assert steps[-1].side == RecursionTreeSide.ROOT
        assert list(steps[-1].result) == ALREADY_SORTED_ARRAY

    def test_iter_steps_one_element(
        self,
        merge_sorter: MergeSorter,
        one_element_array: list[int],
    ) -> None:
        """A single-element list yields one ready snapshot and stays unchanged."""
        array_copy: list[int] = one_element_array.copy()
        sorting_steps: list[MergeSortStepValueObject] = list(
            merge_sorter.iter_steps(one_element_array),
        )
        only_step: MergeSortStepValueObject = sorting_steps[0]

        assert one_element_array == array_copy
        assert len(sorting_steps) == 1
        assert only_step.depth == 0
        assert only_step.side == RecursionTreeSide.ROOT
        assert only_step.before == (array_copy,)
        assert only_step.result == (array_copy[0],)
        assert only_step.status == SortingStatus.READY

    def test_merge_sort_empty_invariant(
        self,
        merge_sorter: MergeSorter,
        empty_list: list[int],
    ) -> None:
        """An empty list yields one ready snapshot and does not invent numbers."""
        sorting_steps: list[MergeSortStepValueObject] = list(merge_sorter.iter_steps(empty_list))
        step: MergeSortStepValueObject = sorting_steps[0]

        assert len(sorting_steps) == 1
        assert step.depth == 0
        assert step.side == RecursionTreeSide.ROOT
        assert step.before == ([],)
        assert step.result == ()
        assert step.status == SortingStatus.READY

    def test_iter_steps_none_like_empty(
        self,
        merge_sorter: MergeSorter,
    ) -> None:
        """``None`` is treated as an empty root input."""
        sorting_steps: list[MergeSortStepValueObject] = list(merge_sorter.iter_steps(None))
        step: MergeSortStepValueObject = sorting_steps[0]

        assert len(sorting_steps) == 1
        assert step.status == SortingStatus.READY
        assert step.before == ([],)
        assert step.result == ()

    def test_iter_steps_return_value(
        self,
        merge_sorter: MergeSorter,
    ) -> None:
        """Generator return value is the fully sorted list."""
        array: list[int] = [3, 1, 2]
        steps, returned = self._drain_steps(merge_sorter.iter_steps(array))

        assert steps
        assert steps[-1].status == SortingStatus.READY
        assert returned == [1, 2, 3]
        assert returned == list(steps[-1].result)

    def test_data_sync(
        self,
        merge_sorter: MergeSorter,
    ) -> None:
        """Steps for a fixed case must match the golden expected list."""
        array: list[int] = INPUT_DATA_SYNC_TEST
        expected_sorted_array: list[int] = sorted(array)
        expected_steps: list[MergeSortStepValueObject] = EXPECTED_DATA_SYNC_TEST
        steps_container: list[MergeSortStepValueObject] = list(merge_sorter.iter_steps(array))
        result_array_after_sort: list[int] = list(steps_container[-1].result)

        assert steps_container == expected_steps
        assert result_array_after_sort == expected_sorted_array
