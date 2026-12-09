from importlib import import_module

import pytest

_implementation = import_module("algorithms.graph-algorithms.dijkstra")


def test_dijkstra() -> None:
    pytest.skip("Implementation pending")
