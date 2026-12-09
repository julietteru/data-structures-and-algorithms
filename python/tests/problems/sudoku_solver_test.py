from importlib import import_module

import pytest

_implementation = import_module("problems.sudoku_solver")


def test_sudoku_solver() -> None:
    pytest.skip("Implementation pending")
