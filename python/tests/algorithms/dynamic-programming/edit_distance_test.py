from importlib import import_module

import pytest

_implementation = import_module("algorithms.dynamic-programming.edit_distance")


def test_edit_distance() -> None:
    pytest.skip("Implementation pending")
