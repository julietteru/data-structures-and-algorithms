from importlib import import_module

import pytest

_implementation = import_module("algorithms.greedy.huffman_coding")


def test_huffman_coding() -> None:
    pytest.skip("Implementation pending")
