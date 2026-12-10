from importlib import import_module

import pytest

_implementation = import_module("algorithms.string-algorithms.z_algorithm")


def test_z_algorithm() -> None:
    pytest.skip("Implementation pending")
