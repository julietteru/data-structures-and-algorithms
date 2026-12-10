from importlib import import_module

import pytest

_implementation = import_module(
    "algorithms.divide-and-conquer.karatsuba_multiplication"
)


def test_karatsuba_multiplication() -> None:
    pytest.skip("Implementation pending")
