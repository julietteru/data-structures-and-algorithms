from importlib import import_module

import pytest

_implementation = import_module("algorithms.mathematical.lcm")


def test_lcm() -> None:
    pytest.skip("Implementation pending")
