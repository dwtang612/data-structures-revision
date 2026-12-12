"""
Stack: last in, first out (LIFO). Think of a stack of plates.

You may build it on a Python list (append and pop at the END are both O(1)),
or on your own LinkedList. Try one, then think about why the other also works.

Target complexity: push, pop, peek all O(1).

Then write is_balanced(), the classic stack problem.

Docs drill:
    Run  help(list.pop)  and read what it does with no argument vs pop(0).
    Then answer in a comment at the bottom of this file: why is pop() O(1)
    but pop(0) O(n)? (Your DynamicArray.remove_at already shows you.)
"""


class Stack:
    def __init__(self):
        raise NotImplementedError

    def push(self, value):
        raise NotImplementedError

    def pop(self):
        """Remove and return the top value. Raise IndexError if empty."""
        raise NotImplementedError

    def peek(self):
        """Return the top value without removing it. Raise IndexError if empty."""
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError


def is_balanced(text):
    """
    Return True if every bracket in text is closed in the right order.
    Brackets are (), [] and {}. Ignore every other character.

        is_balanced("a(b[c]d)e")  -> True
        is_balanced("([)]")       -> False
        is_balanced("((")         -> False
    """
    raise NotImplementedError
