from importlib import import_module

import pytest

_implementation = import_module("algorithms.mathematical.prime_factorization")


def test_prime_factorization() -> None:
    pytest.skip("Implementation pending")
