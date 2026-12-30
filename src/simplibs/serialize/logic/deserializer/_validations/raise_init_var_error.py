from typing import Any, NoReturn
# Outers
from ....exceptions import DeserializationError
from ...commons import describe_annotation
from ..._commons import format_location, Location


def raise_init_var_error(
    location: Location,
    annotation: Any,
    name: str,
) -> NoReturn:
    """Raise DeserializationError when building a dataclass would need an `InitVar`.

    Args:
        location: Where in the data the object sits.
        annotation: The dataclass.
        name: The name of the `InitVar`.
    """

    # 1. Raise structured DeserializationError wrapping a ValueError
    raise DeserializationError(
        error_name="DESERIALIZE_INIT_VAR",
        label=format_location(location),
        value=name,
        problem=f"{describe_annotation(annotation)} has an InitVar {name!r}; InitVar is not supported.",
        expected="A dataclass whose InitVars have defaults and are not in the data.",
        how_to_fix=(
            "Give the InitVar a default and leave it out of the data.",
            "Or register a handler for the class with register_type().",
        ),
        exception=ValueError,
    )


_DESIGN_NOTES = """
# raise_init_var_error — A Value That Is Never Stored

## Purpose
An `InitVar` goes into `__post_init__` and is gone, so `serialize` cannot write
it. Reading it would work in one direction only, and an "unknown key" card would
not say what is really wrong.
"""
