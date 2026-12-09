from importlib import import_module

import pytest

_implementation = import_module("algorithms.backtracking.permutations")


def test_permutations() -> None:
    pytest.skip("Implementation pending")
