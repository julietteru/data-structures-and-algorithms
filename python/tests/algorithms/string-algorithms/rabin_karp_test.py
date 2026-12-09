from importlib import import_module

import pytest

_implementation = import_module("algorithms.string-algorithms.rabin_karp")


def test_rabin_karp() -> None:
    pytest.skip("Implementation pending")
