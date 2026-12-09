from importlib import import_module

import pytest

_implementation = import_module("data-structures.heaps.priority_queue")


def test_priority_queue() -> None:
    pytest.skip("Implementation pending")
