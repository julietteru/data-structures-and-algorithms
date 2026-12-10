from importlib import import_module

import pytest

_implementation = import_module("problems.n_queens")


def test_n_queens() -> None:
    pytest.skip("Implementation pending")
