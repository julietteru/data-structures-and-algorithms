from importlib import import_module

import pytest

_implementation = import_module("algorithms.mathematical.sieve_of_eratosthenes")


def test_sieve_of_eratosthenes() -> None:
    pytest.skip("Implementation pending")
