from importlib import import_module

import pytest

_implementation = import_module("algorithms.tree-algorithms.heavy_light_decomposition")


def test_heavy_light_decomposition() -> None:
    pytest.skip("Implementation pending")
