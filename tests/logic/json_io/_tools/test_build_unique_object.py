import pytest
from simplibs.serialize import DeserializationError
from simplibs.serialize.logic.json_io._tools import build_unique_object


def test_distinct_keys_become_a_dict_in_their_order() -> None:
    result = build_unique_object([("b", 1), ("a", 2)])

    assert list(result.items()) == [("b", 1), ("a", 2)]


def test_a_repeated_key_is_refused() -> None:
    with pytest.raises(DeserializationError) as caught:
        build_unique_object([("a", 1), ("b", 2), ("b", 3)])

    assert caught.value.error_name == "DESERIALIZE_DUPLICATE_JSON_KEY"
    assert caught.value.value == "b"
