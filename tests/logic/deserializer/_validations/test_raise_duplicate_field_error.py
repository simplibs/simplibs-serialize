from dataclasses import dataclass

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.serialize import DeserializationError
from simplibs.serialize.logic.deserializer._validations import raise_duplicate_field_error


@dataclass
class User:
    name: str


def test_raise_duplicate_field_error_card(subtests) -> None:
    exc = assert_exception_function(
        subtests,
        raise_duplicate_field_error,
        invalid_params=(("items", 2), User, "x"),
        exception_type=DeserializationError,
        error_name="DESERIALIZE_DUPLICATE_FIELD",
        label="$.items[2]",
        value="x",
        problem="Two fields of User are read from the same key: 'x'.",
        expected="A different name in the data for every field.",
        how_to_fix=("Change the alias of one of the fields.", "Or exclude one of them with serialized_field(exclude=True)."),
        exception=ValueError,
        verbose=False,
    )

    assert exc.label == "$.items[2]"
