"""
Pattern: HEAPS. When you need "the k biggest" or "the k smallest", keep a
heap of size k instead of sorting everything: O(n log k) instead of O(n log n).

You built MinHeap yourself. Here, use Python's heapq module instead.
This file is practice in reading docs for a tool you already understand.

Docs drill (do this first):
    import heapq
    help(heapq.heappush)   help(heapq.heappop)   help(heapq.heapreplace)
    help(heapq.nlargest)
    Note: heapq is a MIN-heap. How would you get max-heap behavior?
    (Two common tricks: negate the numbers, or keep a min-heap of size k.)
"""


def kth_largest(nums, k):
    """
    [Medium] Return the kth largest value (k = 1 means the maximum).

        kth_largest([3, 2, 1, 5, 6, 4], 2) -> 5

    Do it with a min-heap of size k: O(n log k). Then, separately, try a
    one-liner with heapq.nlargest and check they agree.
    """
    raise NotImplementedError


def top_k_frequent(nums, k):
    """
    [Medium] Return the k most frequent values, in any order.

        top_k_frequent([1, 1, 1, 2, 2, 3], 2) -> [1, 2]

    Look up collections.Counter and its most_common method. Then do it
    without most_common, using heapq, so you know what most_common does.
    """
    raise NotImplementedError
