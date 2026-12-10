from importlib import import_module

import pytest

_implementation = import_module(
    "algorithms.dynamic-programming.matrix_chain_multiplication"
)


def test_matrix_chain_multiplication() -> None:
    pytest.skip("Implementation pending")
