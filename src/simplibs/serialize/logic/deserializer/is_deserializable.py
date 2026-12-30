from typing import Any
from simplibs.validate import validate_call
# Outers
from ...annotations import TargetType
from ...exceptions import DeserializationError
# Inners
from .deserialize import deserialize


@validate_call
def is_deserializable(
    data: Any,
    annotation: TargetType,
    *,
    strict: bool = True,
) -> bool:
    """Return True if `deserialize` would succeed for the data, False if not.

    Args:
        data: The serialized data.
        annotation: The type to build.
        strict: The same switch `deserialize` takes.

    Returns:
        True if the data can be built into the annotation, False if it would
        raise `DeserializationError`.

    Raises:
        DeserializationError: `DESERIALIZE_UNSUPPORTED_ANNOTATION` — nothing can
            build the annotation, so there is no yes or no to give.
    """

    # 1. Run the real thing — a prediction could disagree with it
    try:
        deserialize(data, annotation, strict=strict)
    except DeserializationError as caught:
        # An annotation nothing can build is a mistake in the code, not bad data
        if caught.error_name == "DESERIALIZE_UNSUPPORTED_ANNOTATION":
            raise
        return False

    # 2. Nothing went wrong
    return True


_DESIGN_NOTES = """
# is_deserializable — Ask Before Building

## Purpose
Check a configuration or a message against a type without a `try/except`.

## An Unsupported Annotation Is Not "No"
`is_deserializable(1, complex)` is a bug at the call, so the card passes through.
It is found only when the data reaches that annotation, and a union member that
is unsupported stays one failed member among the others.

## A Real Run
The same reasoning as `is_serializable`: it performs the build and discards
the result, so it cannot disagree with `deserialize`.

## What It Does Not Hide
Only `DeserializationError` means "no". A `ParamError` (a broken field
declaration) is a bug in the class and passes through.
"""
