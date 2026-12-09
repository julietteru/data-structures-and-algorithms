from importlib import import_module

import pytest

_implementation = import_module(
    "algorithms.divide-and-conquer.strassen_matrix_multiplication"
)


def test_strassen_matrix_multiplication() -> None:
    pytest.skip("Implementation pending")
