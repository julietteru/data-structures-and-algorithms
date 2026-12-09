from importlib import import_module

import pytest

_implementation = import_module("patterns.heap_selection")


def test_heap_selection() -> None:
    pytest.skip("Implementation pending")
