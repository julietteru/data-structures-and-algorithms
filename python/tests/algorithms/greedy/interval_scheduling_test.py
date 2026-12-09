from importlib import import_module

import pytest

_implementation = import_module("algorithms.greedy.interval_scheduling")


def test_interval_scheduling() -> None:
    pytest.skip("Implementation pending")
