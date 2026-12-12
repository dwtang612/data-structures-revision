from problems.heaps import kth_largest, top_k_frequent


def test_kth_largest():
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert kth_largest([7], 1) == 7


def test_top_k_frequent():
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert top_k_frequent([9], 1) == [9]
    assert sorted(top_k_frequent([4, 4, 5, 5, 5, 6, 6, 6, 6], 3)) == [4, 5, 6]
