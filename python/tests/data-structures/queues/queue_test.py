from importlib import import_module

import pytest

_implementation = import_module("data-structures.queues.queue")


def test_queue() -> None:
    pytest.skip("Implementation pending")
