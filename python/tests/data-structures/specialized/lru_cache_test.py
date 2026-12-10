from importlib import import_module

import pytest

_implementation = import_module("data-structures.specialized.lru_cache")


def test_lru_cache() -> None:
    pytest.skip("Implementation pending")
