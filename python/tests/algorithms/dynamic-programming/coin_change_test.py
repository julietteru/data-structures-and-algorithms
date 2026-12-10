from importlib import import_module

import pytest

_implementation = import_module("algorithms.dynamic-programming.coin_change")


def test_coin_change() -> None:
    pytest.skip("Implementation pending")
