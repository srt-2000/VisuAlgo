"""Markdown body text for the merge-sort page."""

from enum import StrEnum


class PageContent(StrEnum):
    """Long text blocks: how merge sort works and what the result means."""

    MERGE_SORT_WELCOME = """
    ### Complexity:
    - Time Complexity:
        - :gray[**O(n log n)**] if array is already completely sorted
        - :gray[**O(n log n)**] if elements are scattered randomly
        - :gray[**O(n log n)**] if array is sorted in exact reverse order
          (:green[**always the same**] — no worst-case surprise)
    - Space Complexity: :gray[**O(n)**] for the temporary merge buffers
      (:red[**not in-place**]); plus :gray[**O(log n)**] for the recursion stack
    ### How does it work:
    - Reliable and :green[**stable**]; a classic :green[**divide-and-conquer**]
      choice for :green[**large**] arrays (and external / linked-list sorting)
    - :red[**Split**] the array into two halves (left / right)
    - Recursively sort each half the same way
    - Base cases: empty / single-element subarrays are already sorted
    - :green[**Merge**] the two sorted halves into one sorted sequence
      by repeatedly taking the smaller front element
    - Propagate merged results back up the recursion tree until
      the whole array is sorted

    ### Try to use:
    - First of all let's create a not sorted random array
    """

    RESULT = """
        ### As you see in every step we:
        - Split the current range into left and right halves
        - Recursively sort each half
        - Merge two sorted halves by picking the smaller head each time
        - Combine until the full array is sorted
        """
