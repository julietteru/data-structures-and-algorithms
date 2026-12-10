from importlib import import_module

import pytest

_implementation = import_module("algorithms.computational-geometry.convex_hull")


def test_convex_hull() -> None:
    pytest.skip("Implementation pending")
