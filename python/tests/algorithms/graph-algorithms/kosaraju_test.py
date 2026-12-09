from importlib import import_module

import pytest

_implementation = import_module("algorithms.graph-algorithms.kosaraju")


def test_kosaraju() -> None:
    pytest.skip("Implementation pending")
