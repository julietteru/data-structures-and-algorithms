from importlib import import_module

import pytest

_implementation = import_module("algorithms.dynamic-programming.knapsack")


def test_knapsack() -> None:
    pytest.skip("Implementation pending")
