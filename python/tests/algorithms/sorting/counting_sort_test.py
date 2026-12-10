from importlib import import_module

import pytest

_implementation = import_module("algorithms.sorting.counting_sort")


def test_counting_sort() -> None:
    pytest.skip("Implementation pending")
