from importlib import import_module

import pytest

_implementation = import_module("algorithms.sorting.merge_sort")


def test_merge_sort() -> None:
    pytest.skip("Implementation pending")
