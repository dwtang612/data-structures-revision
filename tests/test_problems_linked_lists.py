from problems.linked_lists import build, has_cycle, merge_sorted, middle_node, to_list


def test_has_cycle_false():
    assert has_cycle(None) is False
    assert has_cycle(build([1])) is False
    assert has_cycle(build([1, 2, 3, 4])) is False


def test_has_cycle_true():
    head = build([1, 2, 3, 4])
    tail = head.next.next.next
    tail.next = head.next  # 4 points back to 2
    assert has_cycle(head) is True


def test_has_cycle_self_loop():
    head = build([1])
    head.next = head
    assert has_cycle(head) is True


def test_middle_node():
    assert middle_node(build([1, 2, 3, 4, 5])).value == 3
    assert middle_node(build([1, 2, 3, 4, 5, 6])).value == 4
    assert middle_node(build([1])).value == 1


def test_merge_sorted():
    assert to_list(merge_sorted(build([1, 3, 5]), build([2, 4]))) == [1, 2, 3, 4, 5]
    assert to_list(merge_sorted(build([]), build([1, 2]))) == [1, 2]
    assert to_list(merge_sorted(build([]), build([]))) == []
    assert to_list(merge_sorted(build([1, 1]), build([1]))) == [1, 1, 1]
