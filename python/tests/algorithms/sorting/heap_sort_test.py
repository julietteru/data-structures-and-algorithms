from importlib import import_module

import pytest

_implementation = import_module("algorithms.sorting.heap_sort")


def test_heap_sort() -> None:
    pytest.skip("Implementation pending")
