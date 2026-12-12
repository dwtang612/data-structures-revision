from problems.hashing import contains_duplicate, group_anagrams, two_sum


def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([3, 3], 6) == (0, 1)


def test_contains_duplicate():
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3]) is False
    assert contains_duplicate([]) is False


def normalize(groups):
    return sorted(sorted(group) for group in groups)


def test_group_anagrams():
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    expected = [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert normalize(group_anagrams(words)) == expected


def test_group_anagrams_edge_cases():
    assert group_anagrams([]) == []
    assert normalize(group_anagrams(["", ""])) == [["", ""]]
