# From algorithms-course pseudocode to Python

A graduate algorithms course (like CS 6515, using the DPV textbook) is taught in
pseudocode and graded on proofs and runtimes, not on running code. That's
exactly why writing the algorithms in Python is useful: the computer won't let
you hand-wave a step.

This note covers how textbook pseudocode translates to Python, and where each
course topic shows up in this repo.

---

## 1. Translating pseudocode

| Pseudocode | Python | Watch out for |
|---|---|---|
| arrays `A[1..n]` | lists `a[0..n-1]` | **off-by-one.** Either shift every index by one, or pad: `a = [None] + a` |
| `for i = 1 to n` | `for i in range(1, n + 1):` | `range` stops *before* its end value |
| `for i = n downto 1` | `for i in range(n, 0, -1):` | same, counting down |
| table `T[0..n][0..m]` | `T = [[0] * (m + 1) for _ in range(n + 1)]` | **not** `[[0] * (m + 1)] * (n + 1)`: that's one row shared n+1 times |
| `∞` | `float("inf")` or `math.inf` | |
| `dist(v)` for all v | a dict: `dist = {v: float("inf") for v in graph}` | |
| `x ← y` | `x = y` | |
| `swap(a, b)` | `a, b = b, a` | |
| `return (a, b)` | `return a, b` (a tuple) | |
| priority queue | `heapq` | it's a min-heap with no decrease-key; see Dijkstra below |
| `⌊n / 2⌋` | `n // 2` | |
| `explore(v)` (recursive) | a recursive function | the recursion limit is about 1,000 by default: `sys.getrecursionlimit()` |

**The shared-row trap**, since it's the most common DP table bug:

```python
bad = [[0] * 3] * 3
bad[0][0] = 1
bad            # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]: every row changed
```

`* 3` copied the *reference* to one inner list three times. The list
comprehension builds a new row each time.

---

## 2. Dynamic programming in Python

The course's DP recipe (define the subproblem, write the recurrence, give the
base cases, say the fill order, state where the answer is) maps directly onto
code:

Worked example, maximum subarray sum (not one of the exercises):

```python
def max_subarray_sum(a):             # a is non-empty
    n = len(a)
    S = [0] * n                      # subproblem: S[i] = best sum of a subarray ENDING at i
    S[0] = a[0]                      # base case
    for i in range(1, n):            # fill order: left to right
        S[i] = max(a[i], S[i - 1] + a[i])   # recurrence: start fresh at i, or extend
    return max(S)                    # the answer: best ending anywhere

max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4])   # 6, from [4, -1, 2, 1]
```

The "ENDING at i" choice is the key move, and it's the same one LIS uses.

**Two styles:**
- **Bottom-up** (tables, loops): what the course writes. No recursion limit, easy to read the runtime off the loops.
- **Top-down** (recursion plus a cache): `@functools.cache` on a recursive function. Often easier to write first, and a good way to check a bottom-up table.

**Pseudo-polynomial:** knapsack's O(n · W) looks polynomial, but W is a *number*
in the input, written in about log W bits. Doubling the number of bits squares
W. Running time measured against input *size* is what counts.

---

## 3. Divide and conquer in Python

- **Merge sort** (`algorithms/sorting.py`): T(n) = 2T(n/2) + O(n), so O(n log n) by the master theorem.
- **Binary search** (`algorithms/searching.py`): T(n) = T(n/2) + O(1), so O(log n).
- **Quickselect** (`problems/algorithms_course.py`): average T(n) = T(n/2) + O(n), so O(n). The course's median-of-medians pivot makes that the worst case too.

**Check a recurrence with timeit:** if you claim O(n log n), doubling n should a
little more than double the time. If it quadruples, something is O(n²), often a
hidden `list.pop(0)`, `in` on a list, or slicing inside a loop.

**Python slicing copies.** `merge_sort(a[:mid])` copies half the list. That's
fine for learning, but the course's analysis assumes index ranges, not copies.
The memory is O(n) per level either way, but say so if asked.

---

## 4. Graphs in Python

The standard representation is an **adjacency list** as a dict of lists:

```python
graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": [],
    "D": [],
}
# weighted:  {"A": [("B", 3), ("C", 1)], ...}
```

| Course topic | In this repo |
|---|---|
| DFS, explore, pre/post numbers | `structures/graph.py` `dfs` |
| BFS, shortest paths by edge count | `structures/graph.py` `bfs`, `shortest_path` |
| DAGs, topological sort | `problems/graphs.py` `can_finish` (Kahn's algorithm) |
| Connected components | `problems/graphs.py` `num_islands` (a grid is a graph) |
| Dijkstra | `problems/algorithms_course.py` `dijkstra` |
| MST, Kruskal, union-find | `problems/algorithms_course.py` `kruskal_mst_weight` |

**Dijkstra with `heapq`:** the textbook uses "decrease-key", which `heapq`
doesn't have. The Python approach is *lazy deletion*: push a new entry with the
better distance, and when you pop an entry that's out of date (the vertex is
already finished), skip it. Still O((V + E) log V).

**Union-find:** `find` with path compression and `union` by size or rank. Both
together make each operation nearly O(1). It's about 15 lines, and it's what
makes Kruskal fast.

---

## 5. Stretch exercises (no tests, on purpose)

Once everything in `problems/algorithms_course.py` passes, try these. Write
your own tests first, the way the rest of the repo does.

1. **Strongly connected components:** Kosaraju's algorithm (DFS on the reversed graph, then DFS in order of decreasing post number).
2. **Bellman-Ford:** shortest paths with negative edge weights, plus detecting a negative cycle.
3. **Floyd-Warshall:** all-pairs shortest paths with a 3D-to-2D table.
4. **Edit distance:** a close cousin of LCS.
5. **Chain matrix multiplication:** DP over intervals instead of prefixes.
6. **Max flow:** Ford-Fulkerson with BFS to find augmenting paths (Edmonds-Karp).
7. **Fast integer multiplication:** Karatsuba, checked against Python's built-in `*` on huge numbers.

For each one, also write down the runtime and *why*, the same way an exam
answer would.
