from importlib import import_module

import pytest

_implementation = import_module("algorithms.computational-geometry.sweep_line")


def test_sweep_line() -> None:
    pytest.skip("Implementation pending")
