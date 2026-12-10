from importlib import import_module

import pytest

_implementation = import_module("algorithms.searching.binary_search")


def test_binary_search() -> None:
    pytest.skip("Implementation pending")
