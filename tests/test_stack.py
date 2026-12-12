import pytest

from structures.stack import Stack, is_balanced


def test_lifo_order():
    s = Stack()
    for value in [1, 2, 3]:
        s.push(value)
    assert len(s) == 3
    assert s.pop() == 3
    assert s.pop() == 2
    assert s.pop() == 1
    assert s.is_empty()


def test_peek_does_not_remove():
    s = Stack()
    s.push("a")
    assert s.peek() == "a"
    assert len(s) == 1


def test_empty_errors():
    s = Stack()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()


@pytest.mark.parametrize(
    "text, expected",
    [
        ("", True),
        ("()", True),
        ("([]{})", True),
        ("a(b[c]d)e", True),
        ("(]", False),
        ("([)]", False),
        ("((", False),
        ("))", False),
        ("}", False),
    ],
)
def test_is_balanced(text, expected):
    assert is_balanced(text) is expected
