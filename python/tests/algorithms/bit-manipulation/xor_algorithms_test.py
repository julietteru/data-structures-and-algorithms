from importlib import import_module

import pytest

_implementation = import_module("algorithms.bit-manipulation.xor_algorithms")


def test_xor_algorithms() -> None:
    pytest.skip("Implementation pending")
