from importlib import import_module

import pytest

_implementation = import_module("algorithms.backtracking.sudoku_solver")


def test_sudoku_solver() -> None:
    pytest.skip("Implementation pending")
