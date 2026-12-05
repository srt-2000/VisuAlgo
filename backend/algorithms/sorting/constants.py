"""Labels for recursion-tree branches in divide-and-conquer sorts."""

from enum import StrEnum


class RecursionTreeSide(StrEnum):
    """Where the current call sits in the recursion tree.

    ``ROOT`` is the first call. ``LEFT`` / ``RIGHT`` mark the
    left and right recursive branches (halves or partitions).
    """

    ROOT = "root"
    LEFT = "left"
    RIGHT = "right"
