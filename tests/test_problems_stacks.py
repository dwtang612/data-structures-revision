from problems.stacks import daily_temperatures, eval_rpn


def test_daily_temperatures():
    temps = [73, 74, 75, 71, 69, 72, 76, 73]
    assert daily_temperatures(temps) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 60, 90]) == [1, 1, 0]
    assert daily_temperatures([90, 60, 30]) == [0, 0, 0]
    assert daily_temperatures([]) == []


def test_eval_rpn():
    assert eval_rpn(["2", "1", "+", "3", "*"]) == 9
    assert eval_rpn(["4", "13", "5", "/", "+"]) == 6
    assert eval_rpn(["5", "8", "-"]) == -3
    assert eval_rpn(["7", "-2", "/"]) == -3  # truncates toward zero
    assert eval_rpn(["42"]) == 42
