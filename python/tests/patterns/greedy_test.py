from importlib import import_module

import pytest

_implementation = import_module("patterns.greedy")


def test_greedy() -> None:
    pytest.skip("Implementation pending")
