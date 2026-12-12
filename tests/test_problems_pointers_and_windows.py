from problems.pointers_and_windows import (
    is_palindrome,
    longest_unique_substring,
    pair_sum_sorted,
)


def test_is_palindrome():
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("race a car") is False
    assert is_palindrome("") is True
    assert is_palindrome(".,") is True
    assert is_palindrome("0P") is False


def test_pair_sum_sorted():
    assert pair_sum_sorted([1, 3, 5, 6, 8], 11) == (1, 4)
    assert pair_sum_sorted([2, 7, 11, 15], 9) == (0, 1)
    assert pair_sum_sorted([1, 2, 3], 100) is None
    assert pair_sum_sorted([], 5) is None


def test_longest_unique_substring():
    assert longest_unique_substring("abcabcbb") == 3
    assert longest_unique_substring("bbbbb") == 1
    assert longest_unique_substring("pwwkew") == 3
    assert longest_unique_substring("") == 0
    assert longest_unique_substring("abba") == 2
