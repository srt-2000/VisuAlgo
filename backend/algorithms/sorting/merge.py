"""Merge sort algorithm with step-by-step merge snapshots."""

from collections.abc import Generator

from backend.algorithms.sorting.constants import RecursionTreeSide
from backend.domains.constants import SortingStatus
from backend.domains.sorting import MergeSortStepValueObject
from backend.utils.sorting import get_current_sort_status_from_array_len


class MergeSorter:
    """Sort a list copy by merge sort and expose merge step snapshots."""

    @staticmethod
    def _merge_left_right(
        left_part: list[int],
        right_part: list[int],
    ) -> list[int]:
        """Merge two sorted halves into one sorted list.

        Args:
            left_part: Sorted left half.
            right_part: Sorted right half.

        Returns:
            New sorted list combining both halves.
        """
        result: list[int] = []
        left_index: int = 0
        right_index: int = 0
        left_len: int = len(left_part)
        right_len: int = len(right_part)

        while left_index < left_len and right_index < right_len:
            current_left_element: int = left_part[left_index]
            current_right_element: int = right_part[right_index]

            if current_left_element <= current_right_element:
                result.append(current_left_element)
                left_index += 1
            else:
                result.append(current_right_element)
                right_index += 1

        result.extend(left_part[left_index:])
        result.extend(right_part[right_index:])
        return result

    def iter_steps(
        self,
        array: list[int] | None,
        part_name: str = RecursionTreeSide.ROOT,
        recursion_depth: int = 0,
        original_array_len: int | None = None,
    ) -> Generator[MergeSortStepValueObject, None, list[int]]:
        """Yield one snapshot after each merge, plus a final ready step.

        Works on a copy. Nested singleton / empty leaves return silently
        (no yield). Only the root emits READY for empty / singleton input,
        and after the final merge of the full array.

        Args:
            array: List of ints to sort. ``None`` is treated as empty.
            part_name: Branch label: ``root``, ``left``, or ``right``.
            recursion_depth: Depth of the current recursive call (``0`` at root).
            original_array_len: Length of the original root array (for READY status).

        Yields:
            One merge snapshot per internal node, plus root READY when done.

        Returns:
            The fully sorted list for this call's subarray.
        """
        if not array:
            if recursion_depth == 0:
                yield MergeSortStepValueObject(
                    depth=0,
                    side=part_name,
                    before=([],),
                    result=(),
                    status=SortingStatus.READY,
                )
            return []

        array_copy: list[int] = array.copy()
        current_len: int = len(array_copy)

        if original_array_len is None:
            original_array_len = current_len

        if current_len == 1:
            if recursion_depth == 0:
                yield MergeSortStepValueObject(
                    depth=0,
                    side=part_name,
                    before=(array_copy,),
                    result=(array_copy[0],),
                    status=SortingStatus.READY,
                )
            return array_copy

        middle: int = current_len // 2
        next_depth: int = recursion_depth + 1

        left_part: list[int] = yield from self.iter_steps(
            array=array_copy[:middle],
            part_name=RecursionTreeSide.LEFT,
            recursion_depth=next_depth,
            original_array_len=original_array_len,
        )
        right_part: list[int] = yield from self.iter_steps(
            array=array_copy[middle:],
            part_name=RecursionTreeSide.RIGHT,
            recursion_depth=next_depth,
            original_array_len=original_array_len,
        )
        result: list[int] = self._merge_left_right(
            left_part=left_part,
            right_part=right_part,
        )
        result_len: int = len(result)
        status: str = get_current_sort_status_from_array_len(result_len, original_array_len)

        yield MergeSortStepValueObject(
            depth=recursion_depth,
            side=part_name,
            before=(left_part, right_part),
            result=tuple(result),
            status=status,
        )
        return result
