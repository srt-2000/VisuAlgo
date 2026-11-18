"""Helpers for random demo lists and the sorting-vs-ready label."""

from collections.abc import Iterable
from random import randint

from loguru import logger

from backend.domains.constants import SortingStatus
from backend.utils.constants import Messages


def get_not_sorted_random_list(
    length_limit: int,
    min_value: int,
    max_value: int,
) -> list[int]:
    """Build a list of random ints (usually unsorted).

    Args:
        length_limit: How many numbers to put in the list.
        min_value: Smallest allowed random number.
        max_value: Biggest allowed random number.

    Returns:
        A new list with ``length_limit`` random ints in
        ``[min_value, max_value]``. Empty if ``length_limit`` is ``0``.
    """
    random_list: list[int] = []
    list_range: Iterable[int] = range(length_limit)

    for _ in list_range:
        random_element: int = randint(min_value, max_value)
        random_list.append(random_element)

    return random_list


def get_current_sort_status_from_iter_position(iter_position: int, max_pass_index: int) -> str:
    """Say whether this step is still sorting or already the last one.

    Args:
        iter_position: Index of the step we just finished.
        max_pass_index: Last pass index for this algorithm (may differ
            between bubble, insertion, and selection).

    Returns:
        ``ready`` when ``iter_position`` is the last pass, otherwise
        ``sorting``.
    """

    if iter_position == max_pass_index:
        current_status: str = SortingStatus.READY
    else:
        current_status = SortingStatus.SORTING

    return current_status


def get_current_sort_status_from_array_len(result_len: int, array_len: int) -> str:
    """Say whether this step is still sorting or already the last one.

    Used by merge sort: a merge that rebuilt the full array is ``ready``.

    Args:
        result_len: Length of the step result we just finished.
        array_len: Length of the original array we are sorting.

    Returns:
        ``ready`` when ``result_len`` equals ``array_len``, otherwise
        ``sorting``.

    Raises:
        ValueError: If ``result_len`` or ``array_len`` is negative.
    """

    if result_len < 0:
        logger.warning(Messages.LEN_LOWER_ZERO)
        raise ValueError(f"{Messages.LEN_LOWER_ZERO_RAISING_MESSAGE} {result_len}")
    if array_len < 0:
        logger.warning(Messages.LEN_LOWER_ZERO)
        raise ValueError(f"{Messages.LEN_LOWER_ZERO_RAISING_MESSAGE} {array_len}")

    if result_len == array_len:
        current_status: str = SortingStatus.READY
    else:
        current_status = SortingStatus.SORTING

    return current_status
