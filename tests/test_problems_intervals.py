from problems.intervals import merge_intervals


def test_merge_intervals():
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]


def test_touching_intervals_merge():
    assert merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]


def test_unsorted_input_and_containment():
    assert merge_intervals([[5, 6], [1, 10], [2, 3]]) == [[1, 10]]


def test_edge_cases():
    assert merge_intervals([]) == []
    assert merge_intervals([[1, 2]]) == [[1, 2]]


def test_does_not_modify_input():
    intervals = [[2, 6], [1, 3]]
    merge_intervals(intervals)
    assert intervals == [[2, 6], [1, 3]]
