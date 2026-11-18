"""Labels used when a step log becomes a pandas table."""

from enum import StrEnum
from typing import Literal


class DataFrameLiterals:
    """Pieces of the row-label text on the steps table.

    Attributes:
        AXIS_NAME: Prefix, so rows are named ``step 1``, ``step 2``.
        AXIS_LINES_CHANGES_PARAMETER: Pandas axis that those row labels sit on.
    """

    AXIS_NAME: Literal["step"] = "step"
    AXIS_LINES_CHANGES_PARAMETER: Literal["index"] = "index"


class Messages(StrEnum):
    """Warning and error text for invalid length arguments.

    Attributes:
        LEN_LOWER_ZERO: Log warning when a length is negative.
        LEN_LOWER_ZERO_RAISING_MESSAGE: Prefix of the ``ValueError`` text.
    """

    LEN_LOWER_ZERO = "Array len lower than zero"
    LEN_LOWER_ZERO_RAISING_MESSAGE = "result_len must be >= 0, got "
