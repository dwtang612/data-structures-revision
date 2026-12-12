import copy

from problems.graphs import can_finish, num_islands


def test_num_islands():
    grid = [
        ["1", "1", "0", "0"],
        ["1", "0", "0", "1"],
        ["0", "0", "1", "1"],
    ]
    original = copy.deepcopy(grid)
    assert num_islands(grid) == 2
    assert grid == original  # must not modify the input


def test_num_islands_diagonal_does_not_connect():
    grid = [
        ["1", "0", "1"],
        ["0", "1", "0"],
        ["1", "0", "1"],
    ]
    assert num_islands(grid) == 5


def test_num_islands_edge_cases():
    assert num_islands([]) == 0
    assert num_islands([["0"]]) == 0
    assert num_islands([["1"]]) == 1


def test_can_finish():
    assert can_finish(2, [[1, 0]]) is True
    assert can_finish(2, [[1, 0], [0, 1]]) is False
    assert can_finish(3, []) is True
    assert can_finish(4, [[1, 0], [2, 1], [3, 2]]) is True
    assert can_finish(4, [[1, 0], [2, 1], [3, 2], [1, 3]]) is False
