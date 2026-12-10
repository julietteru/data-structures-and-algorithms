from importlib import import_module

import pytest

_implementation = import_module("algorithms.greedy.job_scheduling")


def test_job_scheduling() -> None:
    pytest.skip("Implementation pending")
