# Hints

Stuck for more than 20 minutes? Read **one** hint, then go back and try again.
Only read the next hint if you're still stuck.

Being stuck is the exercise. Don't read these just to check your work: the tests
already do that.

---

## Data structures

### DynamicArray
1. Keep three things: the block (`self._data`), how many slots it has (`self._capacity`), and how many are used (`self._size`).
2. `insert` shifts items right. Loop **backwards** from the end, or you'll overwrite items before moving them.
3. `append(value)` is just `insert(len(self), value)`.

### LinkedList
1. Empty list: `self._head` and `self._tail` are both `None`. Write down what both should be after each operation, for a list of size 0, 1 and 2.
2. `remove` needs to know the node **before** the one you're removing. Walk with two variables: `prev` and `current`.
3. `reverse`: walk once, flipping each `next` pointer to point backwards. You need three variables: `prev`, `current`, and the saved `next`. The old head becomes the new tail.

### Stack / is_balanced
1. Push every opening bracket. On a closing bracket, what should be on top of the stack?
2. Map each closer to its opener: `{")": "(", "]": "[", "}": "{"}`.
3. At the end, the stack must be empty. `"(("` fails that check.

### Queue
1. Two stacks: always push onto `in`. When `out` is empty and you need to dequeue, pop **everything** from `in` onto `out`. That reverses the order.
2. Each item moves from `in` to `out` at most once. That's why it's O(1) amortized.

### HashMap
1. Buckets: `[[] for _ in range(capacity)]`. Why not `[[]] * capacity`? Try both in the REPL, append to one bucket, and print.
2. `put` must check the bucket for the key first. Update it if found, append `(key, value)` if not.
3. Resizing: collect every pair, make a new bucket list twice as big, and re-insert each pair. Each key's index changes because `% capacity` changed.
4. For `__contains__` and `get` with `None` values: you can't use `get(key) is not None`. Make a unique "missing" marker: `_MISSING = object()`.

### BinarySearchTree
1. `insert` and `contains` follow the same path: go left if smaller, right if bigger.
2. `height` is one line with recursion: an empty tree is 0, otherwise 1 + the taller side.
3. `remove` is easiest recursively: write `_remove(node, value)` that returns the new root of that subtree, and do `node.left = self._remove(node.left, value)`.

### MinHeap
1. `push`: append, then compare with the parent at `(i - 1) // 2`. Swap and repeat while smaller.
2. `pop`: save `self._data[0]`, move the last item to index 0, then sift down. Handle a heap of size 1 separately.
3. Sift down: find the smaller of the two children (they might not exist: check the indexes against the length).

### Graph
1. Store `self._adj = {}` mapping each vertex to a list. A dict keeps insertion order, which gives you `vertices()` for free.
2. BFS: a queue plus a `seen` set. Mark a vertex seen when you **add** it to the queue, not when you take it out, or it can be added twice.
3. Recursive DFS: a helper `visit(v)` that marks v, records it, then calls `visit` on each unseen neighbor.
4. `shortest_path`: in BFS, store `parent[neighbor] = current`. When you reach `end`, follow parents back to `start` and reverse.

---

## Algorithms

### binary_search / lower_bound
1. `binary_search`: `lo, hi = 0, len(items) - 1`, loop `while lo <= hi`. Move `lo = mid + 1` or `hi = mid - 1`.
2. `lower_bound`: `lo, hi = 0, len(items)` (note: not `- 1`). Loop `while lo < hi`. If `items[mid] < target`, the answer is to the right: `lo = mid + 1`. Otherwise `mid` might BE the answer: `hi = mid`.

### Sorting
1. `insertion_sort`: make a copy first. For each index i, save `items[i]`, slide bigger items one to the right, drop it in the gap.
2. `merge_sort` base case: a list of 0 or 1 items is already sorted.
3. `merge`: two indexes, one per list. Take the smaller front item each time. When one list runs out, add the rest of the other.
4. `quick_sort`: three list comprehensions (less, equal, greater than the pivot). Using the middle item as the pivot avoids the worst case on sorted input.

---

## Problems

### two_sum
1. For each number, what other number would you need? Have you seen it already?
2. Store `seen[number] = index` as you go. Check before you store.

### contains_duplicate
1. A set can't hold duplicates. Compare sizes.

### group_anagrams
1. `"".join(sorted("eat"))` is `"aet"`, and so is `"tea"` and `"ate"`.
2. `collections.defaultdict(list)` saves you from checking whether a key exists.

### is_palindrome
1. Pointers at both ends. Skip anything where `.isalnum()` is False. Compare with `.lower()`.

### pair_sum_sorted
1. Sum too small? Only moving the left pointer right can make it bigger. Too big? Move the right pointer left.

### longest_unique_substring
1. Track the last index you saw each character at.
2. When you see a repeat inside the current window, jump `left` to just past the previous occurrence. Never move `left` backwards (test: `"abba"`).

### daily_temperatures
1. Keep a stack of indexes of days still waiting for a warmer day.
2. For each new day, pop every waiting day that's colder than today. Today answers them all.

### eval_rpn
1. Numbers go on the stack. An operator pops two: the **first** pop is the right side.
2. Division: `int(a / b)` truncates toward zero. `a // b` rounds down, which is different for negatives. Try both in the REPL with `7` and `-2`.

### search_rotated
1. Compare `nums[lo]` and `nums[mid]`. If `nums[lo] <= nums[mid]`, the left half is sorted.
2. If target is within that sorted half's range, search there. Otherwise, search the other half.

### int_sqrt
1. You're looking for the **largest** x where `x * x <= n`.
2. Use `mid = (lo + hi + 1) // 2` (rounding up) so the loop can't get stuck when `lo` and `hi` are next to each other.

### has_cycle / middle_node
1. `while fast and fast.next:` keeps you from running off the end.
2. Compare nodes with `is`, not `==`.

### merge_sorted
1. Start with `dummy = Node(None)` and a `tail` pointing at it. Attach the smaller front node to `tail.next`. Return `dummy.next`.

### kth_largest
1. Keep a min-heap. Push every number. If the heap grows past k, pop the smallest. What's left on top?

### top_k_frequent
1. Count with `Counter`. Then you need the k biggest counts: that's a heap problem again.

### num_islands
1. Keep a `seen` set of `(row, col)` instead of changing the grid.
2. Neighbor directions: `[(1, 0), (-1, 0), (0, 1), (0, -1)]`. Check bounds before reading the grid.

### can_finish
1. Count how many prerequisites each course still has (its "in-degree").
2. Start a queue with every course that has 0. Each time you take one, decrease the count for the courses that depend on it.
3. If you took all `num_courses`, return True.

### merge_intervals
1. Sort by start. Then for each interval: if it starts at or before the last merged interval's end, extend that end. Otherwise start a new one.
2. Build new `[start, end]` lists so you don't change the input.

### climbing_stairs
1. `ways(n) = ways(n - 1) + ways(n - 2)`. Look familiar? You only ever need the last two values.

### coin_change
1. `best[x]` = fewest coins to make x. `best[0] = 0`. Fill the rest with `float("inf")`.
2. For each amount x and each coin c <= x: `best[x] = min(best[x], best[x - c] + 1)`.

---

## Algorithms course classics

### longest_increasing_subsequence
1. `L[i]` = length of the longest increasing subsequence that ends exactly at index i. Every `L[i]` starts at 1.
2. For each i, look at every earlier j with `nums[j] < nums[i]`: you can extend that one. The answer is the largest `L[i]` anywhere, not `L[n-1]`.
3. O(n log n) stretch: keep `tails[k]` = smallest possible last value of an increasing subsequence of length k+1. For each number, `lower_bound` tells you which entry to replace.

### longest_common_subsequence
1. Table of size `(len(a) + 1) x (len(b) + 1)`. Row 0 and column 0 are all 0 (an empty string has nothing in common).
2. If `a[i-1] == b[j-1]`, extend the diagonal: `L[i-1][j-1] + 1`. Otherwise take the better of dropping one character: `max(L[i-1][j], L[i][j-1])`.
3. Note the `- 1`: table index i means "the first i characters", which ends at string index i - 1.

### knapsack_01
1. `K[i][c]` = best value using only the first i items with capacity c. For item i, either skip it or take it (if it fits).
2. One-row version: loop capacity **downwards** from `capacity` to the item's weight. Looping upwards would let you take the same item twice, which is coin_change's rule.

### quickselect
1. Split around a pivot into less, equal and greater lists. Compare k with `len(less)` and `len(less) + len(equal)` to see which part holds the answer.
2. When you go into `greater`, k shrinks by everything you skipped.

### dijkstra
1. Start with `dist = {start: 0}` and a heap with `(0, start)`.
2. Pop the smallest. If you've already finished that vertex, skip it (that's the lazy deletion). Otherwise, try to improve each neighbor's distance and push the improved ones.

### kruskal_mst_weight
1. `parent = list(range(n))`. `find(x)` follows parents up to the root. Two vertices are already connected if they have the same root.
2. Path compression: while walking up, point nodes closer to the root (`parent[x] = parent[parent[x]]`).
3. Count the edges you take. A spanning tree on n vertices has exactly n - 1 edges; fewer means the graph wasn't connected.
