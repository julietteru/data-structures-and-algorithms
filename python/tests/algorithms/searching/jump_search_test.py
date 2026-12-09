from importlib import import_module

import pytest

_implementation = import_module("algorithms.searching.jump_search")


def test_jump_search() -> None:
    pytest.skip("Implementation pending")
