"""
Pattern: DYNAMIC PROGRAMMING (DP). Break a problem into smaller versions of
itself, and store each small answer so you never compute it twice.

Two styles. Try both on climbing_stairs:
    Top-down:  write the plain recursive solution, then cache it.
               Look up  help(functools.cache) . Time the recursive version
               with and without @cache for n = 35 and see the difference.
    Bottom-up: fill a list from the smallest case up to n.

Python tools worth looking up for this file:
    help(functools.cache)   help(float)  (what is float("inf") useful for?)
"""


def climbing_stairs(n):
    """
    [Easy] You can climb 1 or 2 steps at a time. How many distinct ways are
    there to climb n steps?

        climbing_stairs(2) -> 2   (1+1, 2)
        climbing_stairs(3) -> 3   (1+1+1, 1+2, 2+1)

    Hint: to reach step n, your last move came from step n-1 or n-2.
    """
    raise NotImplementedError


def coin_change(coins, amount):
    """
    [Medium] Fewest coins that add up to amount, using unlimited coins of
    each value. Return -1 if it can't be done. amount 0 needs 0 coins.

        coin_change([1, 2, 5], 11) -> 3    (5 + 5 + 1)
        coin_change([2], 3)        -> -1

    Why does "always take the biggest coin" fail? Try coins [1, 3, 4] and
    amount 6. Then build a list best[0..amount] bottom-up.
    """
    raise NotImplementedError
