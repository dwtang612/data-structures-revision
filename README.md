# Data Structures Revision

Core data structures and algorithms built by hand in Python, then used to solve
interview-style problems. Every piece has tests, so the tests tell me when I've
got it right.

Part of Phase 0 of my ML and robotics fundamentals roadmap.

## Before going offline (needs internet once)

```bash
uv sync                  # creates .venv and installs pytest
uv run pytest -q         # should show "198 failed": that's the starting point
uvx ruff --version       # caches ruff so it works offline later
```

Optional but useful: download the Python docs as HTML from docs.python.org
("Download" in the sidebar). See `docs/python-tools.md`.

## How to work through it

For each item below:

1. Read the docstring at the top of the file. It explains the idea, the target
   complexity and a **docs drill**. Do the drill.
2. Run its tests and watch them fail:
   `uv run --offline pytest tests/test_stack.py`
3. Write code until they pass. Run the tests after every small change.
4. Stuck for 20 minutes? Read **one** hint in `docs/hints.md`.
5. When it passes, commit:
   `git add -A && git commit -m "Implement stack"`
   Commits work offline. Push when you're back online.

## Order

Tick these off as you go.

### Part 1: Data structures (`structures/`)

- [ ] `dynamic_array.py`: how Python's list works, and amortized O(1)
- [ ] `linked_list.py`: pointers, and the edge cases that break them
- [ ] `stack.py`: LIFO, plus bracket matching
- [ ] `queue.py`: FIFO in O(1), without `list.pop(0)`
- [ ] `hash_map.py`: how a dict gets O(1) lookups
- [ ] `binary_search_tree.py`: O(log n) when balanced, O(n) when not
- [ ] `min_heap.py`: a tree stored in a flat list
- [ ] `graph.py`: BFS, DFS and shortest paths

### Part 2: Algorithms (`algorithms/`)

- [ ] `searching.py`: binary search without off-by-one bugs
- [ ] `sorting.py`: insertion, merge and quick sort, then timed against each other

### Part 3: Problems (`problems/`)

Grouped by pattern. Do each group after the structure it uses.

- [ ] `hashing.py`: two_sum, contains_duplicate, group_anagrams
- [ ] `pointers_and_windows.py`: is_palindrome, pair_sum_sorted, longest_unique_substring
- [ ] `stacks.py`: daily_temperatures, eval_rpn
- [ ] `binary_search.py`: search_rotated, int_sqrt
- [ ] `linked_lists.py`: has_cycle, middle_node, merge_sorted
- [ ] `heaps.py`: kth_largest, top_k_frequent
- [ ] `intervals.py`: merge_intervals
- [ ] `graphs.py`: num_islands, can_finish
- [ ] `dynamic_programming.py`: climbing_stairs, coin_change
- [ ] `algorithms_course.py`: LIS, LCS, 0/1 knapsack, quickselect, Dijkstra, Kruskal (graduate algorithms classics)

## Rules

- **Structures and algorithms:** build it yourself. No `dict` or `set` in the
  hash map, no `sorted()` in the sorts. Each file's docstring says what's allowed.
- **Problems:** anything in the standard library is fair game. Looking up the
  right tool is part of the exercise.
- **Don't edit the tests.** If a test seems wrong, re-read the docstring first.

## Guides

- `docs/big-o.md`: time and space complexity in plain English
- `docs/python-tools.md`: help(), pydoc, the debugger, timeit, pytest flags
- `docs/hints.md`: hints for every exercise, smallest first
- `notes/`: plain-English notes on the Python behind my recent work: language features, NumPy, the MNIST project, tooling, and algorithms-course pseudocode in Python

## Progress

```bash
uv run --offline pytest -q    # passed vs failed tells you how far along you are
```
