"""UI labels and widget defaults for the sorting pages."""

from enum import IntEnum, StrEnum


class Header(StrEnum):
    """Page header text and divider color."""

    INSERTION_SORT = "INSERTION SORT"
    BUBBLE_SORT = "BUBBLE SORT"
    SELECTION_SORT = "SELECTION SORT"
    QUICK_SORT = "QUICK SORT"
    MERGE_SORT = "MERGE SORT"
    INSERTION_SORT_HEADER_DIVIDER = "yellow"
    BUBBLE_SORT_HEADER_DIVIDER = "violet"
    SELECTION_SORT_HEADER_DIVIDER = "orange"
    QUICK_SORT_HEADER_DIVIDER = "blue"
    MERGE_SORT_HEADER_DIVIDER = "gray"


class Columns(IntEnum):
    """How many Streamlit columns each layout row uses."""

    RANDOM_LIST_DATA_COLUMNS_QUANTITY = 2
    LIST_RENDER_COLUMNS_QUANTITY = 2


class NumberInputStr(StrEnum):
    """Labels and placeholder for random-list number inputs."""

    LABEL_LENGTH = "length"
    LABEL_MIN_VALUE = "minimum value"
    LABEL_MAX_VALUE = "maximum value"
    PLACEHOLDER_ENTER_NUMBER = "Enter a number"


class LeftColumnNumberInputInt(IntEnum):
    """Limits for the list-length input (left column)."""

    MIN = 0
    MAX = 50
    RENDER = 3
    STEP = 1


class RightColumnSliderInt(IntEnum):
    """Limits for the random-value range slider (right column)."""

    MIN = -100
    MAX = 100
    MIN_RENDER = -80
    MAX_RENDER = 80
    STEP = 1


class RightColumnSliderStr(StrEnum):
    """Label and session key for the random-value range slider."""

    LABEL = "values range"
    KEY = "val_range"


class Button(StrEnum):
    """Labels for the buttons that create a list and then sort it."""

    LABEL_SORT_IT = "SORT IT"
    LABEL_CREATE = "CREATE"
