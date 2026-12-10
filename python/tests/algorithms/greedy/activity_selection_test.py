from importlib import import_module

import pytest

_implementation = import_module("algorithms.greedy.activity_selection")


def test_activity_selection() -> None:
    pytest.skip("Implementation pending")
