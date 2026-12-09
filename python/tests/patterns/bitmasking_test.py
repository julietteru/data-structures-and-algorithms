from importlib import import_module

import pytest

_implementation = import_module("patterns.bitmasking")


def test_bitmasking() -> None:
    pytest.skip("Implementation pending")
