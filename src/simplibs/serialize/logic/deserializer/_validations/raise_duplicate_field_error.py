from typing import Any, NoReturn
# Outers
from ....exceptions import DeserializationError
from ...commons import describe_annotation
from ..._commons import format_location, Location


def raise_duplicate_field_error(
    location: Location,
    annotation: Any,
    name: str,
) -> NoReturn:
    """Raise DeserializationError when two fields of a class share one name in the data.

    Args:
        location: Where in the data the object sits.
        annotation: The dataclass.
        name: The shared name.
    """

    # 1. Raise structured DeserializationError wrapping a ValueError
    raise DeserializationError(
        error_name="DESERIALIZE_DUPLICATE_FIELD",
        label=format_location(location),
        value=name,
        problem=f"Two fields of {describe_annotation(annotation)} are read from the same key: {name!r}.",
        expected="A different name in the data for every field.",
        how_to_fix=(
            "Change the alias of one of the fields.",
            "Or exclude one of them with serialized_field(exclude=True).",
        ),
        exception=ValueError,
    )


_DESIGN_NOTES = """
# raise_duplicate_field_error — One Key, Two Fields

## Purpose
Reading one value into both fields would hide a mistake that `serialize` already
refuses (`SERIALIZE_DUPLICATE_KEY`).
"""
