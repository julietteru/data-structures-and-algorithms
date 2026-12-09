from importlib import import_module

import pytest

_implementation = import_module("data-structures.hash-tables.hash_map")


def test_hash_map() -> None:
    pytest.skip("Implementation pending")
