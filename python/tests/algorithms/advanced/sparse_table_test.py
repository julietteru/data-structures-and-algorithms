from importlib import import_module

import pytest

_implementation = import_module("algorithms.advanced.sparse_table")


def test_sparse_table() -> None:
    pytest.skip("Implementation pending")
