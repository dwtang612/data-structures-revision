"""
Dynamic array: a list that grows itself.

Python's built-in list IS a dynamic array. Here you build one yourself on top
of a fixed-size block of memory. The block is simulated by a plain Python list
created once with [None] * capacity. You may read and write its slots by index
(self._data[i] = x), but you may NOT call append, insert, pop or slicing on it.
When the block is full, make a new block twice as big and copy everything over.

Rules:
    - Start with capacity 4.
    - When an append or insert finds the block full, double the capacity first.
    - Negative indexes are not supported: raise IndexError for them.

Target complexity:
    append      O(1) amortized   (why "amortized"? see docs/big-o.md)
    __getitem__ O(1)
    insert      O(n)
    pop         O(1)
    remove_at   O(n)

Docs drill (do this BEFORE you start):
    1. Open a Python shell:  uv run python
    2. Run:  help(list.insert)   then   help(list.pop)
       Your insert and pop should behave like these (except negative indexes).
    3. Run:  dir(list)
       Find __len__, __getitem__, __setitem__, __iter__ in the output. Those
       "dunder" methods are what make len(x), x[i], x[i] = v and "for v in x"
       work. You are implementing the same ones.
"""


class DynamicArray:
    def __init__(self):
        """Create an empty array with capacity 4."""
        raise NotImplementedError

    @property
    def capacity(self):
        """How many slots the underlying block has (not how many are used)."""
        raise NotImplementedError

    def __len__(self):
        """Number of items stored."""
        raise NotImplementedError

    def __getitem__(self, index):
        """Return the item at index. Raise IndexError if out of range."""
        raise NotImplementedError

    def __setitem__(self, index, value):
        """Replace the item at index. Raise IndexError if out of range."""
        raise NotImplementedError

    def append(self, value):
        """Add value to the end, growing the block if it is full."""
        raise NotImplementedError

    def insert(self, index, value):
        """
        Insert value before position index, shifting later items right.
        index may be 0..len(self) inclusive (len(self) means "at the end").
        Raise IndexError otherwise.
        """
        raise NotImplementedError

    def pop(self):
        """Remove and return the last item. Raise IndexError if empty."""
        raise NotImplementedError

    def remove_at(self, index):
        """Remove and return the item at index, shifting later items left."""
        raise NotImplementedError

    def __iter__(self):
        """Yield items from first to last. (Hint: look up 'yield'.)"""
        raise NotImplementedError
