from importlib import import_module

import pytest

_implementation = import_module("data-structures.specialized.lfu_cache")


def test_lfu_cache() -> None:
    pytest.skip("Implementation pending")
