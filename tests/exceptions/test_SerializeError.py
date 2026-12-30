from simplibs.exception import ConversionError
from simplibs.exception.testing import assert_exception_class
from simplibs.serialize.exceptions import SerializeError


def test_serialize_error_basic_contract(subtests):
    assert_exception_class(
        subtests,
        SerializeError,
        expected_parents=ConversionError,
    )
