"""Streamlit page: build a random list and sort it with insertion sort."""

import pandas as pd
import streamlit as st

from backend.algorithms.sorting.insertion import InsertionSorter
from backend.domains.base import BaseSortAlgorithmLogDTO
from backend.services.sorting.insertion import InsertionSortProcessDataLogger
from backend.utils.dataframe import get_dataframe_for_result_table
from backend.utils.sorting import get_not_sorted_random_list
from frontend.domains.session import SortingPageStateDomain
from frontend.element_settings import Icon, PageTitle, SliderLiteral, TableBorderLiteral
from frontend.pages.sorting.constants import Messages
from frontend.pages.sorting.element_settings import (
    Button,
    Columns,
    Header,
    LeftColumnNumberInputInt,
    NumberInputStr,
    RightColumnSliderInt,
    RightColumnSliderStr,
)
from frontend.pages.sorting.insertion.content import PageContent
from frontend.session.constants import PageName
from frontend.session.sorting.session_state import get_sorting_page_state

st.set_page_config(page_title=PageTitle.INSERTION_SORT_ALGORITHM)
page_state: SortingPageStateDomain = get_sorting_page_state(page_name=PageName.INSERTION)

st.header(body=Header.INSERTION_SORT, divider=Header.INSERTION_SORT_HEADER_DIVIDER)
st.markdown(body=PageContent.INSERTION_SORT_WELCOME)

left_column, right_column = st.columns(spec=Columns.RANDOM_LIST_DATA_COLUMNS_QUANTITY)

not_sorted_list_length: int = left_column.number_input(
    icon=Icon.INPUT,
    label=NumberInputStr.LABEL_LENGTH,
    placeholder=NumberInputStr.PLACEHOLDER_ENTER_NUMBER,
    min_value=LeftColumnNumberInputInt.MIN,
    max_value=LeftColumnNumberInputInt.MAX,
    value=LeftColumnNumberInputInt.RENDER,
    step=LeftColumnNumberInputInt.STEP,
)

randomizer_min_value, randomizer_max_value = right_column.slider(
    label=RightColumnSliderStr.LABEL,
    min_value=RightColumnSliderInt.MIN,
    max_value=RightColumnSliderInt.MAX,
    value=(
        RightColumnSliderInt.MIN_RENDER,
        RightColumnSliderInt.MAX_RENDER,
    ),
    key=RightColumnSliderStr.KEY,
    bind=SliderLiteral.QUERY_PARAMS,
)

not_sorted_column, sorted_column = st.columns(spec=Columns.LIST_RENDER_COLUMNS_QUANTITY, border=True)

if not_sorted_column.button(label=Button.LABEL_CREATE):
    page_state.not_sorted_array = get_not_sorted_random_list(
        not_sorted_list_length,
        randomizer_min_value,
        randomizer_max_value,
    )
    page_state.sorted_array = None

if page_state.not_sorted_array is not None:
    not_sorted_column.info(body=Messages.NOT_SORTED_ARRAY, icon=Icon.DONE_OUTLINE)
    not_sorted_column.write(tuple(page_state.not_sorted_array))

    if sorted_column.button(label=Button.LABEL_SORT_IT):
        not_sorted_array_copy: list[int] = page_state.not_sorted_array.copy()
        insertion_sorting = InsertionSorter()
        process_logger = InsertionSortProcessDataLogger(algorithm=insertion_sorting)
        process_data: BaseSortAlgorithmLogDTO = process_logger.get_result_and_process_data(
            array=not_sorted_array_copy,
        )
        final_result: tuple[int, ...] = process_logger.get_result_array_from_process_log()

        page_state.sorted_array = final_result
        page_state.process_data = process_data

        st.balloons()

if page_state.sorted_array is not None and page_state.process_data is not None:
    sorted_column.success(body=Messages.SORTED_ARRAY, icon=Icon.DONE_OUTLINE)
    sorted_column.write(page_state.sorted_array)

    data_frame_for_table: pd.DataFrame = get_dataframe_for_result_table(data_for_dataframe=page_state.process_data)

    st.table(data=data_frame_for_table, border=TableBorderLiteral.HORIZONTAL_BORDER)

    st.markdown(PageContent.RESULT)
