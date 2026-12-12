import pytest

from structures.dynamic_array import DynamicArray


def make(*values):
    arr = DynamicArray()
    for value in values:
        arr.append(value)
    return arr


def test_starts_empty_with_capacity_4():
    arr = DynamicArray()
    assert len(arr) == 0
    assert arr.capacity == 4


def test_append_and_get():
    arr = make("a", "b", "c")
    assert len(arr) == 3
    assert arr[0] == "a"
    assert arr[2] == "c"


def test_capacity_doubles_when_full():
    arr = make(1, 2, 3, 4)
    assert arr.capacity == 4
    arr.append(5)
    assert arr.capacity == 8
    for value in range(6, 10):
        arr.append(value)
    assert arr.capacity == 16
    assert list(arr) == [1, 2, 3, 4, 5, 6, 7, 8, 9]


def test_many_appends():
    arr = DynamicArray()
    for i in range(1000):
        arr.append(i)
    assert len(arr) == 1000
    assert arr.capacity == 1024
    assert arr[999] == 999


def test_index_out_of_range():
    arr = make(1, 2)
    with pytest.raises(IndexError):
        arr[2]
    with pytest.raises(IndexError):
        arr[-1]
    with pytest.raises(IndexError):
        arr[5] = 0


def test_setitem():
    arr = make(1, 2, 3)
    arr[1] = 20
    assert list(arr) == [1, 20, 3]


def test_insert_shifts_right():
    arr = make(1, 2, 4)
    arr.insert(2, 3)
    assert list(arr) == [1, 2, 3, 4]
    arr.insert(0, 0)
    assert list(arr) == [0, 1, 2, 3, 4]
    arr.insert(len(arr), 5)
    assert list(arr) == [0, 1, 2, 3, 4, 5]


def test_insert_grows_when_full():
    arr = make(1, 2, 3, 4)
    arr.insert(0, 0)
    assert arr.capacity == 8
    assert list(arr) == [0, 1, 2, 3, 4]


def test_insert_out_of_range():
    arr = make(1, 2)
    with pytest.raises(IndexError):
        arr.insert(3, "x")
    with pytest.raises(IndexError):
        arr.insert(-1, "x")


def test_pop():
    arr = make(1, 2, 3)
    assert arr.pop() == 3
    assert len(arr) == 2
    assert list(arr) == [1, 2]


def test_pop_empty():
    with pytest.raises(IndexError):
        DynamicArray().pop()


def test_remove_at():
    arr = make(1, 2, 3, 4)
    assert arr.remove_at(1) == 2
    assert list(arr) == [1, 3, 4]
    assert arr.remove_at(2) == 4
    assert list(arr) == [1, 3]
    with pytest.raises(IndexError):
        arr.remove_at(2)


def test_iter_empty():
    assert list(DynamicArray()) == []
