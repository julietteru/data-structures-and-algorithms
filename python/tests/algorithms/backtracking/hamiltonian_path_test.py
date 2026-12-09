from importlib import import_module

import pytest

_implementation = import_module("algorithms.backtracking.hamiltonian_path")


def test_hamiltonian_path() -> None:
    pytest.skip("Implementation pending")
