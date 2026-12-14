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
        self._data = [None] * 4
        self._size = 0

    @property
    def capacity(self):
        """How many slots the underlying block has (not how many are used)."""
        return len(self._data)

    def __len__(self):
        """Number of items stored."""
        return self._size

    def _check_index(self, index):
        if not 0 <= index < self._size:
            raise IndexError("Index out of range")

    def __getitem__(self, index):
        """Return the item at index. Raise IndexError if out of range."""
        self._check_index(index)
        return self._data[index]

    def __setitem__(self, index, value):
        """Replace the item at index. Raise IndexError if out of range."""
        self._check_index(index)
        self._data[index] = value

    def append(self, value):
        """Add value to the end, growing the block if it is full."""
        if self._size == self.capacity:
            self._grow()
        self._data[self._size] = value
        self._size += 1

    def _grow(self):
        new_block = [None] * (2 * self.capacity)
        for i in range(self._size):
            new_block[i] = self._data[i]
        self._data = new_block

    def insert(self, index, value):
        """
        Insert value before position index, shifting later items right.
        index may be 0..len(self) inclusive (len(self) means "at the end").
        Raise IndexError otherwise.
        """
        if not 0 <= index <= self._size:
            raise IndexError("Index out of range")
        if self._size == self.capacity:
            self._grow()
        for i in range(self._size - 1, index - 1, -1):
            self._data[i + 1] = self._data[i]
        self._data[index] = value
        self._size += 1

    def pop(self):
        """Remove and return the last item. Raise IndexError if empty."""
        if self._size == 0:
            raise IndexError("list is empty")
        current_value = self._data[self._size - 1]
        self._size -= 1
        self._data[self._size] = None
        return current_value

    def remove_at(self, index):
        """Remove and return the item at index, shifting later items left."""
        self._check_index(index)
        value = self._data[index]
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._size -= 1
        self._data[self._size] = None
        return value

    def __iter__(self):
        """Yield items from first to last. (Hint: look up 'yield'.)"""
        for index in range(self._size):
            yield self._data[index]
