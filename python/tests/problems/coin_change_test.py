from importlib import import_module

import pytest

_implementation = import_module("problems.coin_change")


def test_coin_change() -> None:
    pytest.skip("Implementation pending")
