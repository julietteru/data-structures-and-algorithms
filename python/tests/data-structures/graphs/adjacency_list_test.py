from importlib import import_module

import pytest

_implementation = import_module("data-structures.graphs.adjacency_list")


def test_adjacency_list() -> None:
    pytest.skip("Implementation pending")
