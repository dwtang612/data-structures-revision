import pytest

from structures.linked_list import LinkedList


def make(*values):
    ll = LinkedList()
    for value in values:
        ll.push_back(value)
    return ll


def test_starts_empty():
    ll = LinkedList()
    assert len(ll) == 0
    assert ll.is_empty()
    assert list(ll) == []


def test_push_front():
    ll = LinkedList()
    ll.push_front(1)
    ll.push_front(2)
    ll.push_front(3)
    assert list(ll) == [3, 2, 1]
    assert len(ll) == 3


def test_push_back():
    assert list(make(1, 2, 3)) == [1, 2, 3]


def test_mixed_pushes():
    ll = LinkedList()
    ll.push_back(2)
    ll.push_front(1)
    ll.push_back(3)
    assert list(ll) == [1, 2, 3]


def test_pop_front():
    ll = make(1, 2)
    assert ll.pop_front() == 1
    assert ll.pop_front() == 2
    assert ll.is_empty()


def test_pop_front_empty():
    with pytest.raises(IndexError):
        LinkedList().pop_front()


def test_push_back_after_emptying():
    # Catches a stale tail pointer.
    ll = make(1)
    ll.pop_front()
    ll.push_back(2)
    assert list(ll) == [2]


def test_contains():
    ll = make(1, 2, 3)
    assert 2 in ll
    assert 9 not in ll


def test_remove_head_middle_tail():
    ll = make(1, 2, 3, 4)
    assert ll.remove(1) is True
    assert list(ll) == [2, 3, 4]
    assert ll.remove(3) is True
    assert list(ll) == [2, 4]
    assert ll.remove(4) is True
    assert list(ll) == [2]
    assert len(ll) == 1


def test_remove_missing():
    ll = make(1, 2)
    assert ll.remove(9) is False
    assert list(ll) == [1, 2]


def test_remove_tail_then_push_back():
    # Catches forgetting to update the tail in remove().
    ll = make(1, 2, 3)
    ll.remove(3)
    ll.push_back(4)
    assert list(ll) == [1, 2, 4]


def test_remove_only_first_match():
    ll = make(1, 2, 1)
    ll.remove(1)
    assert list(ll) == [2, 1]


def test_reverse():
    ll = make(1, 2, 3, 4)
    ll.reverse()
    assert list(ll) == [4, 3, 2, 1]
    ll.push_back(0)  # tail must be correct after reversing
    assert list(ll) == [4, 3, 2, 1, 0]


def test_reverse_empty_and_single():
    empty = LinkedList()
    empty.reverse()
    assert list(empty) == []
    single = make(1)
    single.reverse()
    assert list(single) == [1]
