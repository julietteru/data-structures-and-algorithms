from importlib import import_module

import pytest

_implementation = import_module("algorithms.dynamic-programming.tabulation")


def test_tabulation() -> None:
    pytest.skip("Implementation pending")
