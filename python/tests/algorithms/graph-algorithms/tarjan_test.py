from importlib import import_module

import pytest

_implementation = import_module("algorithms.graph-algorithms.tarjan")


def test_tarjan() -> None:
    pytest.skip("Implementation pending")
