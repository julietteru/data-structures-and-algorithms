from importlib import import_module

import pytest

_implementation = import_module("patterns.fast_slow_pointers")


def test_fast_slow_pointers() -> None:
    pytest.skip("Implementation pending")
