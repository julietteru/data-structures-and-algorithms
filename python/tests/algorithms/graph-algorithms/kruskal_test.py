from importlib import import_module

import pytest

_implementation = import_module("algorithms.graph-algorithms.kruskal")


def test_kruskal() -> None:
    pytest.skip("Implementation pending")
