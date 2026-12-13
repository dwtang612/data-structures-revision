"""
Classic algorithms from a graduate algorithms course (DPV, Kleinberg-Tardos).

These are the standard textbook versions. On an algorithms exam you write them
as pseudocode and prove them correct. Writing them in real Python, with tests,
is a good check that you actually understand every step.
See notes/05-algorithms-course-to-python.md for how pseudocode maps to Python.

You may use the standard library (heapq, functools, and so on).
"""


def longest_increasing_subsequence(nums):
    """
    [DP] Length of the longest strictly increasing subsequence.
    A subsequence keeps the original order but can skip items.

        longest_increasing_subsequence([5, 7, 4, -3, 9, 1, 10, 4, 5, 8, 9, 3]) -> 6
        # -3, 1, 4, 5, 8, 9

    Target: O(n^2) with a DP table L[i] = length of the longest increasing
    subsequence that ENDS at index i.
    Stretch: there's an O(n log n) version using binary search (lower_bound).
    """
    raise NotImplementedError


def longest_common_subsequence(a, b):
    """
    [DP] Length of the longest subsequence that appears in both strings.

        longest_common_subsequence("BCDBCDA", "ABECBAB") -> 4   # "BCBA"

    Target: O(n * m) with a 2D table L[i][j] = LCS of the first i characters
    of a and the first j characters of b. Note the "+1" sizes: row 0 and
    column 0 stand for empty prefixes.
    """
    raise NotImplementedError


def knapsack_01(weights, values, capacity):
    """
    [DP] Each item can be taken at most once. Return the maximum total value
    with total weight <= capacity.

        knapsack_01([15, 12, 10, 5], [15, 10, 8, 1], 22) -> 18   # items 2 and 3

    Target: O(n * capacity). Compare with problems/dynamic_programming.py
    coin_change, where each coin can be reused. What changes in the table?
    (This running time is "pseudo-polynomial". Why isn't it polynomial?)
    """
    raise NotImplementedError


def quickselect(nums, k):
    """
    [Divide and conquer] Return the kth smallest value (k = 1 is the minimum),
    without sorting the whole list. Don't modify nums.

        quickselect([7, 2, 9, 4, 1], 2) -> 2

    Target: O(n) on average. Pick a pivot, split into less / equal / greater,
    and recurse into ONLY the part that contains position k. (The
    median-of-medians pivot makes it O(n) worst case. Random pivot is fine here.)
    """
    raise NotImplementedError


def dijkstra(graph, start):
    """
    [Graphs] Shortest distances from start in a graph with non-negative weights.

    graph is a dict: {vertex: [(neighbor, weight), ...]}.
    Return a dict {vertex: distance} for every vertex reachable from start.

        dijkstra({"A": [("B", 1), ("C", 4)], "B": [("C", 2)], "C": []}, "A")
        -> {"A": 0, "B": 1, "C": 3}

    Target: O((V + E) log V) with heapq. Python's heapq has no "decrease key":
    push a new (distance, vertex) entry instead, and when you pop an entry
    that's out of date, skip it.
    """
    raise NotImplementedError


def kruskal_mst_weight(n, edges):
    """
    [Graphs] Vertices are 0..n-1. edges is a list of (u, v, weight), undirected.
    Return the total weight of a minimum spanning tree, or None if the graph
    is not connected.

        kruskal_mst_weight(4, [(0, 1, 1), (1, 2, 2), (0, 2, 3), (2, 3, 4)]) -> 7

    Kruskal: sort edges by weight, take each edge unless it would make a cycle.
    "Would it make a cycle?" is answered by a union-find (disjoint set)
    structure: write find() with path compression and union() by rank or size.
    Target: O(E log E).
    """
    raise NotImplementedError
