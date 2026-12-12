import pytest

from problems.binary_search import int_sqrt, search_rotated


@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 4, 0),
        ([4, 5, 6, 7, 0, 1, 2], 2, 6),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([1, 2, 3, 4, 5], 4, 3),
        ([1], 0, -1),
        ([], 5, -1),
    ],
)
def test_search_rotated(nums, target, expected):
    assert search_rotated(nums, target) == expected


@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 15, 16, 17, 99, 100, 2_147_395_599])
def test_int_sqrt(n):
    root = int_sqrt(n)
    assert root * root <= n < (root + 1) * (root + 1)
