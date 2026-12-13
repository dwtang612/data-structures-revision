import random

import pytest

from problems.algorithms_course import (
    dijkstra,
    knapsack_01,
    kruskal_mst_weight,
    longest_common_subsequence,
    longest_increasing_subsequence,
    quickselect,
)


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([5, 7, 4, -3, 9, 1, 10, 4, 5, 8, 9, 3], 6),
        ([], 0),
        ([1], 1),
        ([3, 3, 3], 1),  # strictly increasing: equal values don't count
        ([1, 2, 3, 4], 4),
        ([4, 3, 2, 1], 1),
    ],
)
def test_lis(nums, expected):
    assert longest_increasing_subsequence(nums) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        ("BCDBCDA", "ABECBAB", 4),
        ("", "ABC", 0),
        ("ABC", "ABC", 3),
        ("ABC", "XYZ", 0),
        ("AGGTAB", "GXTXAYB", 4),
    ],
)
def test_lcs(a, b, expected):
    assert longest_common_subsequence(a, b) == expected


def test_knapsack():
    assert knapsack_01([15, 12, 10, 5], [15, 10, 8, 1], 22) == 18
    assert knapsack_01([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert knapsack_01([5], [10], 4) == 0
    assert knapsack_01([], [], 10) == 0


def test_knapsack_items_not_reused():
    # Unlimited copies would give 3 x 10 = 30. Each item at most once gives 10.
    assert knapsack_01([1], [10], 3) == 10


def test_quickselect():
    assert quickselect([7, 2, 9, 4, 1], 1) == 1
    assert quickselect([7, 2, 9, 4, 1], 2) == 2
    assert quickselect([7, 2, 9, 4, 1], 5) == 9
    assert quickselect([3, 3, 1, 3], 3) == 3


def test_quickselect_matches_sorting_and_keeps_input():
    rng = random.Random(7)
    nums = [rng.randint(-100, 100) for _ in range(301)]
    original = list(nums)
    assert quickselect(nums, 151) == sorted(nums)[150]  # the median
    assert nums == original


def test_dijkstra():
    graph = {"A": [("B", 1), ("C", 4)], "B": [("C", 2)], "C": []}
    assert dijkstra(graph, "A") == {"A": 0, "B": 1, "C": 3}


def test_dijkstra_longer_path_can_be_shorter():
    graph = {
        "S": [("A", 10), ("B", 1)],
        "B": [("C", 1)],
        "C": [("A", 1)],
        "A": [("D", 1)],
        "D": [],
        "Z": [("S", 1)],  # not reachable from S
    }
    assert dijkstra(graph, "S") == {"S": 0, "B": 1, "C": 2, "A": 3, "D": 4}


def test_kruskal():
    assert kruskal_mst_weight(4, [(0, 1, 1), (1, 2, 2), (0, 2, 3), (2, 3, 4)]) == 7
    assert kruskal_mst_weight(1, []) == 0


def test_kruskal_disconnected():
    assert kruskal_mst_weight(4, [(0, 1, 1), (2, 3, 1)]) is None


def test_kruskal_classic():
    edges = [
        (0, 1, 4), (0, 7, 8), (1, 2, 8), (1, 7, 11), (2, 3, 7),
        (2, 8, 2), (2, 5, 4), (3, 4, 9), (3, 5, 14), (4, 5, 10),
        (5, 6, 2), (6, 7, 1), (6, 8, 6), (7, 8, 7),
    ]
    assert kruskal_mst_weight(9, edges) == 37
