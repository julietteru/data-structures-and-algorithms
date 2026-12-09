from importlib import import_module

import pytest

_implementation = import_module("algorithms.string-algorithms.anagram_check")


def test_anagram_check() -> None:
    pytest.skip("Implementation pending")
