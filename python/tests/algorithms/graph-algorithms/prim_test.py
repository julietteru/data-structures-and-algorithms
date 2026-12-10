from importlib import import_module

import pytest

_implementation = import_module("algorithms.graph-algorithms.prim")


def test_prim() -> None:
    pytest.skip("Implementation pending")
