from importlib import import_module

import pytest

_implementation = import_module("patterns.two_pointers")


def test_two_pointers() -> None:
    pytest.skip("Implementation pending")
