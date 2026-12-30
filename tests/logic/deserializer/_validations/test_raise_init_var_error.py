from dataclasses import dataclass

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.serialize import DeserializationError
from simplibs.serialize.logic.deserializer._validations import raise_init_var_error


@dataclass
class User:
    name: str


def test_raise_init_var_error_card(subtests) -> None:
    exc = assert_exception_function(
        subtests,
        raise_init_var_error,
        invalid_params=(("items", 2), User, "x"),
        exception_type=DeserializationError,
        error_name="DESERIALIZE_INIT_VAR",
        label="$.items[2]",
        value="x",
        problem="User has an InitVar 'x'; InitVar is not supported.",
        expected="A dataclass whose InitVars have defaults and are not in the data.",
        how_to_fix=("Give the InitVar a default and leave it out of the data.", "Or register a handler for the class with register_type()."),
        exception=ValueError,
        verbose=False,
    )

    assert exc.label == "$.items[2]"
