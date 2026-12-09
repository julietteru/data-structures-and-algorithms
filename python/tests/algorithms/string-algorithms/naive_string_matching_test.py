from importlib import import_module

import pytest

_implementation = import_module("algorithms.string-algorithms.naive_string_matching")


def test_naive_string_matching() -> None:
    pytest.skip("Implementation pending")
