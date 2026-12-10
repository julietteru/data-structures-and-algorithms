from importlib import import_module

import pytest

_implementation = import_module("algorithms.mathematical.euclidean_algorithm")


def test_euclidean_algorithm() -> None:
    pytest.skip("Implementation pending")
