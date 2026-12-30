import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.serialize import DeserializationError
from simplibs.serialize.logic.json_io._validations import raise_non_finite_json_error


def test_raise_non_finite_json_error_card(subtests) -> None:
    exc = assert_exception_function(
        subtests,
        raise_non_finite_json_error,
        invalid_params=("NaN",),
        exception_type=DeserializationError,
        error_name="DESERIALIZE_NON_FINITE_NUMBER",
        label="json_str",
        value="NaN",
        problem="The text holds `NaN`, which is not valid JSON.",
        expected="Valid JSON numbers only.",
        how_to_fix=("Pass allow_nan=True if this constant is meant to be read.", "Or correct the text where it comes from."),
        exception=ValueError,
        verbose=False,
    )

    assert exc.label == "json_str"
