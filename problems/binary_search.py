"""
Pattern: BINARY SEARCH on things that aren't plain sorted lists.

Binary search works whenever you can look at the middle and decide "the
answer is definitely on the left" or "definitely on the right".

Python tools worth looking up for this file:
    help(bisect)   (but solve these by hand first)
"""


def search_rotated(nums, target):
    """
    [Medium] nums was sorted ascending with distinct values, then rotated at
    some unknown point. Return the index of target, or -1.

        search_rotated([4, 5, 6, 7, 0, 1, 2], 0) -> 4
        search_rotated([4, 5, 6, 7, 0, 1, 2], 3) -> -1

    Target: O(log n). Key fact: when you split at the middle, at least one
    half is still properly sorted. Which one? Is target inside it?
    """
    raise NotImplementedError


def int_sqrt(n):
    """
    [Easy] Return the integer square root of n >= 0, rounded down,
    without using ** 0.5 or the math module.

        int_sqrt(16) -> 4
        int_sqrt(17) -> 4
        int_sqrt(0)  -> 0

    Binary search over the ANSWER: the result is somewhere in 0..n.
    After it passes, check yours against  math.isqrt  (help(math.isqrt)).
    """
    raise NotImplementedError
