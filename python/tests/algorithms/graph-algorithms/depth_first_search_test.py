from importlib import import_module

import pytest

_implementation = import_module("algorithms.graph-algorithms.depth_first_search")


def test_depth_first_search() -> None:
    pytest.skip("Implementation pending")
