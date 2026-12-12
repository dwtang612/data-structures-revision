"""
Queue: first in, first out (FIFO). Think of a line at a coffee shop.

The trap: a Python list with list.pop(0) is O(n), because every remaining
item shifts left. Your dequeue must be O(1). Two classic ways:
    1. Nodes with head and tail pointers (like your LinkedList).
    2. Two stacks: an "in" stack and an "out" stack.
Do one. If you have time, do the other too.

Target complexity: enqueue, dequeue, peek all O(1) (amortized for two stacks).

Docs drill (after your tests pass):
    1. Run  help(collections.deque)  after  import collections.
       deque is Python's real queue. Note which methods you'd use.
    2. Measure the trap yourself. Read docs/python-tools.md, section "timeit",
       then time 10,000 list.pop(0) calls vs 10,000 of your dequeue() calls.
"""


class Queue:
    def __init__(self):
        raise NotImplementedError

    def enqueue(self, value):
        """Add value to the back."""
        raise NotImplementedError

    def dequeue(self):
        """Remove and return the front value. Raise IndexError if empty."""
        raise NotImplementedError

    def peek(self):
        """Return the front value without removing it. Raise IndexError if empty."""
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError
