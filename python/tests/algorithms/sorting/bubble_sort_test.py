from importlib import import_module

import pytest

_implementation = import_module("algorithms.sorting.bubble_sort")


def test_bubble_sort() -> None:
    pytest.skip("Implementation pending")
