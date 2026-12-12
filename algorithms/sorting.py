"""
Three sorting algorithms, from simple to fast.

Rules for all three:
    - Return a NEW sorted list. Do not change the list you were given.
      (Tests check this. Look up  help(list.copy)  or use slicing.)
    - Do not call sorted() or list.sort(). That's the whole point.

insertion_sort   O(n^2). Like sorting cards in your hand: take each item and
                 slide it left until it's in place. Fast on nearly sorted data.

merge_sort       O(n log n). Split the list in half, sort each half
                 recursively, then merge the two sorted halves. The merge
                 step is the heart of it: write it as its own helper function.

quick_sort       O(n log n) on average, O(n^2) worst case. Pick a pivot, split
                 into "less than", "equal to" and "greater than" the pivot,
                 sort the outer two recursively. Why does picking the first
                 item as the pivot go badly on an already sorted list?

Tools drill (after all three pass):
    Compare their speed with timeit (see docs/python-tools.md, section
    "timeit") on 2,000 random numbers, then on 2,000 already sorted numbers.
    Write the results in a comment at the bottom of this file. Which one
    surprised you? Also time Python's built-in sorted() for comparison.
"""


def insertion_sort(items):
    raise NotImplementedError


def merge_sort(items):
    raise NotImplementedError


def quick_sort(items):
    raise NotImplementedError
