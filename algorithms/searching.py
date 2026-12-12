"""
Binary search: find something in a SORTED list by halving the search space.

Searching 1,000,000 items one by one takes up to 1,000,000 steps.
Binary search takes about 20, because 2^20 is about 1,000,000.

The idea: look at the middle. Too small? The answer is in the right half.
Too big? The left half. Repeat until found or the range is empty.

Binary search is famous for off-by-one bugs. Before coding, decide and write
down in a comment: are lo and hi both inclusive? When exactly does the loop
stop?

Target complexity: O(log n).

Docs drill (after your tests pass):
    Run  import bisect  then  help(bisect.bisect_left) .
    Your lower_bound does exactly what bisect_left does. Check yours against
    it on a few lists in the shell.
"""


def binary_search(items, target):
    """
    items is sorted ascending. Return an index i where items[i] == target,
    or -1 if target is not present.

        binary_search([1, 3, 5, 7], 5) -> 2
        binary_search([1, 3, 5, 7], 4) -> -1
    """
    raise NotImplementedError


def lower_bound(items, target):
    """
    items is sorted ascending. Return the first index i where
    items[i] >= target. If every item is smaller, return len(items).
    This is also "where would target be inserted to keep items sorted?"

        lower_bound([1, 2, 2, 2, 5], 2) -> 1
        lower_bound([1, 2, 2, 2, 5], 3) -> 4
        lower_bound([1, 2, 2, 2, 5], 9) -> 5
    """
    raise NotImplementedError
