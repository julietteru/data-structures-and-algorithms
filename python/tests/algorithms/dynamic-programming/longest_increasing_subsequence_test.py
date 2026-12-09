from importlib import import_module

import pytest

_implementation = import_module(
    "algorithms.dynamic-programming.longest_increasing_subsequence"
)


def test_longest_increasing_subsequence() -> None:
    pytest.skip("Implementation pending")
