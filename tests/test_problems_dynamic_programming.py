import pytest

from problems.dynamic_programming import climbing_stairs, coin_change


@pytest.mark.parametrize("n, expected", [(1, 1), (2, 2), (3, 3), (4, 5), (5, 8), (10, 89)])
def test_climbing_stairs(n, expected):
    assert climbing_stairs(n) == expected


def test_climbing_stairs_is_fast():
    # A plain recursive solution won't finish this. A DP one is instant.
    assert climbing_stairs(80) == 37889062373143906


@pytest.mark.parametrize(
    "coins, amount, expected",
    [
        ([1, 2, 5], 11, 3),
        ([2], 3, -1),
        ([1], 0, 0),
        ([1, 3, 4], 6, 2),  # greedy (4 + 1 + 1) gets 3, the answer is 3 + 3
        ([186, 419, 83, 408], 6249, 20),
    ],
)
def test_coin_change(coins, amount, expected):
    assert coin_change(coins, amount) == expected
