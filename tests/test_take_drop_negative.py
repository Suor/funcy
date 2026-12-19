"""take() and drop() must name themselves when the count is negative.

`islice` rejects a negative stop/start with its own wording ("Stop argument for
islice() must be None or an integer: 0 <= x <= sys.maxsize."), which names a
private detail instead of the function the user called. `partition()` already
raises its own `ValueError` for a bad size, so this matches the module.
"""

import pytest

from funcy import drop, take


def test_non_negative_counts_are_unchanged():
    assert take(2, "abc") == ["a", "b"]
    assert take(0, "abc") == []
    assert list(drop(1, "abc")) == ["b", "c"]
    assert list(drop(0, "abc")) == ["a", "b", "c"]


@pytest.mark.parametrize("n", [-1, -5])
def test_take_names_itself_for_a_negative_count(n):
    with pytest.raises(ValueError) as excinfo:
        take(n, "abc")
    message = str(excinfo.value)
    assert "take()" in message
    assert "islice" not in message


@pytest.mark.parametrize("n", [-1, -5])
def test_drop_names_itself_for_a_negative_count(n):
    with pytest.raises(ValueError) as excinfo:
        drop(n, "abc")
    message = str(excinfo.value)
    assert "drop()" in message
    assert "islice" not in message


def test_drop_does_not_consume_the_iterator_when_it_rejects():
    consumed = []

    def source():
        for item in "abc":
            consumed.append(item)
            yield item

    with pytest.raises(ValueError):
        drop(-1, source())
    assert consumed == []
