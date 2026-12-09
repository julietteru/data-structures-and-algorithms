from importlib import import_module

import pytest

_implementation = import_module("problems.course_schedule")


def test_course_schedule() -> None:
    pytest.skip("Implementation pending")
