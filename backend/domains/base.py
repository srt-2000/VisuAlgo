"""Shared base for algorithm logs stored as one list per column."""

import copy
from dataclasses import MISSING, dataclass, field, fields


@dataclass
class BaseAlgorithmLogDTO:
    """Log that stores every step as the next item in parallel lists.

    Subclasses add the columns they need. Call ``clear()`` before a
    new run so old steps do not stay in those lists.
    """

    def clear(self) -> None:
        """Reset every field to its declared default.

        A plain default is copied back. A ``default_factory`` field
        (usually a list) becomes a fresh empty list. A field with
        no default becomes ``None``.
        """
        subclass_fields = fields(self)

        for sub_field in subclass_fields:
            if sub_field.default is not MISSING:
                setattr(self, sub_field.name, copy.deepcopy(sub_field.default))
            elif sub_field.default_factory is not MISSING:
                setattr(self, sub_field.name, sub_field.default_factory())
            else:
                setattr(self, sub_field.name, None)


@dataclass(frozen=True, slots=True)
class BaseSortStepValueObject:
    """One frozen photo of a simple sort step.

    Attributes:
        index: Where we are looking right now.
        value: The number we are placing.
        before: How the list looked right before this move.
        result: How the whole list looks at this moment.
        status: Whether we are still sorting or already finished.
    """

    index: int
    value: int
    before: tuple[int, ...]
    result: tuple[int, ...]
    status: str


@dataclass(frozen=True, slots=True)
class BaseRecursionSortStepValueObject:
    """One frozen photo of a recursive sort step.

    Attributes:
        depth: Current recursion depth (``0`` at the root call).
        side: Recursion-tree branch: ``root``, ``left``, or ``right``.
        status: ``sorting`` while work remains, ``ready`` when the root finishes.
    """

    depth: int
    side: str
    status: str


@dataclass
class BaseSortAlgorithmLogDTO(BaseAlgorithmLogDTO):
    """Column-oriented log of one sort run.

    Each list grows by one item every time the sorter yields a step.

    Attributes:
        index: Cursor index at each step.
        value: Value touched on that step.
        before: How the list looked before this move.
        result: How the list looks after this move.
        status: ``sorting`` while work remains, ``ready`` on the last step.
    """

    index: list[int] = field(default_factory=list)
    value: list[int] = field(default_factory=list)
    before: list[tuple[int, ...]] = field(default_factory=list)
    result: list[tuple[int, ...]] = field(default_factory=list)
    status: list[str] = field(default_factory=list)


@dataclass
class BaseRecursionSortAlgorithmLogDTO(BaseAlgorithmLogDTO):
    """Column-oriented log of one recursive sort run.

    Each list grows by one item every time the sorter yields a step.

    Attributes:
        depth: Recursion depth at each step.
        side: Recursion-tree branch at each step (``root``, ``left``, or ``right``).
        status: ``sorting`` while work remains, ``ready`` on the last root step.
    """

    depth: list[int] = field(default_factory=list)
    side: list[str] = field(default_factory=list)
    status: list[str] = field(default_factory=list)
