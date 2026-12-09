from importlib import import_module

import pytest

_implementation = import_module("algorithms.graph-algorithms.bellman_ford")


def test_bellman_ford() -> None:
    pytest.skip("Implementation pending")
