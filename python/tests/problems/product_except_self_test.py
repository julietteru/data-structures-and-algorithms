from importlib import import_module

import pytest

_implementation = import_module("problems.product_except_self")


def test_product_except_self() -> None:
    pytest.skip("Implementation pending")
