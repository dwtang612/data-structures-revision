"""
Pattern: STACKS. Use a stack when you need to remember things and come back
to the most recent one first.

A "monotonic stack" keeps its items in increasing (or decreasing) order and
pops anything that breaks the order. It answers "what's the next bigger
item?" for every position in O(n).

Python tools worth looking up for this file:
    help(list.pop)   help(int)   help(enumerate)
"""


def daily_temperatures(temps):
    """
    [Medium] For each day, how many days until a warmer temperature?
    0 if it never gets warmer.

        daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73])
        -> [1, 1, 4, 2, 1, 1, 0, 0]

    Brute force is O(n^2). Get O(n) with a monotonic stack of indexes.
    """
    raise NotImplementedError


def eval_rpn(tokens):
    """
    [Medium] Evaluate an expression in Reverse Polish Notation, where the
    operator comes after its two operands. Tokens are integer strings or one
    of "+", "-", "*", "/". Division truncates toward zero (int(a / b)).

        eval_rpn(["2", "1", "+", "3", "*"])  -> 9      # (2 + 1) * 3
        eval_rpn(["4", "13", "5", "/", "+"]) -> 6      # 4 + (13 / 5)

    Careful: for "-" and "/", which popped value is on the left?
    """
    raise NotImplementedError
