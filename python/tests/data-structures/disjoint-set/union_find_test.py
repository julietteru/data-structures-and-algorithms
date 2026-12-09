from importlib import import_module

import pytest

_implementation = import_module("data-structures.disjoint-set.union_find")


def test_union_find() -> None:
    pytest.skip("Implementation pending")
