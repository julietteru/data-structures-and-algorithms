from importlib import import_module

import pytest

_implementation = import_module("problems.two_sum")


def test_two_sum() -> None:
    pytest.skip("Implementation pending")
