from importlib import import_module

import pytest

_implementation = import_module("algorithms.searching.linear_search")


def test_linear_search() -> None:
    pytest.skip("Implementation pending")
