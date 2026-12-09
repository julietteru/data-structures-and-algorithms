from importlib import import_module

import pytest

_implementation = import_module("algorithms.computational-geometry.line_intersection")


def test_line_intersection() -> None:
    pytest.skip("Implementation pending")
