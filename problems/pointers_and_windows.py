"""
Pattern: TWO POINTERS and SLIDING WINDOW.

Two pointers: walk two indexes through a list (from both ends, or one fast
and one slow) instead of checking every pair. Often turns O(n^2) into O(n).

Sliding window: keep a range [left, right] and slide it along. Grow it from
the right; shrink it from the left when it breaks a rule.

Python tools worth looking up for this file:
    help(str.isalnum)   help(str.lower)   help(set.discard)   help(max)
"""


def is_palindrome(text):
    """
    [Easy] True if text reads the same forwards and backwards, ignoring case
    and anything that isn't a letter or digit.

        is_palindrome("A man, a plan, a canal: Panama") -> True
        is_palindrome("race a car")                     -> False

    Do it with two pointers and O(1) extra memory (don't build a cleaned copy).
    """
    raise NotImplementedError


def pair_sum_sorted(nums, target):
    """
    [Easy] nums is sorted ascending. Return (i, j) with i < j and
    nums[i] + nums[j] == target, or None if no pair exists.

        pair_sum_sorted([1, 3, 5, 6, 8], 11) -> (1, 4)   # 3 + 8
        pair_sum_sorted([1, 2, 3], 100)      -> None

    Unlike two_sum, use no dict: O(n) time, O(1) memory, using the sorting.
    Start one pointer at each end. If several pairs work, return the first
    one your pointers meet. In [1, 3, 5, 6, 8] with target 11, that's 3 + 8
    (indexes 1 and 4), found before 5 + 6.
    """
    raise NotImplementedError


def longest_unique_substring(text):
    """
    [Medium] Length of the longest substring with no repeated characters.

        longest_unique_substring("abcabcbb") -> 3   ("abc")
        longest_unique_substring("bbbbb")    -> 1
        longest_unique_substring("pwwkew")   -> 3   ("wke")

    Target: O(n) with a sliding window.
    """
    raise NotImplementedError
