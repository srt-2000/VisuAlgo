"""Domain types for sorting step visualization."""

from dataclasses import dataclass, field

from backend.domains.base import BaseRecursionSortAlgorithmLogDTO, BaseRecursionSortStepValueObject


@dataclass(frozen=True, slots=True)
class QuickSortStepValueObject(BaseRecursionSortStepValueObject):
    """One frozen photo of a quick-sort partition step.

    Attributes:
        pivot: Pivot value chosen for this partition.
        before: Subarray as it looked before this partition.
        result: Partition buckets as ``(left, middle, right)`` after the rearrange.
    """

    pivot: int
    before: tuple[int, ...]
    result: tuple[list[int], ...]


@dataclass(frozen=True, slots=True)
class MergeSortStepValueObject(BaseRecursionSortStepValueObject):
    """One frozen photo of a merge-sort merge step.

    Attributes:
        before: Halves as ``(left, right)`` right before they are merged.
        result: Sorted values after the merge.
    """

    before: tuple[list[int], ...]
    result: tuple[int, ...]


@dataclass
class QuickSortAlgorithmLogDTO(BaseRecursionSortAlgorithmLogDTO):
    """Column-oriented log of one quick-sort run.

    Each list grows by one item every time the sorter yields a step.

    Attributes:
        pivot: Pivot value used on that step.
        before: Subarray as it looked before the partition.
        result: Partition buckets ``(left, middle, right)`` after the rearrange.
    """

    pivot: list[int] = field(default_factory=list)
    before: list[tuple[int, ...]] = field(default_factory=list)
    result: list[tuple[list[int], ...]] = field(default_factory=list)


@dataclass
class MergeSortAlgorithmLogDTO(BaseRecursionSortAlgorithmLogDTO):
    """Column-oriented log of one merge-sort run.

    Each list grows by one item every time the sorter yields a step.

    Attributes:
        before: Halves as ``(left, right)`` right before each merge.
        result: Sorted values after each merge.
    """

    before: list[tuple[list[int], ...]] = field(default_factory=list)
    result: list[tuple[int, ...]] = field(default_factory=list)
