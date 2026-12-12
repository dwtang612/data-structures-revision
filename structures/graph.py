"""
Graph, stored as an adjacency list.

Each vertex maps to the list of vertices it connects to. You MAY use a dict
here (you built your own HashMap already, so you know what it's doing).

    directed=False: add_edge(a, b) connects a -> b AND b -> a.
    directed=True:  add_edge(a, b) connects a -> b only.

Order matters for the tests: neighbors come back in the order edges were added.

Traversals:
    BFS (breadth-first): visit all neighbors first, then their neighbors.
        Uses a QUEUE. Finds shortest paths in unweighted graphs.
    DFS (depth-first): go as deep as possible, then back up.
        Uses recursion (or an explicit STACK).
    The tests expect DFS in RECURSIVE order: visit the start, then fully
    explore its first neighbor, then its second neighbor, and so on.
    (If you use an explicit stack instead, think about what order to push.)

Target complexity: bfs, dfs, shortest_path are O(V + E).

Docs drill:
    Python's real queue is collections.deque. Read  help(collections.deque.popleft)
    and use deque in your bfs. (You built your own Queue, so now you've earned
    the shortcut.)
"""


class Graph:
    def __init__(self, directed=False):
        raise NotImplementedError

    def add_vertex(self, v):
        """Add v with no edges. Adding an existing vertex does nothing."""
        raise NotImplementedError

    def add_edge(self, a, b):
        """Connect a to b (and b to a if undirected). Adds missing vertices."""
        raise NotImplementedError

    def vertices(self):
        """All vertices, in the order they were first added."""
        raise NotImplementedError

    def neighbors(self, v):
        """Vertices connected from v, in insertion order. KeyError if v is unknown."""
        raise NotImplementedError

    def has_edge(self, a, b):
        raise NotImplementedError

    def bfs(self, start):
        """Return vertices in breadth-first order from start. KeyError if unknown."""
        raise NotImplementedError

    def dfs(self, start):
        """Return vertices in depth-first (recursive) order from start."""
        raise NotImplementedError

    def shortest_path(self, start, end):
        """
        Return the shortest path as a list of vertices from start to end,
        or None if end can't be reached. A path from a vertex to itself is [start].
        Hint: during BFS, remember each vertex's "parent", then walk backwards.
        """
        raise NotImplementedError
