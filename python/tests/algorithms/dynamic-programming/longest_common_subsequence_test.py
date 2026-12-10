from importlib import import_module

import pytest

_implementation = import_module(
    "algorithms.dynamic-programming.longest_common_subsequence"
)


def test_longest_common_subsequence() -> None:
    pytest.skip("Implementation pending")
