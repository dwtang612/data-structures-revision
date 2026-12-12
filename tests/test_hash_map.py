import pytest

from structures.hash_map import HashMap


class SameHash:
    """Every instance has the same hash, so they all collide in one bucket."""

    def __init__(self, name):
        self.name = name

    def __hash__(self):
        return 42

    def __eq__(self, other):
        return isinstance(other, SameHash) and self.name == other.name


def test_put_and_get():
    m = HashMap()
    m.put("cat", 1)
    m.put("dog", 2)
    assert m.get("cat") == 1
    assert m["dog"] == 2
    assert len(m) == 2


def test_update_existing_key():
    m = HashMap()
    m.put("cat", 1)
    m.put("cat", 99)
    assert m["cat"] == 99
    assert len(m) == 1


def test_missing_key():
    m = HashMap()
    assert m.get("nope") is None
    assert m.get("nope", "default") == "default"
    with pytest.raises(KeyError):
        m["nope"]


def test_none_is_a_valid_value():
    m = HashMap()
    m.put("a", None)
    assert "a" in m
    assert m.get("a", "default") is None


def test_contains():
    m = HashMap()
    m.put(1, "one")
    assert 1 in m
    assert 2 not in m


def test_remove():
    m = HashMap()
    m.put("a", 1)
    m.put("b", 2)
    m.remove("a")
    assert "a" not in m
    assert len(m) == 1
    with pytest.raises(KeyError):
        m.remove("a")


def test_collisions_in_one_bucket():
    m = HashMap()
    keys = [SameHash(name) for name in "abcde"]
    for i, key in enumerate(keys):
        m.put(key, i)
    for i, key in enumerate(keys):
        assert m[key] == i
    m.remove(SameHash("c"))
    assert SameHash("c") not in m
    assert m[SameHash("d")] == 3


def test_resize_at_load_factor():
    m = HashMap()
    assert m.capacity == 8
    for i in range(6):
        m.put(i, i)
    assert m.capacity == 8  # 6 / 8 = 0.75, not over the limit
    m.put(6, 6)
    assert m.capacity == 16  # 7 / 8 = 0.875, so it doubled


def test_everything_survives_resizing():
    m = HashMap()
    for i in range(100):
        m.put(f"key{i}", i)
    assert len(m) == 100
    for i in range(100):
        assert m[f"key{i}"] == i


def test_keys():
    m = HashMap()
    for key in ["x", "y", "z"]:
        m.put(key, 0)
    assert sorted(m.keys()) == ["x", "y", "z"]
