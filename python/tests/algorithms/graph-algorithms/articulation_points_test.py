from importlib import import_module

import pytest

_implementation = import_module("algorithms.graph-algorithms.articulation_points")


def test_articulation_points() -> None:
    pytest.skip("Implementation pending")
