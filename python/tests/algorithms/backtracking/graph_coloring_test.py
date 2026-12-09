from importlib import import_module

import pytest

_implementation = import_module("algorithms.backtracking.graph_coloring")


def test_graph_coloring() -> None:
    pytest.skip("Implementation pending")
