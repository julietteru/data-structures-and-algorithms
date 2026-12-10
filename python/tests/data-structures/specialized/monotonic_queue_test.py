from importlib import import_module

import pytest

_implementation = import_module("data-structures.specialized.monotonic_queue")


def test_monotonic_queue() -> None:
    pytest.skip("Implementation pending")
