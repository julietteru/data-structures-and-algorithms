from importlib import import_module

import pytest

_implementation = import_module("algorithms.graph-algorithms.bridges")


def test_bridges() -> None:
    pytest.skip("Implementation pending")
