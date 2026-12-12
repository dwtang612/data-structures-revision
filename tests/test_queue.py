import pytest

from structures.queue import Queue


def test_fifo_order():
    q = Queue()
    for value in [1, 2, 3]:
        q.enqueue(value)
    assert len(q) == 3
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    assert q.dequeue() == 3
    assert q.is_empty()


def test_interleaved():
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    assert q.dequeue() == 1
    q.enqueue(3)
    assert q.peek() == 2
    assert q.dequeue() == 2
    assert q.dequeue() == 3


def test_empty_errors():
    q = Queue()
    with pytest.raises(IndexError):
        q.dequeue()
    with pytest.raises(IndexError):
        q.peek()


def test_reuse_after_emptying():
    q = Queue()
    q.enqueue(1)
    q.dequeue()
    q.enqueue(2)
    assert q.peek() == 2
    assert len(q) == 1


def test_large_volume_keeps_order():
    q = Queue()
    for i in range(10_000):
        q.enqueue(i)
    assert [q.dequeue() for _ in range(10_000)] == list(range(10_000))
