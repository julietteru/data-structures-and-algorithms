from importlib import import_module

import pytest

_implementation = import_module("algorithms.graph-algorithms.floyd_warshall")


def test_floyd_warshall() -> None:
    pytest.skip("Implementation pending")
