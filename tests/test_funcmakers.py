from collections import defaultdict

import pytest
from funcy.funcmakers import *


def test_callable():
    assert make_func(lambda x: x + 42)(0) == 42


def test_int():
    assert make_func(0)('abc') == 'a'
    assert make_func(2)([1,2,3]) == 3
    assert make_func(1)({1: 'a'}) == 'a'
    with pytest.raises(IndexError): make_func(1)('a')
    with pytest.raises(TypeError): make_func(1)(42)


def test_slice():
    assert make_func(slice(1, None))('abc') == 'bc'


def test_str():
    assert make_func(r'\d+')('ab42c') == '42'
    assert make_func(r'\d+')('abc') is None
    assert make_pred(r'\d+')('ab42c') is True
    assert make_pred(r'\d+')('abc') is False


def test_dict():
    assert make_func({1: 'a'})(1) == 'a'
    with pytest.raises(KeyError): make_func({1: 'a'})(2)

    d = defaultdict(int, a=42)
    assert make_func(d)('a') == 42
    assert make_func(d)('b') == 0


def test_set():
    s = set([1,2,3])
    assert make_func(s)(1) is True
    assert make_func(s)(4) is False


def test_a_predicate_must_return_a_bool_ish_value():
    # make_pred(0) used to be itemgetter(0), so takewhile(0, [1, 2]) crashed
    # with "'int' object is not subscriptable" instead of naming the argument.
    with pytest.raises(TypeError) as excinfo:
        make_pred(0)
    message = str(excinfo.value)
    assert "predicate" in message
    assert "int" in message


def test_a_predicate_that_is_a_callable_or_none_still_works():
    assert make_pred(lambda x: x > 1)(2) is True
    assert make_pred(None)(0) is False
    assert make_pred(None)(3) is True


def test_regex_and_set_predicates_still_work():
    assert make_pred(r"\d+")("ab42") is True
    assert make_pred(r"\d+")("abc") is False
    assert make_pred({1, 2})(1) is True
