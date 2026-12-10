from importlib import import_module

import pytest

_implementation = import_module("algorithms.graph-algorithms.topological_sort")


def test_topological_sort() -> None:
    pytest.skip("Implementation pending")
