from importlib import import_module

import pytest

_implementation = import_module("data-structures.range-queries.fenwick_tree")


def test_fenwick_tree() -> None:
    pytest.skip("Implementation pending")
