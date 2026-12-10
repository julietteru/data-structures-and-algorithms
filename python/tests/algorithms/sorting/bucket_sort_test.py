from importlib import import_module

import pytest

_implementation = import_module("algorithms.sorting.bucket_sort")


def test_bucket_sort() -> None:
    pytest.skip("Implementation pending")
