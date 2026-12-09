from importlib import import_module

import pytest

_implementation = import_module("algorithms.recursion.tail_recursion")


def test_tail_recursion() -> None:
    pytest.skip("Implementation pending")
