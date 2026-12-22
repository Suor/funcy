from collections.abc import Mapping, Set
from operator import itemgetter

from .strings import re_tester, re_finder, _re_type


__all__ = ('make_func', 'make_pred')


def make_func(f, test=False):
    if callable(f):
        return f
    elif f is None:
        # pass None to builtin as predicate or mapping function for speed
        return bool if test else lambda x: x
    elif isinstance(f, (bytes, str, _re_type)):
        return re_tester(f) if test else re_finder(f)
    elif isinstance(f, (int, slice)):
        return itemgetter(f)
    elif isinstance(f, Mapping):
        return f.__getitem__
    elif isinstance(f, Set):
        return f.__contains__
    else:
        raise TypeError("Can't make a func from %s" % f.__class__.__name__)

def make_pred(pred):
    # An int or a slice makes a getter, which is a fine mapping function but a
    # confusing predicate: takewhile(0, [1, 2]) crashed with "'int' object is
    # not subscriptable" instead of naming the argument.
    if isinstance(pred, (int, slice)) and not isinstance(pred, bool):
        raise TypeError("Can't make a predicate from %s, pass a callable, regex or set"
                        % pred.__class__.__name__)
    return make_func(pred, test=True)
