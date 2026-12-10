from importlib import import_module

import pytest

_implementation = import_module("patterns.prefix_sum")


def test_prefix_sum() -> None:
    pytest.skip("Implementation pending")
