from importlib import import_module

import pytest

_implementation = import_module("problems.binary_search")


def test_binary_search() -> None:
    pytest.skip("Implementation pending")
