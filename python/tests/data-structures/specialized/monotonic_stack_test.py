from importlib import import_module

import pytest

_implementation = import_module("data-structures.specialized.monotonic_stack")


def test_monotonic_stack() -> None:
    pytest.skip("Implementation pending")
