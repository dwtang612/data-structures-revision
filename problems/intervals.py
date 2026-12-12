"""
Pattern: INTERVALS. Almost every interval problem starts the same way:
sort by start time. After that, overlapping intervals sit next to each other.

Python tools worth looking up for this file:
    help(sorted)   (read about the key= argument)   help(max)
"""


def merge_intervals(intervals):
    """
    [Medium] intervals is a list of [start, end] pairs. Merge every group of
    overlapping intervals and return the result sorted by start.
    Touching intervals like [1, 4] and [4, 5] count as overlapping.

        merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]])
        -> [[1, 6], [8, 10], [15, 18]]

    Don't modify the list you were given.
    """
    raise NotImplementedError
