from importlib import import_module

import pytest

_implementation = import_module("algorithms.sorting.selection_sort")


def test_selection_sort() -> None:
    pytest.skip("Implementation pending")
