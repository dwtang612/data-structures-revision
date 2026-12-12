"""
Pattern: GRAPHS. Many problems are graphs in disguise: a grid is a graph
(each cell connects to its 4 neighbors), and "task A must happen before
task B" is a directed graph.

Python tools worth looking up for this file:
    help(collections.deque)   help(collections.defaultdict)
"""


def num_islands(grid):
    """
    [Medium] grid is a list of lists of "1" (land) and "0" (water).
    An island is land connected up/down/left/right (not diagonally).
    Return the number of islands.

        num_islands([
            ["1", "1", "0", "0"],
            ["1", "0", "0", "1"],
            ["0", "0", "1", "1"],
        ]) -> 2

    For every unvisited land cell: count one island, then BFS or DFS to mark
    the whole island as visited. Don't modify the grid you were given.
    """
    raise NotImplementedError


def can_finish(num_courses, prerequisites):
    """
    [Medium] Courses are numbered 0..num_courses-1. Each pair [a, b] in
    prerequisites means "you must take b before a". Return True if you can
    finish every course.

        can_finish(2, [[1, 0]])          -> True    # take 0, then 1
        can_finish(2, [[1, 0], [0, 1]])  -> False   # each needs the other

    This is "does a directed graph have a cycle?" Look up "Kahn's algorithm"
    (topological sort): repeatedly take a course with no remaining
    prerequisites. If you get stuck before taking them all, there's a cycle.
    """
    raise NotImplementedError
