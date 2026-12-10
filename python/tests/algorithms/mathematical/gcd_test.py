from importlib import import_module

import pytest

_implementation = import_module("algorithms.mathematical.gcd")


def test_gcd() -> None:
    pytest.skip("Implementation pending")
