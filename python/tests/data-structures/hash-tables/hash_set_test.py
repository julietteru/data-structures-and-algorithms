from importlib import import_module

import pytest

_implementation = import_module("data-structures.hash-tables.hash_set")


def test_hash_set() -> None:
    pytest.skip("Implementation pending")
