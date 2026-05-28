import pytest
from behavior_tree import Sequence, Selector, Action, Condition, Status


def test_sequence_all_success():
    calls = []
    seq = Sequence([
        Action(lambda: (calls.append(1), Status.SUCCESS)[1]),
        Action(lambda: (calls.append(2), Status.SUCCESS)[1]),
    ])
    assert seq.tick() == Status.SUCCESS
    assert calls == [1, 2]


def test_sequence_fails_on_first_failure():
    calls = []
    seq = Sequence([
        Action(lambda: (calls.append(1), Status.SUCCESS)[1]),
        Action(lambda: (calls.append(2), Status.FAILURE)[1]),
        Action(lambda: (calls.append(3), Status.SUCCESS)[1]),
    ])
    assert seq.tick() == Status.FAILURE
    assert calls == [1, 2]


def test_selector_returns_first_success():
    calls = []
    sel = Selector([
        Action(lambda: (calls.append(1), Status.FAILURE)[1]),
        Action(lambda: (calls.append(2), Status.SUCCESS)[1]),
        Action(lambda: (calls.append(3), Status.SUCCESS)[1]),
    ])
    assert sel.tick() == Status.SUCCESS
    assert calls == [1, 2]


def test_selector_fails_if_all_fail():
    calls = []
    sel = Selector([
        Action(lambda: (calls.append(1), Status.FAILURE)[1]),
        Action(lambda: (calls.append(2), Status.FAILURE)[1]),
    ])
    assert sel.tick() == Status.FAILURE
    assert calls == [1, 2]


def test_condition_true():
    cond = Condition(lambda: True)
    assert cond.tick() == Status.SUCCESS


def test_condition_false():
    cond = Condition(lambda: False)
    assert cond.tick() == Status.FAILURE
