"""Sample inputs and expected steps for merge-sort algorithm tests."""

from backend.domains.constants import SortingStatus
from backend.domains.sorting import MergeSortStepValueObject

INPUT_DATA_SYNC_TEST: list[int] = [45, -2, 5, 3, 0, 1, -1, -1, 2]
"""Fixed list for the merge-sort golden step sequence."""

TWO_ELEMENT_ARRAY: list[int] = [2, 1]
"""Minimal non-trivial merge case."""

ALREADY_SORTED_ARRAY: list[int] = [1, 2, 3, 4, 5]
"""Already sorted input for tree-shape coverage."""

MERGE_LEFT_RIGHT_CASES: tuple[tuple[list[int], list[int], list[int]], ...] = (
    ([], [], []),
    ([1, 3, 5], [], [1, 3, 5]),
    ([], [2, 4, 6], [2, 4, 6]),
    ([1], [0], [0, 1]),
    ([1, 3, 5], [2, 4, 6], [1, 2, 3, 4, 5, 6]),
    ([1, 2, 3], [4, 5, 6], [1, 2, 3, 4, 5, 6]),
    ([4, 5, 6], [1, 2, 3], [1, 2, 3, 4, 5, 6]),
    ([-2, -1, 0], [-1, 1, 2], [-2, -1, -1, 0, 1, 2]),
    ([1, 1, 2], [1, 2, 2], [1, 1, 1, 2, 2, 2]),
)
"""``(left_part, right_part, expected_merged)`` triples for ``_merge_left_right``."""

EXPECTED_DATA_SYNC_TEST: list[MergeSortStepValueObject] = [
    MergeSortStepValueObject(
        depth=2,
        side="left",
        before=([45], [-2]),
        result=(-2, 45),
        status=SortingStatus.SORTING,
    ),
    MergeSortStepValueObject(
        depth=2,
        side="right",
        before=([5], [3]),
        result=(3, 5),
        status=SortingStatus.SORTING,
    ),
    MergeSortStepValueObject(
        depth=1,
        side="left",
        before=([-2, 45], [3, 5]),
        result=(-2, 3, 5, 45),
        status=SortingStatus.SORTING,
    ),
    MergeSortStepValueObject(
        depth=2,
        side="left",
        before=([0], [1]),
        result=(0, 1),
        status=SortingStatus.SORTING,
    ),
    MergeSortStepValueObject(
        depth=3,
        side="right",
        before=([-1], [2]),
        result=(-1, 2),
        status=SortingStatus.SORTING,
    ),
    MergeSortStepValueObject(
        depth=2,
        side="right",
        before=([-1], [-1, 2]),
        result=(-1, -1, 2),
        status=SortingStatus.SORTING,
    ),
    MergeSortStepValueObject(
        depth=1,
        side="right",
        before=([0, 1], [-1, -1, 2]),
        result=(-1, -1, 0, 1, 2),
        status=SortingStatus.SORTING,
    ),
    MergeSortStepValueObject(
        depth=0,
        side="root",
        before=([-2, 3, 5, 45], [-1, -1, 0, 1, 2]),
        result=(-2, -1, -1, 0, 1, 2, 3, 5, 45),
        status=SortingStatus.READY,
    ),
]
"""Exact steps expected for ``INPUT_DATA_SYNC_TEST``."""
