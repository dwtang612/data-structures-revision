import pytest

from algorithms.searching import binary_search, lower_bound


@pytest.mark.parametrize(
    "items, target, expected",
    [
        ([1, 3, 5, 7], 1, 0),
        ([1, 3, 5, 7], 5, 2),
        ([1, 3, 5, 7], 7, 3),
        ([1, 3, 5, 7], 4, -1),
        ([1, 3, 5, 7], 0, -1),
        ([1, 3, 5, 7], 8, -1),
        ([], 1, -1),
        ([5], 5, 0),
    ],
)
def test_binary_search(items, target, expected):
    assert binary_search(items, target) == expected


def test_binary_search_with_duplicates():
    items = [1, 2, 2, 2, 3]
    i = binary_search(items, 2)
    assert items[i] == 2


def test_binary_search_large():
    items = list(range(0, 10_000, 2))
    assert binary_search(items, 5000) == 2500
    assert binary_search(items, 5001) == -1


@pytest.mark.parametrize(
    "target, expected",
    [(0, 0), (1, 0), (2, 1), (3, 4), (5, 4), (6, 5)],
)
def test_lower_bound(target, expected):
    assert lower_bound([1, 2, 2, 2, 5], target) == expected


def test_lower_bound_empty():
    assert lower_bound([], 3) == 0
