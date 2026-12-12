"""
Singly linked list.

Each Node holds a value and a pointer to the next Node. The list keeps a
pointer to the first node (head) and the last node (tail), plus a size counter.

Target complexity:
    push_front  O(1)
    push_back   O(1)    <- only possible because you keep a tail pointer
    pop_front   O(1)
    contains    O(n)
    remove      O(n)
    reverse     O(n), using O(1) extra memory (no new list, no new nodes)

Watch out:
    Most linked list bugs are about the edges: an empty list, a list with one
    node, and removing the tail (did you update self._tail?).

Docs drill:
    When a test fails, run it alone with the debugger:
        uv run pytest tests/test_linked_list.py -k reverse --pdb
    When it stops, type  p self._head.value  to print things,  l  to list the
    code around you, and  q  to quit. Then read docs/python-tools.md, section
    "Debugging", and try putting  breakpoint()  inside reverse().
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self):
        """Create an empty list."""
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError

    def push_front(self, value):
        """Add value at the start."""
        raise NotImplementedError

    def push_back(self, value):
        """Add value at the end, in O(1)."""
        raise NotImplementedError

    def pop_front(self):
        """Remove and return the first value. Raise IndexError if empty."""
        raise NotImplementedError

    def __contains__(self, value):
        """Makes 'value in my_list' work."""
        raise NotImplementedError

    def remove(self, value):
        """Remove the first node holding value. Return True if removed, else False."""
        raise NotImplementedError

    def reverse(self):
        """Reverse the list in place by re-pointing the next pointers."""
        raise NotImplementedError

    def __iter__(self):
        """Yield values from head to tail."""
        raise NotImplementedError
