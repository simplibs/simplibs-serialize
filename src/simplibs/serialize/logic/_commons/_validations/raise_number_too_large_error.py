from typing import NoReturn
# Outers
from ....exceptions import SerializationError
from ..Location import Location
from ..format_location import format_location


def raise_number_too_large_error(
    location: Location,
    caught: ValueError,
) -> NoReturn:
    """Raise SerializationError when an integer has too many digits to be written as text.

    Args:
        location: The nearest known place of the number.
        caught: The `ValueError` of the interpreter's digit limit; it becomes the cause.
    """

    # 1. The number itself is not shown — printing it would hit the same limit
    raise SerializationError(
        error_name="SERIALIZE_NUMBER_TOO_LARGE",
        label=format_location(location),
        value=None,
        problem="An integer has more digits than the interpreter converts to text.",
        expected="Integers within sys.get_int_max_str_digits() digits.",
        how_to_fix=(
            "Store the number in another form, for example as base64 bytes.",
            "Or raise the limit with sys.set_int_max_str_digits().",
        ),
        exception=ValueError,
    ) from caught


_DESIGN_NOTES = """
# raise_number_too_large_error — Too Many Digits

## Purpose
Python limits the text form of huge integers (4300 digits by default). Without
this card the bare `ValueError` would escape from a key, a set or `to_json`.
"""
