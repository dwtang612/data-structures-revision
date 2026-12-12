"""
Pattern: HASHING. Trade memory for speed: remember what you've seen in a
dict or set so you never search for it twice.

In problems/ you may use anything in Python's standard library.
Stuck? docs/hints.md has hints for every problem, from small nudge to big one.

Python tools worth looking up for this file:
    help(dict.get)   help(set)   help(collections.defaultdict)
    help(collections.Counter)   help(enumerate)   help(sorted)
"""


def two_sum(nums, target):
    """
    [Easy] Return the indexes (i, j) with i < j such that
    nums[i] + nums[j] == target. Exactly one answer exists.

        two_sum([2, 7, 11, 15], 9) -> (0, 1)
        two_sum([3, 2, 4], 6)      -> (1, 2)

    Brute force is O(n^2). Get it to O(n).
    """
    raise NotImplementedError


def contains_duplicate(nums):
    """
    [Easy] Return True if any value appears at least twice.

        contains_duplicate([1, 2, 3, 1]) -> True
        contains_duplicate([1, 2, 3])    -> False

    Target: O(n). Then write it a second way in one line.
    """
    raise NotImplementedError


def group_anagrams(words):
    """
    [Medium] Group words that are anagrams of each other (same letters,
    different order). Return a list of groups. Order of groups and of words
    inside a group does not matter.

        group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
        -> [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

    Key question: what can you compute from a word that is identical for all
    its anagrams, and can be used as a dict key?
    """
    raise NotImplementedError
