"""DTOs that hold per-page UI state in ``st.session_state``."""

from dataclasses import dataclass

from backend.domains.base import BaseAlgorithmLogDTO


@dataclass
class SortingPageStateDomain:
    """Sorting-page state kept under one Streamlit session key.

    Attributes:
        not_sorted_array: Demo list before sorting, or ``None`` until created.
        sorted_array: Final sorted values, or ``None`` until sorted.
        process_data: Step log for the result table, or ``None`` until sorted.
    """

    not_sorted_array: list[int] | None = None
    sorted_array: tuple[int, ...] | None = None
    process_data: BaseAlgorithmLogDTO | None = None
