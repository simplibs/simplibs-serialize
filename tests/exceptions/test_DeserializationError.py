from simplibs.exception.testing import assert_exception_class
from simplibs.serialize.exceptions import DeserializationError, SerializationError, SerializeError


def test_deserialization_error_basic_contract(subtests):
    assert_exception_class(
        subtests,
        DeserializationError,
        expected_parents=SerializeError,
    )


def test_deserialization_error_is_not_a_serialization_error():
    assert not issubclass(DeserializationError, SerializationError)
