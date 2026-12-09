from importlib import import_module

import pytest

_implementation = import_module("problems.word_search")


def test_word_search() -> None:
    pytest.skip("Implementation pending")
