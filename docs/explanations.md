# Explanations

**Read a section only after that exercise's tests pass.** Reading it first
turns a problem into a reading exercise, and you lose the part that sticks.

Each section explains the logic in plain English, with no code: the key idea,
**why it's correct**, where the running time comes from, common mistakes, and
other ways to solve it. After reading, try explaining the solution out loud as
if you were in an interview. If you can't, re-read your own code until you can.

Sections follow the stages in the README.

---

## Stage 1: Arrays and binary search

### DynamicArray

**Key idea:** keep more room than you need. When it runs out, get twice as much
and copy everything over.

**Why doubling works:** copying is expensive (O(n)), but doubling makes it rare.
After the copy at size n, you get n free appends before the next one. Spread the
cost of each copy over the appends it paid for, and every append averages out to
a constant amount of work. That's **amortized O(1)**. Growing by a fixed amount
(say +10) makes copies happen every 10 appends, and the total becomes O(n²).

**Insert shifts backwards** (from the end toward the gap) because shifting
forwards overwrites each item before you've moved it.

**Common mistakes:** confusing size (slots used) with capacity (slots available);
iterating over the whole block and yielding the unused `None` slots; growing
after the write instead of before it.

**Interview line:** "Python's `list.append` is amortized O(1) because the
underlying array grows geometrically, but inserting at the front is O(n) because
everything has to shift."

### binary_search

**Key idea:** keep a range that must contain the target if it exists anywhere.
Each step looks at the middle and throws away the half that can't contain it.

**Why it's correct:** the list is sorted, so if the middle value is too small,
everything to its left is too small too. The range always still contains the
target (if present), and it shrinks every step, so the loop ends. An empty range
means the target isn't there.

**Running time:** each step halves the range: about log₂(n) steps. A million
items takes about 20.

**Common mistakes:** `while lo < hi` with `hi = len - 1` skips checking the last
remaining item; `hi = mid` instead of `hi = mid - 1` can loop forever. Pick one
convention (both ends inclusive, or `hi` exclusive) and follow it everywhere.

### lower_bound

**Key idea:** binary search for a *position*, not a value: the first index whose
item is at least the target.

**Why `hi = mid` and not `mid - 1`:** if `items[mid] >= target`, then `mid` might
*be* the answer, so you can't throw it away. If `items[mid] < target`, the answer
is definitely after `mid`. `hi` starts at `len(items)` because "past the end" is
a valid answer. The loop stops when `lo == hi`, and that position is the answer.

**Why it matters:** this is the version of binary search that handles
duplicates and "where would this go?" questions. It's exactly `bisect_left`.

### search_rotated

**Key idea:** split at the middle. The rotation point can only be on one side,
so **at least one half is still in sorted order**. Check whether the target fits
inside that sorted half's range. If yes, search there; if no, search the other half.

**How to tell which half is sorted:** if `nums[lo] <= nums[mid]`, the left half
has no drop in it, so it's sorted. Otherwise the right half is.

**Running time:** O(log n), still halving every step.

**Common mistakes:** using `<` instead of `<=` when comparing `nums[lo]` and
`nums[mid]` (breaks when they're the same index); checking the target against
the wrong half's bounds. With duplicate values you can't always tell which half
is sorted, and the worst case drops to O(n).

### int_sqrt

**Key idea:** binary search on the **answer**, not on a list. The question "is
x * x <= n?" is true for every x up to the answer and false after it. Find the
last x where it's true.

**Why round the middle up:** when `lo` and `hi` are next to each other and you
set `lo = mid`, rounding down makes `mid == lo` forever. Rounding up guarantees
progress.

**The bigger lesson:** any time the answer is a number and you can check "is the
answer at least x?", binary search works, even with no list in sight. Newton's
method is the faster alternative.

---

## Stage 2: Linked lists

### LinkedList

**Key idea:** nodes that point to the next node. No shifting ever, because
inserting or removing is just changing a pointer.

**The invariants to keep true after every method:**
- `head` is `None` exactly when `tail` is `None`, exactly when size is 0.
- `tail.next` is always `None`.

Most bugs break one of these. Removing the last node and forgetting to move
`tail` back is the classic one (the test `test_remove_tail_then_push_back`
catches it).

**Why keep a tail:** without it, `push_back` has to walk the whole list: O(n).
With it, O(1).

**Reverse:** walk once, turning each `next` arrow around. You need three
variables because the moment you reverse a node's arrow, you lose the way
forward, so save it first.

**Trade-off vs an array:** O(1) inserts and removes at known positions, but O(n)
to reach position i, and worse cache performance in practice.

### has_cycle

**Key idea:** Floyd's tortoise and hare. One pointer moves one step, the other
moves two.

**Why they must meet if there's a cycle:** once both pointers are inside the
loop, the fast one gains exactly one step on the slow one per move. The gap
shrinks by one each time, so it must hit zero. If there's no cycle, the fast
pointer simply reaches the end.

**Running time:** O(n), with O(1) memory. The simpler alternative, a set of
visited nodes, is also O(n) but uses O(n) memory.

**Common mistake:** comparing with `==` instead of `is`. You care whether it's
the same node object, not whether two nodes hold equal values.

**Follow-up you might get asked:** find where the cycle starts. (Reset one
pointer to the head and move both one step at a time; they meet at the start.)

### middle_node

**Key idea:** the fast pointer travels twice as far as the slow one. When fast
reaches the end, slow has gone half the distance.

**Why `while fast and fast.next`:** it stops safely for both even and odd
lengths, and with this exact condition slow lands on the second middle of an
even-length list.

### merge_sorted

**Key idea:** compare the two front nodes, attach the smaller one, move forward
in that list. When one list runs out, attach the rest of the other in one step.

**Why the dummy node:** without it, the first node is a special case (there's no
"previous" node to attach to). A dummy gives you a fixed starting point, and the
real head is `dummy.next`.

**Running time:** O(n + m), O(1) extra memory, since you re-link existing nodes.
This is the same merge step that makes merge sort work.

---

## Stage 3: Stacks and queues

### Stack and is_balanced

**Key idea:** brackets nest. The most recently opened bracket must be the next
one closed, which is exactly "last in, first out".

**The three ways to fail:**
1. A closer that doesn't match the opener on top: `"(]"`.
2. A closer when the stack is empty: `"))"`.
3. Openers left over at the end: `"(("`.

Miss any one check and a test fails.

**Running time:** O(n), one push or pop per bracket.

### daily_temperatures

**Key idea:** keep a stack of days still **waiting** for a warmer day. Each new
day answers every waiting day that's colder than it.

**Why the stack stays in decreasing order:** any colder day gets popped the
moment a warmer one arrives. So what's left is always decreasing from bottom to
top, which is why it's called a monotonic stack.

**Why it's O(n) despite a loop inside a loop:** every index is pushed once and
popped at most once. The inner `while` can't do more than n pops in total across
the whole run.

**Why the first warmer day is the right answer:** days are processed in order,
so the first day to pop you is the nearest warmer one.

### eval_rpn

**Key idea:** in postfix notation, an operator's two inputs are always the two
most recent values. A stack holds exactly those.

**The order trap:** the first value you pop is the **right** side. For `5 8 -`,
pop 8, then pop 5, and compute 5 - 8.

**Division:** "truncate toward zero" means `int(a / b)`. Python's `//` rounds
toward negative infinity, so `7 // -2` is -4 but the answer here is -3.

### Queue

**Key idea:** `list.pop(0)` shifts every remaining item, which is O(n). Avoid
shifting entirely.

**Two-stack version, why it's amortized O(1):** items go into the "in" stack.
When you need to dequeue and "out" is empty, pour everything from "in" into
"out", which reverses the order so the oldest item is on top. Each item gets
moved exactly once in its life, so the total work is O(n) for n operations.

**Linked version:** head and tail pointers, enqueue at the tail, dequeue at the
head. Always O(1), no amortizing needed.

**In practice:** `collections.deque`.

---

## Stage 4: Hashing

### HashMap

**Key idea:** turn the key into a number (`hash`), use that to pick a bucket,
and only search that one small bucket.

**Why it's O(1) on average:** the average bucket size equals the **load factor**
(items / buckets). Keeping it at or below 0.75 means buckets stay tiny no matter
how many items you store. Resizing doubles the bucket count, so like the dynamic
array, it's amortized O(1).

**Worst case is O(n):** if every key lands in the same bucket (the `SameHash`
test), lookups become a linear scan. Good hash functions make this very unlikely.

**Why keys must be immutable:** the bucket is chosen from the key's hash at
insert time. If the key changed afterwards, its hash would change and you'd look
in the wrong bucket forever. That's why lists can't be dict keys but tuples can.

**Rule:** objects that are equal (`==`) must have equal hashes.

**Common mistakes:** creating buckets with `[[]] * n` (one bucket shared n times);
appending a duplicate key instead of updating it; using `get(key) is not None`
to mean "present" (breaks when the value is `None`).

**Fun fact:** Python's real dict uses *open addressing* (probing for the next
free slot in one big array) rather than chaining, but the big-O story is the same.

### two_sum

**Key idea:** for each number, the partner you need is `target - number`. Ask
"have I already seen it?" in O(1) with a dict from value to index.

**Why check before storing:** it stops a number from pairing with itself, and it
handles duplicates like `[3, 3]` with target 6 correctly.

**Running time:** O(n) time, O(n) memory, versus O(n²) and O(1) for checking
every pair. This trade is the whole lesson.

### contains_duplicate

**Key idea:** a set can't hold duplicates, so compare `len(set(nums))` with
`len(nums)`. Or stop early the moment you see something twice.

**Alternatives:** sort and compare neighbors, O(n log n) time but no extra set.

### group_anagrams

**Key idea:** find a **canonical form**: something you compute from a word that
comes out identical for all its anagrams and different for everything else. Then
group by it with a dict.

**Two canonical forms:** the sorted letters (`"eat"` becomes `"aet"`), costing
O(k log k) per word; or a count of each letter a to z, as a tuple, costing O(k).

**The bigger lesson:** "group things that are equivalent" usually means "find a
key that captures the equivalence".

### is_palindrome

**Key idea:** compare from both ends moving inward, skipping anything that isn't
a letter or digit.

**Why two pointers beat building a cleaned copy:** same O(n) time, but O(1)
memory instead of O(n).

### pair_sum_sorted

**Key idea:** start at both ends. Too small? Move left forward. Too big? Move
right backward.

**Why moving a pointer never skips the answer:** if `nums[left] + nums[right]` is
too small, then `nums[left]` plus *anything* still in range is also too small,
because `nums[right]` is the biggest value left. So `nums[left]` can't be in any
answer and can be discarded safely. The same logic, mirrored, applies to `right`.
Each step discards one candidate, so it's O(n).

This "prove you can discard it" argument is exactly what an algorithms course
means by a correctness proof.

### longest_unique_substring

**Key idea:** a sliding window that always contains no repeats. Grow the right
edge one character at a time. When the new character is already in the window,
jump the left edge just past its previous position.

**Why the "is it inside the window?" check:** in `"abba"`, when the second `a`
arrives, its previous position is *before* the current window. Jumping back to it
would move the left edge backwards. The left edge must never move left.

**Running time:** O(n). Each character is added once and the left edge only
moves forward.

---

## Stage 5: Sorting

### insertion_sort

**Key idea:** keep the front of the list sorted. Take the next item and slide it
left into place.

**Invariant:** after step i, the first i + 1 items are sorted.

**Running time:** O(n²) in the worst case (reverse order), but O(n) on nearly
sorted data, because each item barely moves. That's why real sorting algorithms
(like Python's Timsort) use insertion sort on small or nearly sorted pieces.

**Stable:** equal items keep their original order.

### merge_sort

**Key idea:** split in half, sort each half, merge.

**Running time:** there are about log n levels of splitting, and each level does
O(n) merging work in total, so O(n log n) every time, best or worst. As a
recurrence: T(n) = 2T(n/2) + O(n).

**Trade-offs:** stable (if the merge takes from the left half on ties); uses O(n)
extra memory; predictable.

### quick_sort

**Key idea:** pick a pivot, split into less, equal and greater, sort the outer
two.

**Why the pivot matters:** a pivot near the median splits the work in half, so
O(n log n). A terrible pivot (the smallest item every time) peels off one item
per level, so O(n²), and the recursion gets n levels deep. Picking the first item
on an already sorted list does exactly that. Middle or random pivots avoid it in
practice.

**Why the "equal" group:** with many duplicates, a two-way split keeps pushing
the duplicates down, which can degrade to O(n²). Three groups finish them in one
step.

**In practice:** the list-comprehension version is clear but uses extra memory.
Real quicksort partitions in place.

**What timeit should show you:** insertion sort is terrible on random data and
excellent on sorted data. Merge sort barely cares. Python's built-in `sorted` is
much faster than all three because it's written in C and adapts to existing order.

### merge_intervals

**Key idea:** sort by start time. After that, an interval can only overlap the
**most recent** merged interval, never an earlier one.

**Why:** everything earlier in the output ends before the most recent one starts.
Since starts only increase, nothing new can reach back to them.

**Common mistake:** setting the merged end to the new interval's end instead of
the **larger** of the two ends. `[1, 10]` then `[2, 3]` must stay `[1, 10]`.

**Running time:** O(n log n) for the sort, then O(n) for one pass.

---

## Stage 6: Trees and heaps

### BinarySearchTree

**Key idea:** every node's left subtree is smaller and its right subtree is
bigger, so each comparison throws away one side.

**Why inorder gives sorted output:** visiting left subtree, then the node, then
the right subtree means everything smaller comes out before the node and
everything bigger after it, at every level.

**Running time depends on height:** O(log n) when balanced, O(n) when it's a
straight line, which happens with sorted inserts. That's why AVL and red-black
trees exist, and why `test_height_degenerate` is there.

**Remove with two children, why the successor works:** the smallest value in the
right subtree is bigger than everything on the left and smaller than everything
else on the right. So it can take the removed node's place without breaking the
ordering rule. And it has no left child (otherwise it wouldn't be the smallest),
so removing it from its old spot is one of the easy cases.

### MinHeap

**Key idea:** a heap only promises that each parent is at most its children. That
is much weaker than fully sorted, and that's why it's cheaper to maintain.

**Why a flat list works:** the tree is always filled level by level, left to
right, so every node's position follows from simple index math. No pointers needed.

**Why push and pop are O(log n):** the tree is always complete, so its height is
about log₂(n). Sifting moves an item at most one level per step.

**Why pop moves the *last* item to the top:** that keeps the tree complete. Then
sifting down restores the parent rule.

**Bonus fact:** turning an existing list into a heap (`heapq.heapify`) is O(n),
not O(n log n), because most nodes sit near the bottom and barely move.

### kth_largest

**Key idea:** keep a min-heap of the k largest values seen so far. Its top is the
smallest of those k, which is the kth largest.

**Why a *min*-heap for "largest":** you want to throw out the smallest of your
current top k whenever something bigger shows up, and a min-heap gives you that
one in O(1).

**Running time:** O(n log k), better than sorting's O(n log n) when k is small.
Quickselect gets O(n) on average.

### top_k_frequent

**Key idea:** two steps. Count with a dict or `Counter`, O(n). Then take the k
largest counts, which is kth_largest again.

**Alternative:** bucket sort by frequency. No count can exceed n, so make n + 1
buckets and walk from the top. O(n) total.

---

## Stage 7: Graphs

### Graph

**Adjacency list vs matrix:** a list uses O(V + E) memory and makes "visit every
neighbor" efficient. A V by V matrix uses O(V²) but answers "is there an edge?"
in O(1). Most real graphs are sparse, so lists win.

**BFS** explores in layers: everything 1 edge away, then 2, and so on. The first
time BFS reaches a vertex is therefore by the fewest edges, which is why it finds
shortest paths in unweighted graphs.

**Mark as seen when you *add* to the queue,** not when you remove. Otherwise the
same vertex can be added several times by different neighbors.

**DFS** goes as deep as possible, then backs up. It's the basis for cycle
detection, topological order and connected components.

**Running time:** O(V + E) for both. Every vertex is visited once and every edge
is looked at once (twice if undirected).

**shortest_path:** each vertex remembers which vertex discovered it. Following
those links from the end back to the start, then reversing, gives the path.

### num_islands

**Key idea:** the grid is a graph. Each land cell connects to its land neighbors
up, down, left and right. An island is a connected component. Scan every cell;
each unvisited land cell starts a new island, then a BFS or DFS marks the whole
island as visited.

**Running time:** O(rows × columns). Each cell is visited a constant number of times.

**Common mistakes:** counting diagonals as connected; reading outside the grid;
recursive DFS hitting Python's recursion limit on a huge island (BFS avoids that).

### can_finish

**Key idea:** "can I take every course?" is the same as "does this directed graph
have no cycle?" A cycle means courses that each wait on the other forever.

**Why Kahn's algorithm works:** a course with no remaining prerequisites can
always be taken right now. Taking it removes it from the others' requirements.
If there's no cycle, this always finds another course to take until you're done.
Courses in a cycle never get down to zero prerequisites, so if you stop before
taking them all, there's a cycle.

**Running time:** O(V + E).

**Alternative:** DFS with three states (unvisited, in progress, done). Reaching
an "in progress" vertex again means you've found a cycle.

---

## Stage 8: Dynamic programming and the algorithms course

### climbing_stairs

**Key idea:** your last move into step n came from step n - 1 or step n - 2. So
ways(n) = ways(n - 1) + ways(n - 2). That's the Fibonacci sequence.

**Why plain recursion is so slow:** it recomputes the same steps over and over.
ways(n - 2) gets computed inside ways(n - 1) *and* directly, and that doubling
repeats at every level, so it grows exponentially. Storing each answer once
(DP) makes it O(n), and since you only need the last two values, O(1) memory.

### coin_change

**Key idea:** the best way to make amount x uses some coin c last, so it costs
1 + the best way to make x - c. Try every coin and take the minimum.

**Why greedy fails:** with coins [1, 3, 4] and amount 6, taking the biggest coin
first gives 4 + 1 + 1 (three coins), but 3 + 3 is two. Greedy only works for
specially designed coin systems.

**Impossible amounts:** start every entry at infinity. If it's still infinity at
the end, no combination works.

**Running time:** O(amount × number of coins). That's pseudo-polynomial: it
depends on the *value* of amount, not just how many digits it has.

### longest_increasing_subsequence

**Key idea:** define the subproblem as "the longest increasing subsequence that
**ends at** index i". Then each L[i] extends the best L[j] from an earlier, smaller
value. The answer is the maximum over all i, not the last entry.

**Why "ends at" is the trick:** "the best answer within the first i items"
doesn't tell you what the last value is, so you can't tell whether a new item
can extend it. Fixing the end fixes the last value.

**Running time:** O(n²). The O(n log n) version keeps, for each length, the
smallest possible last value, and uses lower_bound to update it.

### longest_common_subsequence

**Key idea:** look at the last character of each prefix. If they match, that
character can end the common subsequence: 1 + the answer without both. If they
don't match, at least one of them isn't in the answer, so take the better of
dropping one or the other.

**Why the table has an extra row and column:** index 0 means "empty prefix", and
the LCS with an empty string is 0. It removes every special case at the edges.

**Running time:** O(n × m) time and memory. You can cut memory to two rows if you
only need the length.

### knapsack_01

**Key idea:** for each item, either skip it or take it (if it fits). Best value
with the first i items and capacity c is the better of those two choices.

**Why loop capacity downward in the one-row version:** going down means
`K[c - weight]` still holds the value from *before* this item was considered,
so the item can only be used once. Going up lets an item be used again, which is
the unlimited version (like coin_change).

**Running time:** O(n × capacity), pseudo-polynomial. 0/1 knapsack is NP-hard
in general, so no truly polynomial algorithm is known.

### quickselect

**Key idea:** partition around a pivot like quicksort, but only recurse into the
**one** side that contains position k.

**Why O(n) on average:** a typical pivot cuts the work roughly in half each
time, and n + n/2 + n/4 + ... adds up to about 2n. Quicksort is O(n log n)
because it recurses into both sides.

**Worst case:** O(n²) with consistently bad pivots. Median-of-medians picks a
guaranteed decent pivot and makes the worst case O(n). It's the algorithm
behind "linear-time median" in an algorithms course.

### dijkstra

**Key idea:** always finalize the unfinished vertex with the smallest known
distance, then use it to improve its neighbors.

**Why that greedy choice is safe:** any other route to that vertex has to leave
the finished vertices through some other unfinished vertex. That vertex is
already at least as far away (otherwise you'd have picked it instead), and with
no negative edges, the rest of the route can only add distance. So the smallest
known distance can't be beaten later.

**Why it breaks with negative edges:** a negative edge *can* make a longer
detour cheaper after you've already finalized a vertex. Bellman-Ford handles
negative edges, in O(V × E).

**Lazy deletion:** instead of updating an entry inside the heap, push a new one
and skip stale entries when they come out. Still O((V + E) log V).

### kruskal_mst_weight

**Key idea:** sort edges from lightest to heaviest. Take each edge unless it
connects two vertices that are already connected.

**Why it's correct (the cut property):** split the vertices into any two groups.
The lightest edge crossing between the groups is always safe to include in some
minimum spanning tree. Each edge Kruskal takes is the lightest edge connecting
two separate components, which is exactly that.

**Why union-find:** "are these two already connected?" has to be fast because
it's asked once per edge. With path compression and union by size, each check is
nearly O(1).

**Running time:** O(E log E), dominated by sorting the edges.

**Disconnected graphs:** a spanning tree on n vertices has exactly n - 1 edges.
Fewer at the end means some vertex was never reached.
