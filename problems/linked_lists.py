"""
Pattern: LINKED LIST POINTER TRICKS.

These use the Node class from your own structures/linked_list.py.
A "fast and slow pointer" pair (one moves 2 steps, the other 1) solves
several of these in O(n) time and O(1) memory.

Python tools worth looking up for this file:
    help(id)   help(object.__eq__)   (what's the difference between
    a == b and a is b for two Node objects?)
"""

from structures.linked_list import Node


def build(values):
    """Helper: turn [1, 2, 3] into 1 -> 2 -> 3 and return the head. Already done for you."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def to_list(head):
    """Helper: turn 1 -> 2 -> 3 back into [1, 2, 3]. Already done for you."""
    values = []
    while head is not None:
        values.append(head.value)
        head = head.next
    return values


def has_cycle(head):
    """
    [Easy] True if following .next ever loops back to an earlier node.

    The set-of-seen-nodes way is O(n) memory. Do it with O(1) memory:
    Floyd's "tortoise and hare" (slow moves 1, fast moves 2. If there's a
    loop, fast eventually laps slow).
    """
    raise NotImplementedError


def middle_node(head):
    """
    [Easy] Return the middle node. With two middles, return the second.

        1 -> 2 -> 3 -> 4 -> 5        middle is 3
        1 -> 2 -> 3 -> 4 -> 5 -> 6   middle is 4

    One pass, O(1) memory.
    """
    raise NotImplementedError


def merge_sorted(a, b):
    """
    [Easy] a and b are heads of two sorted lists. Merge them into one sorted
    list by re-linking the existing nodes (create at most one extra "dummy"
    node). Return the new head.

        1 -> 3 -> 5  and  2 -> 4  ->  1 -> 2 -> 3 -> 4 -> 5

    This is the same merge step as merge_sort.
    """
    raise NotImplementedError
