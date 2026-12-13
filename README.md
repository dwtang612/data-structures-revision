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

## Browse it in your browser

```bash
uv run python runner.py
```

Opens a local site (no internet needed) with:

- a **dashboard** of your progress through the stages, with a "Run all tests" button
- a page per exercise: the code, a **Run tests** button with each test's result,
  hints you open one at a time, and the explanation, which **unlocks when your
  tests pass**
- every guide and note, rendered as a readable page
- an **Open in VS Code** button to jump straight to the file

Write code in your editor as usual, save, then click Run tests. Press Ctrl+C in
the terminal to stop the runner.

## How to work through it

For each item below:

1. Read the docstring at the top of the file. It explains the idea, the target
   complexity and a **docs drill**. Do the drill.
2. Run its tests and watch them fail:
   `uv run --offline pytest tests/test_stack.py`
3. Write code until they pass. Run the tests after every small change.
4. Stuck for 20 minutes? Read **one** hint in [`docs/hints.md`](docs/hints.md).
5. When it passes, read its section in [`docs/explanations.md`](docs/explanations.md)
   (the why behind it: correctness, running time, common mistakes), then try
   explaining your solution out loud as if in an interview.
6. Commit:
   `git add -A && git commit -m "Implement stack"`
   Commits work offline. Push when you're back online.

## Order

Build a structure, then right away solve the problems that use it. Building it
shows how it works; using it shows why it matters, and that sticks better while
the build is fresh. The order goes roughly from easy to hard. Tick boxes as you go.

### 1. Arrays and binary search

- [ ] [`structures/dynamic_array.py`](structures/dynamic_array.py) ([tests](tests/test_dynamic_array.py)): how Python's list works, and amortized O(1)
- [ ] [`algorithms/searching.py`](algorithms/searching.py) ([tests](tests/test_searching.py)): binary search without off-by-one bugs
- [ ] [`problems/binary_search.py`](problems/binary_search.py) ([tests](tests/test_problems_binary_search.py)): search_rotated, int_sqrt

### 2. Linked lists

- [ ] [`structures/linked_list.py`](structures/linked_list.py) ([tests](tests/test_linked_list.py)): pointers, and the edge cases that break them
- [ ] [`problems/linked_lists.py`](problems/linked_lists.py) ([tests](tests/test_problems_linked_lists.py)): has_cycle, middle_node, merge_sorted

### 3. Stacks and queues

- [ ] [`structures/stack.py`](structures/stack.py) ([tests](tests/test_stack.py)): LIFO, plus bracket matching
- [ ] [`problems/stacks.py`](problems/stacks.py) ([tests](tests/test_problems_stacks.py)): daily_temperatures, eval_rpn
- [ ] [`structures/queue.py`](structures/queue.py) ([tests](tests/test_queue.py)): FIFO in O(1), without `list.pop(0)`

### 4. Hashing

- [ ] [`structures/hash_map.py`](structures/hash_map.py) ([tests](tests/test_hash_map.py)): how a dict gets O(1) lookups
- [ ] [`problems/hashing.py`](problems/hashing.py) ([tests](tests/test_problems_hashing.py)): two_sum, contains_duplicate, group_anagrams
- [ ] [`problems/pointers_and_windows.py`](problems/pointers_and_windows.py) ([tests](tests/test_problems_pointers_and_windows.py)): is_palindrome, pair_sum_sorted, longest_unique_substring

### 5. Sorting

- [ ] [`algorithms/sorting.py`](algorithms/sorting.py) ([tests](tests/test_sorting.py)): insertion, merge and quick sort, then timed against each other
- [ ] [`problems/intervals.py`](problems/intervals.py) ([tests](tests/test_problems_intervals.py)): merge_intervals

### 6. Trees and heaps

- [ ] [`structures/binary_search_tree.py`](structures/binary_search_tree.py) ([tests](tests/test_binary_search_tree.py)): O(log n) when balanced, O(n) when not
- [ ] [`structures/min_heap.py`](structures/min_heap.py) ([tests](tests/test_min_heap.py)): a tree stored in a flat list
- [ ] [`problems/heaps.py`](problems/heaps.py) ([tests](tests/test_problems_heaps.py)): kth_largest, top_k_frequent

### 7. Graphs

- [ ] [`structures/graph.py`](structures/graph.py) ([tests](tests/test_graph.py)): BFS, DFS and shortest paths
- [ ] [`problems/graphs.py`](problems/graphs.py) ([tests](tests/test_problems_graphs.py)): num_islands, can_finish

### 8. Dynamic programming and the algorithms course

- [ ] [`problems/dynamic_programming.py`](problems/dynamic_programming.py) ([tests](tests/test_problems_dynamic_programming.py)): climbing_stairs, coin_change
- [ ] [`problems/algorithms_course.py`](problems/algorithms_course.py) ([tests](tests/test_problems_algorithms_course.py)): LIS, LCS, 0/1 knapsack, quickselect, Dijkstra, Kruskal (graduate algorithms classics)

**Interview coming up soon?** Flip the balance and spend more time in
`problems/`, since that's what interviews test.

## Rules

- **Structures and algorithms:** build it yourself. No `dict` or `set` in the
  hash map, no `sorted()` in the sorts. Each file's docstring says what's allowed.
- **Problems:** anything in the standard library is fair game. Looking up the
  right tool is part of the exercise.
- **Don't edit the tests.** If a test seems wrong, re-read the docstring first.

## Guides

- [`docs/big-o.md`](docs/big-o.md): time and space complexity in plain English
- [`docs/python-tools.md`](docs/python-tools.md): help(), pydoc, the debugger, timeit, pytest flags
- [`docs/hints.md`](docs/hints.md): hints for every exercise, smallest first
- [`docs/explanations.md`](docs/explanations.md): why each solution works. **Only read a section after its tests pass**
- [`notes/`](notes/README.md): plain-English notes on the Python behind my recent work: language features, NumPy, the MNIST project, tooling, and algorithms-course pseudocode in Python

## Progress

```bash
uv run --offline pytest -q    # passed vs failed tells you how far along you are
```
