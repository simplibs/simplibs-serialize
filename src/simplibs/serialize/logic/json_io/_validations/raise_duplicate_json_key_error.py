from typing import NoReturn
# Outers
from ....exceptions import DeserializationError


def raise_duplicate_json_key_error(
    key: str,
) -> NoReturn:
    """Raise DeserializationError when one JSON object holds the same key twice.

    Args:
        key: The repeated key.

    Raises:
        DeserializationError: Always (also catchable as `ValueError`).
    """

    # 1. Raise the card
    raise DeserializationError(
        error_name="DESERIALIZE_DUPLICATE_JSON_KEY",
        label="json_str",
        value=key,
        problem=f"The key {key!r} stands twice in one object, so one value would be lost.",
        expected="Every key once in each object.",
        how_to_fix=(
            "Remove or rename one of the two keys.",
            "Or pass strict=False to keep the last value.",
        ),
        exception=ValueError,
    )


_DESIGN_NOTES = """
# raise_duplicate_json_key_error — The Value That Would Vanish

## Purpose
`json.loads` keeps the last of two equal keys and drops the other silently. In a
config file that is a typo nobody sees, so strict reading refuses it.
"""
