# Python tools that work offline

Experienced engineers don't memorize Python. They know how to look things up
fast. Everything here works with no internet.

Every command below assumes you're in the project folder and start with `uv run`
so it uses this project's Python.

---

## 1. The interactive shell (REPL)

```bash
uv run python
```

You get a `>>>` prompt. Type Python, see the result instantly. Use it to try
something before you put it in a file. Quit with `exit()` or Ctrl+D.

Load your own code into it:

```python
>>> from structures.stack import Stack
>>> s = Stack()
>>> s.push(1)
```

## 2. help(), dir() and type()

Your first move for any "how does this work?" question.

```python
>>> help(str.split)          # docs for one function. Press q to exit.
>>> help(list)               # docs for a whole type
>>> dir(dict)                # every method a dict has
>>> type(range(3))           # what kind of thing is this?
>>> import collections
>>> help(collections.deque)  # works for any module
```

Habit to build: **before you search anything, try `help()` first.**

## 3. pydoc: the full docs in your browser, offline

```bash
uv run python -m pydoc -b
```

This opens a local web page with documentation for every installed module,
including the whole standard library, with a search box. No internet needed.
Press Ctrl+C in the terminal to stop it.

Or print one page in the terminal:

```bash
uv run python -m pydoc heapq
```

**Tip for the plane:** download the official Python docs as HTML while you
still have internet: docs.python.org, then "Download" in the left sidebar, and
choose the HTML zip. Unzip it anywhere and open `index.html`. It includes the
tutorial and the "Library Reference" with examples.

## 4. pytest: running your tests

```bash
uv run --offline pytest                                 # everything
uv run --offline pytest tests/test_stack.py             # one file
uv run --offline pytest tests/test_stack.py -k balanced # tests whose name matches
uv run --offline pytest -x                              # stop at first failure
uv run --offline pytest -v                              # show each test name
uv run --offline pytest --pdb                           # open the debugger at a failure
```

`--offline` tells uv not to check the internet for package updates.

**Reading a failure:** start at the bottom. pytest shows the line that failed,
then `assert` with the actual values it compared. `E` lines are the error.
`>` marks the exact line.

## 5. Debugging with breakpoint()

Put this line anywhere in your code:

```python
breakpoint()
```

Run the test. Execution pauses there and you get a `(Pdb)` prompt:

| Command | What it does |
|---|---|
| `p name` | print a variable |
| `pp name` | pretty-print (good for lists and dicts) |
| `n` | run the next line |
| `s` | step INTO a function call |
| `c` | continue until the next breakpoint |
| `l` | show the code around where you are |
| `w` | where am I? (the call stack) |
| `q` | quit |

Remove `breakpoint()` when you're done.

Also read: `help(pdb)` after `import pdb`.

## 6. timeit: measuring speed

From the terminal, for one-liners:

```bash
uv run python -m timeit "sorted(range(1000))"
uv run python -m timeit -s "x = list(range(10000))" "x.pop(0); x.append(0)"
```

`-s` is setup code that runs once and isn't timed.

From Python, for your own code:

```python
import timeit
from algorithms.sorting import merge_sort
import random
data = [random.randint(0, 10_000) for _ in range(2000)]
print(timeit.timeit(lambda: merge_sort(data), number=10))  # seconds for 10 runs
```

Use timeit to check your Big-O claims. If you think something is O(n), double n
and the time should roughly double. If it quadruples, it's O(n²).

## 7. Ruff: catching mistakes before you run

```bash
uvx ruff check .     # find problems
uvx ruff format .    # format the code
```

(`uvx` runs a tool without adding it to the project. It needs the internet the
first time, so run it once before your flight to cache it.)

## 8. Reading the source

Some standard library modules are written in Python, and you can read them:

```python
>>> import inspect, collections
>>> print(inspect.getsource(collections.Counter.most_common))
```

That's the function you'll use in `problems/heaps.py`. Read how it works: it
uses `heapq`, the same idea as your MinHeap.

Many core types (list, dict) and some modules (like `bisect` and `heapq`'s main
functions) are written in C for speed, so `getsource` raises `TypeError` on
them. It works on a lot of the standard library, and it's a great way to see
how experienced Python developers write code.
