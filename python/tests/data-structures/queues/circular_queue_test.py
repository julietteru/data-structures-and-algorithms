from importlib import import_module

import pytest

_implementation = import_module("data-structures.queues.circular_queue")


def test_circular_queue() -> None:
    pytest.skip("Implementation pending")
