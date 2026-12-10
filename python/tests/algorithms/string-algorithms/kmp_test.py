from importlib import import_module

import pytest

_implementation = import_module("algorithms.string-algorithms.kmp")


def test_kmp() -> None:
    pytest.skip("Implementation pending")
