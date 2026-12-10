from importlib import import_module

import pytest

_implementation = import_module("algorithms.dynamic-programming.unbounded_knapsack")


def test_unbounded_knapsack() -> None:
    pytest.skip("Implementation pending")
