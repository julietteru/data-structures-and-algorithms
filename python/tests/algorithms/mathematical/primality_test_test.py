from importlib import import_module

import pytest

_implementation = import_module("algorithms.mathematical.primality_test")


def test_primality_test() -> None:
    pytest.skip("Implementation pending")
