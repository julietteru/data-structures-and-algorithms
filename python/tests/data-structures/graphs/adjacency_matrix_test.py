from importlib import import_module

import pytest

_implementation = import_module("data-structures.graphs.adjacency_matrix")


def test_adjacency_matrix() -> None:
    pytest.skip("Implementation pending")
