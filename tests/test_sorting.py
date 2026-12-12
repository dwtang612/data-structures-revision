import random

import pytest

from algorithms.sorting import insertion_sort, merge_sort, quick_sort

SORTS = [insertion_sort, merge_sort, quick_sort]
rng = random.Random(42)

CASES = [
    [],
    [1],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [3, 1, 2, 3, 1, 2],
    [-5, 0, 5, -10, 10],
    [rng.randint(-1000, 1000) for _ in range(500)],
    ["pear", "apple", "fig"],
]


@pytest.mark.parametrize("sort", SORTS)
@pytest.mark.parametrize("items", CASES)
def test_sorts_correctly(sort, items):
    assert sort(items) == sorted(items)


@pytest.mark.parametrize("sort", SORTS)
def test_does_not_modify_input(sort):
    items = [3, 1, 2]
    sort(items)
    assert items == [3, 1, 2]
