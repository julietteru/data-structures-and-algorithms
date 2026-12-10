from importlib import import_module

import pytest

_implementation = import_module("algorithms.sorting.insertion_sort")


def test_insertion_sort() -> None:
    pytest.skip("Implementation pending")
