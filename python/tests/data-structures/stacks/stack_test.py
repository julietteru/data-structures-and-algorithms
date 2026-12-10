from importlib import import_module

import pytest

_implementation = import_module("data-structures.stacks.stack")


def test_stack() -> None:
    pytest.skip("Implementation pending")
