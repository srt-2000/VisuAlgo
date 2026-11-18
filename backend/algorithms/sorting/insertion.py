"""Insertion sort algorithm with step-by-step snapshots."""

from collections.abc import Iterator

from backend.domains.base import BaseSortStepValueObject
from backend.domains.constants import SortingStatus
from backend.utils.sorting import get_current_sort_status_from_iter_position


class InsertionSorter:
    """Sort a list copy by insertion sort and expose step snapshots."""

    @staticmethod
    def iter_steps(array: list[int] | None) -> Iterator[BaseSortStepValueObject]:
        """Yield one snapshot after each value is placed.

        The sort works on a copy, so the caller's list stays unchanged.
        An empty list, or ``None``, yields one ready snapshot and stops.

        Args:
            array: List of ints to sort. ``None`` is treated as empty.

        Yields:
            One snapshot per index, after that value has been inserted.
        """

        if not array:
            yield BaseSortStepValueObject(
                index=0,
                value=0,
                before=(),
                result=(),
                status=SortingStatus.READY,
            )
            return

        array_copy: list[int] = array.copy()

        for current_index in range(0, len(array_copy)):
            current_value: int = array_copy[current_index]
            check_index: int = current_index - 1
            before_state: list[int] = array_copy.copy()

            while check_index >= 0 and array_copy[check_index] > current_value:
                array_copy[check_index + 1] = array_copy[check_index]
                check_index -= 1

            array_copy[check_index + 1] = current_value
            current_status: str = get_current_sort_status_from_iter_position(
                iter_position=current_index,
                max_pass_index=len(array_copy) - 1,
            )

            yield BaseSortStepValueObject(
                index=current_index,
                value=current_value,
                before=tuple(before_state),
                result=tuple(array_copy),
                status=current_status,
            )
