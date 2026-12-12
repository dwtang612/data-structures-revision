import random

import pytest

from structures.min_heap import MinHeap


def test_pops_in_sorted_order():
    rng = random.Random(0)
    values = [rng.randint(-50, 50) for _ in range(200)]
    heap = MinHeap()
    for value in values:
        heap.push(value)
    assert len(heap) == 200
    assert [heap.pop() for _ in range(200)] == sorted(values)
    assert heap.is_empty()


def test_peek_does_not_remove():
    heap = MinHeap()
    heap.push(5)
    heap.push(2)
    assert heap.peek() == 2
    assert len(heap) == 2


def test_interleaved():
    heap = MinHeap()
    heap.push(5)
    heap.push(1)
    assert heap.pop() == 1
    heap.push(3)
    heap.push(0)
    assert heap.pop() == 0
    assert heap.pop() == 3
    assert heap.pop() == 5


def test_empty_errors():
    heap = MinHeap()
    with pytest.raises(IndexError):
        heap.pop()
    with pytest.raises(IndexError):
        heap.peek()
