from importlib import import_module

import pytest

_implementation = import_module("data-structures.heaps.min_heap")


def test_min_heap() -> None:
    pytest.skip("Implementation pending")
