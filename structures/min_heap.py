"""
Min-heap: always hands you the smallest item first. Also called a priority queue.

The trick: a heap is a binary tree stored flat in a plain list, no node objects.
For the item at index i:
    parent      = (i - 1) // 2
    left child  = 2 * i + 1
    right child = 2 * i + 2
The rule: every parent is <= its children. So the smallest item is always at
index 0.

    push: put the new item at the end, then "sift up" (swap with its parent
          while it is smaller than the parent).
    pop:  take index 0, move the LAST item to index 0, then "sift down"
          (swap with the smaller child while it is bigger than that child).

Target complexity: push O(log n), pop O(log n), peek O(1).

Docs drill (after your tests pass):
    Run  import heapq  then  help(heapq) . Python's heapq does exactly what
    you just built, on a plain list. Read its docs and find the functions that
    match your push and pop. You'll use heapq in problems/heaps.py.
"""


class MinHeap:
    def __init__(self):
        raise NotImplementedError

    def push(self, value):
        raise NotImplementedError

    def pop(self):
        """Remove and return the smallest value. Raise IndexError if empty."""
        raise NotImplementedError

    def peek(self):
        """Return the smallest value without removing it. Raise IndexError if empty."""
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError
