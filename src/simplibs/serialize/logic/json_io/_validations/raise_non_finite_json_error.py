from typing import NoReturn
# Outers
from ....exceptions import DeserializationError


def raise_non_finite_json_error(
    constant: str,
) -> NoReturn:
    """Raise DeserializationError when JSON text holds `NaN` or `Infinity` and it is not allowed.

    Args:
        constant: The constant found: `NaN`, `Infinity` or `-Infinity`.

    Raises:
        DeserializationError: Always (also catchable as `ValueError`).
    """

    # 1. Raise the card
    raise DeserializationError(
        error_name="DESERIALIZE_NON_FINITE_NUMBER",
        label="json_str",
        value=constant,
        problem=f"The text holds `{constant}`, which is not valid JSON.",
        expected="Valid JSON numbers only.",
        how_to_fix=(
            "Pass allow_nan=True if this constant is meant to be read.",
            "Or correct the text where it comes from.",
        ),
        exception=ValueError,
    )


_DESIGN_NOTES = """
# raise_non_finite_json_error — A Number JSON Does Not Know

## Purpose
`json.loads` reads `NaN` and `Infinity` without a word. The writers of this library
refuse them unless `allow_nan=True`, and so does reading.
"""
