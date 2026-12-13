# Python language features I keep using

Each section: what it is, a small example, and the trap that goes with it.

---

## 1. Modules, imports and `if __name__ == "__main__":`

Every `.py` file is a **module**. Importing it runs the whole file once, top to
bottom, then gives you access to its names.

```python
# helpers.py
def load():
    ...

if __name__ == "__main__":
    load()   # only runs with:  python helpers.py
```

`__name__` is `"__main__"` when you run the file directly, and `"helpers"` when
another file imports it. That guard is what let `visualize.py` import
`load_images` from `download_data.py` without re-running the download.

**Trap:** indentation is structure in Python. In MNIST the `if __name__` block
was indented one level, which put it *inside* `load_labels`, so it never ran and
nothing printed. No error, just silence.

**Import order convention** (Ruff's I001 warning): standard library, then
third-party, then your own modules, with a blank line between groups.

---

## 2. Classes, `self` and dunder methods

A class bundles data (attributes) with the functions that work on it (methods).
`self` is the specific object a method was called on.

```python
class Counter:
    def __init__(self):        # runs when you write Counter()
        self.count = 0

    def add(self):
        self.count += 1

    def __len__(self):         # makes len(c) work
        return self.count
```

**Dunder** ("double underscore") methods hook your class into Python's syntax:

| You write | Python calls |
|---|---|
| `len(x)` | `x.__len__()` |
| `x[i]` | `x.__getitem__(i)` |
| `x[i] = v` | `x.__setitem__(i, v)` |
| `v in x` | `x.__contains__(v)` |
| `for v in x` | `x.__iter__()` |
| `a == b` | `a.__eq__(b)` |
| `hash(x)` | `x.__hash__()` |

That's how this repo's `DynamicArray` and `HashMap` can behave like built-in
lists and dicts.

**`@staticmethod` and `@classmethod`:** a static method doesn't use `self` at
all; it's a plain function that lives inside the class for organization. A class
method gets the class instead of an instance (`cls`), often used for alternate
constructors like `Matrix.identity(3)`.

**`@property`:** makes a method look like an attribute: `arr.capacity` instead of
`arr.capacity()`. Good for values that are computed or should be read-only.

---

## 3. Generators and `yield`

A function with `yield` doesn't return once. It pauses, hands back a value, and
resumes from the same spot next time you ask.

```python
def neighbors(row, col):
    for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        yield row + dr, col + dc

for r, c in neighbors(2, 3):
    print(r, c)
```

Why use it: values are produced one at a time, on demand. You don't build a
whole list in memory. That's ideal for reading video frames one by one, or
listing a grid cell's neighbors during a search.

**Trap:** a generator can only be walked through once. A second `for` loop over
the same generator object gets nothing.

---

## 4. `lambda` and the `key=` argument

A `lambda` is a one-line function with no name. You'll mostly see it as a
`key=` argument, which tells `sorted`, `min` and `max` *what to compare*.

```python
points = [(3, 1), (0, 0), (5, 5)]
min(points, key=lambda p: p[0] + p[1])       # (0, 0): smallest x + y
sorted(words, key=len)                        # shortest word first
sorted(intervals, key=lambda iv: iv[0])       # by start time
```

`key=` is the trick for picking extreme points of a shape: the top-left corner
of a set of points minimizes `x + y`, the bottom-right maximizes it.

---

## 5. Dicts, `.get()` and `float("inf")`

Dicts are hash maps (see `structures/hash_map.py`): O(1) average lookup.

```python
best = {}
best.get("A", float("inf"))   # "A" missing: returns infinity instead of KeyError
```

`float("inf")` is a number bigger than every other number. It's the standard
starting value for "best cost so far" in search and shortest-path code, because
the first real cost you find is guaranteed to beat it. `math.inf` is the same
thing.

`collections.defaultdict(list)` creates missing keys automatically, and
`collections.Counter` counts things. Both remove a lot of `if key not in d:`
boilerplate.

---

## 6. Tuples in a heap: comparison and the tie trap

`heapq` compares items with `<`. Tuples compare element by element, left to
right, so a tuple's first element acts as its priority:

```python
import heapq
pq = []
heapq.heappush(pq, (5, "B"))
heapq.heappush(pq, (2, "A"))
heapq.heappop(pq)   # (2, "A")
```

**The trap:** if two priorities tie, Python compares the *next* element. If
that element can't be compared (a dict, a custom object, a Node), you get:

```
TypeError: '<' not supported between instances of 'dict' and 'dict'
```

It only happens when there's a tie, so it can pass small tests and crash on big
ones. The standard fix is a counter as a tiebreaker:

```python
import itertools
tiebreak = itertools.count()
heapq.heappush(pq, (priority, next(tiebreak), item))
```

The tiebreaker is never equal, so Python never reaches `item`. Bonus: ties come
out in insertion order (FIFO), which makes results repeatable.

---

## 7. Copying: `=` vs `.copy()` vs `copy.deepcopy()`

```python
a = [[1, 2], [3, 4]]
b = a                  # same list, two names. Changing b changes a.
c = a.copy()           # new outer list, but the SAME inner lists
d = copy.deepcopy(a)   # new everything, all the way down
```

`c[0].append(9)` changes `a` too, because `c` and `a` share the inner lists.
`deepcopy` is what test harnesses use to hand each test its own fresh copy of a
grid, so one test can't corrupt the next.

**The mutable default argument trap** (quiz question 3):

```python
def add(item, items=[]):     # the [] is created ONCE, when the function is defined
    items.append(item)
    return items

add(1)    # [1]
add(2)    # [1, 2]  <- same list as last time
```

Fix: `def add(item, items=None):` and inside, `if items is None: items = []`.

---

## 8. Exceptions: `try`, `except`, `raise`

```python
def pop(self):
    if not self._items:
        raise IndexError("pop from empty stack")
    return self._items.pop()
```

`raise` signals that something can't be done. Match the built-in conventions:
`IndexError` for bad positions, `KeyError` for missing keys, `ValueError` for a
bad value (like `min()` of an empty tree), `TypeError` for the wrong kind of
thing.

```python
try:
    value = risky()
except KeyError:
    value = default
```

**Trap:** a bare `except:` catches *everything*, including typos in your own
code (`NameError`) and Ctrl+C. Always name the exception you expect.

---

## 9. Small things that add up

- **f-strings:** `f"Epoch {epoch + 1}, loss {loss:.4f}"`. `:.4f` means 4 decimal places.
- **`enumerate`:** `for i, value in enumerate(items):` instead of `range(len(items))`.
- **`zip`:** `for x, y in zip(xs, ys):` walks two lists together; stops at the shorter one.
- **`is` vs `==`:** `==` asks "equal value?", `is` asks "the very same object?". Use `is` for `None` and for comparing nodes in a linked list.
- **Truthiness:** empty lists, dicts, strings, `0` and `None` are all falsy. `if not stack:` means "if the stack is empty".
- **Integer division:** `7 // 2` is `3`, but `7 // -2` is `-4` (rounds down), while `int(7 / -2)` is `-3` (truncates toward zero). That difference matters in `eval_rpn`.
- **Type hints:** `def area(w: float, h: float) -> float:` documents intent. Python doesn't enforce them at runtime, but your editor and tools use them.
- **Curly quotes:** “ and ” from Notes, Word or chat apps aren't Python quotes, and the code won't run. Type code in your editor.
