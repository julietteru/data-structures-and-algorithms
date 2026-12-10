from importlib import import_module

import pytest

_implementation = import_module("data-structures.heaps.max_heap")


def test_max_heap() -> None:
    pytest.skip("Implementation pending")
