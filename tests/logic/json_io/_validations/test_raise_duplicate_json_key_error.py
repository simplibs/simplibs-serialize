import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.serialize import DeserializationError
from simplibs.serialize.logic.json_io._validations import raise_duplicate_json_key_error


def test_raise_duplicate_json_key_error_card(subtests) -> None:
    exc = assert_exception_function(
        subtests,
        raise_duplicate_json_key_error,
        invalid_params=("a",),
        exception_type=DeserializationError,
        error_name="DESERIALIZE_DUPLICATE_JSON_KEY",
        label="json_str",
        value="a",
        problem="The key 'a' stands twice in one object, so one value would be lost.",
        expected="Every key once in each object.",
        how_to_fix=("Remove or rename one of the two keys.", "Or pass strict=False to keep the last value."),
        exception=ValueError,
        verbose=False,
    )

    assert exc.label == "json_str"
