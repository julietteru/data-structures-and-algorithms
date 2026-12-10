from importlib import import_module

import pytest

_implementation = import_module("algorithms.graph-algorithms.a_star")


def test_a_star() -> None:
    pytest.skip("Implementation pending")
