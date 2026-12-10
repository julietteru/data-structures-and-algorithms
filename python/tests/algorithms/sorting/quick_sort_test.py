from importlib import import_module

import pytest

_implementation = import_module("algorithms.sorting.quick_sort")


def test_quick_sort() -> None:
    pytest.skip("Implementation pending")
