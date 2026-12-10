from importlib import import_module

import pytest

_implementation = import_module("algorithms.mathematical.fast_exponentiation")


def test_fast_exponentiation() -> None:
    pytest.skip("Implementation pending")
