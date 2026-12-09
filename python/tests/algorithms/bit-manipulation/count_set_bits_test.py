from importlib import import_module

import pytest

_implementation = import_module("algorithms.bit-manipulation.count_set_bits")


def test_count_set_bits() -> None:
    pytest.skip("Implementation pending")
