from importlib import import_module

import pytest

_implementation = import_module("algorithms.dynamic-programming.interval_dp")


def test_interval_dp() -> None:
    pytest.skip("Implementation pending")
