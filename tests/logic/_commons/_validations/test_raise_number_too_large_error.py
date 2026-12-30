import pytest
from simplibs.exception.testing import assert_exception_function

from simplibs.serialize import SerializationError, serialize, to_json
from simplibs.serialize.logic._commons import raise_number_too_large_error


def test_raise_number_too_large_error_card(subtests) -> None:
    assert_exception_function(
        subtests,
        raise_number_too_large_error,
        invalid_params=(("a",), ValueError("too many digits")),
        exception_type=SerializationError,
        error_name="SERIALIZE_NUMBER_TOO_LARGE",
        label="$.a",
        problem="An integer has more digits than the interpreter converts to text.",
        expected="Integers within sys.get_int_max_str_digits() digits.",
        exception=ValueError,
        verbose=False,
    )


@pytest.mark.parametrize(
    "call",
    [
        pytest.param(lambda: to_json(10**5000), id="to_json"),
        pytest.param(lambda: serialize({10**5000: 1}), id="key"),
        pytest.param(lambda: serialize({10**5000, "a"}), id="mixed_set"),
    ],
)
def test_a_huge_integer_is_a_card(call) -> None:
    with pytest.raises(SerializationError) as caught:
        call()

    assert caught.value.error_name == "SERIALIZE_NUMBER_TOO_LARGE"
