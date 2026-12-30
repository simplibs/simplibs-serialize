from typing import Any, TypeVar

import pytest

from simplibs.serialize.logic.deserializer._helpers import type_var_fallback


@pytest.mark.parametrize(
    "variable, expected",
    [
        pytest.param(TypeVar("T"), Any, id="free"),
        pytest.param(TypeVar("T", bound=int), int, id="bound"),
        pytest.param(TypeVar("T", int, str), int | str, id="constrained"),
    ],
)
def test_type_var_fallback(variable, expected) -> None:
    assert type_var_fallback(variable) == expected
