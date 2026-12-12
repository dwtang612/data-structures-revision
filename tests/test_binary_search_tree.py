import pytest

from structures.binary_search_tree import BinarySearchTree


def make(*values):
    tree = BinarySearchTree()
    for value in values:
        tree.insert(value)
    return tree


def test_empty_tree():
    tree = BinarySearchTree()
    assert len(tree) == 0
    assert tree.height() == 0
    assert tree.inorder() == []
    with pytest.raises(ValueError):
        tree.min()
    with pytest.raises(ValueError):
        tree.max()


def test_inorder_is_sorted():
    tree = make(5, 3, 8, 1, 4, 9, 7)
    assert tree.inorder() == [1, 3, 4, 5, 7, 8, 9]
    assert len(tree) == 7


def test_duplicates_ignored():
    tree = make(5, 3, 5, 3)
    assert len(tree) == 2
    assert tree.inorder() == [3, 5]


def test_contains():
    tree = make(5, 3, 8)
    assert 3 in tree
    assert 4 not in tree


def test_min_max():
    tree = make(5, 3, 8, 1, 9)
    assert tree.min() == 1
    assert tree.max() == 9


def test_height_balanced():
    #       5
    #     3   8
    #    1 4
    assert make(5, 3, 8, 1, 4).height() == 3


def test_height_degenerate():
    # Sorted inserts make a straight line: height == number of nodes.
    assert make(1, 2, 3, 4, 5).height() == 5


def test_remove_leaf():
    tree = make(5, 3, 8)
    tree.remove(3)
    assert tree.inorder() == [5, 8]
    assert len(tree) == 2


def test_remove_node_with_one_child():
    tree = make(5, 3, 1)
    tree.remove(3)
    assert tree.inorder() == [1, 5]


def test_remove_node_with_two_children():
    tree = make(5, 3, 8, 7, 9, 6)
    tree.remove(8)
    assert tree.inorder() == [3, 5, 6, 7, 9]
    assert 8 not in tree


def test_remove_root():
    tree = make(5, 3, 8)
    tree.remove(5)
    assert tree.inorder() == [3, 8]
    tree.remove(3)
    tree.remove(8)
    assert len(tree) == 0
    assert tree.inorder() == []


def test_remove_missing():
    with pytest.raises(KeyError):
        make(1, 2).remove(9)
