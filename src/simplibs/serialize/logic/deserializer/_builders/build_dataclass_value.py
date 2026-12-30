import dataclasses
from collections.abc import Mapping
from typing import Any, get_origin
# Outers
from ....exceptions import SerializeError
from ..._commons import get_field_options, Location
from .._types import DeserializeContext
from .._helpers import has_default, resolve_type_hints
from .._validations import (
    raise_build_failed_error,
    raise_duplicate_field_error,
    raise_init_var_error,
    raise_missing_field_error,
    raise_unknown_field_error,
    raise_wrong_type_error,
)


def build_dataclass_value(
    data: Any,
    annotation: Any,
    location: Location,
    context: DeserializeContext,
) -> Any:
    """Build a dataclass instance from an object, each field against its own type.

    Args:
        data: The serialized data — an object keyed by the names in the data.
        annotation: The dataclass, or a generic one such as `Box[int]`.
        location: Where in the data this value sits.
        context: The state of the current `deserialize` call.

    Returns:
        An instance of the dataclass.
    """

    # 1. A JSON object
    if not isinstance(data, Mapping):
        raise_wrong_type_error(location, annotation, data)

    # 2. The class and the real type of every field (forward references and
    #    type variables resolved, `Annotated` kept so that its rules run)
    cls = annotation if get_origin(annotation) is None else get_origin(annotation)
    try:
        hints = resolve_type_hints(annotation)
    except RecursionError:
        raise
    except Exception as caught:
        raise_build_failed_error(location, annotation, caught)

    # 3. The names first: which keys the class knows and which are absent.
    #    Nothing is built until the keys fit — a union member that cannot win
    #    must not walk the whole subtree before saying so
    present: list[tuple[str, str]] = []  # (attribute, name in the data)
    known: set[str] = set()
    missing: list[str] = []
    for field in dataclasses.fields(cls):
        name, exclude = get_field_options(field)

        # 3.1 Two fields under one name: `serialize` refuses the class, so does the way back
        if not exclude:
            if name in known:
                raise_duplicate_field_error(location, annotation, name)
            known.add(name)

        # 3.2 A derived field (`init=False`) may be in the data; it is never passed in
        if not field.init:
            known.add(name)
            continue

        # 3.3 An excluded field is not data — it must come from its default
        if exclude:
            if not has_default(field):
                missing.append(field.name)  # an excluded field is never in the data: only its attribute name exists
            continue

        # 3.4 A present field is built later; an absent one needs a default
        if name in data:
            present.append((field.name, name))
        elif not has_default(field):
            missing.append(name)

    # 4. An `InitVar` is not a field: it cannot be read from the data
    for attribute, hint in hints.items():
        if isinstance(hint, dataclasses.InitVar) or hint is dataclasses.InitVar:
            required = not has_default(cls.__dataclass_fields__[attribute])
            given = context.strict and attribute in data and attribute not in known
            if required or given:
                raise_init_var_error(location, annotation, attribute)

    # 5. Unknown keys (strict) are reported first: they often explain a missing field
    if context.strict:
        unknown = sorted((key for key in data if key not in known), key=str)
        if unknown:
            raise_unknown_field_error(location, annotation, unknown, missing)
    if missing:
        raise_missing_field_error(location, annotation, missing)

    # 6. Each present field is built against its own type
    kwargs: dict[str, Any] = {
        attribute: context.build(data[name], hints.get(attribute, Any), (*location, name))
        for attribute, name in present
    }

    # 7. Construct — the class may refuse (a `__post_init__`, `validate_dataclass`)
    try:
        return cls(**kwargs)
    except (SerializeError, RecursionError):
        raise
    except Exception as caught:
        raise_build_failed_error(location, annotation, caught)


_DESIGN_NOTES = """
# build_dataclass_value — An Object Becomes a Dataclass

## Purpose
Every field is built against its own type, found under its name in the data.

## Keys Before Values
Missing and unknown keys are decided before any value is built. In a union of
recursive dataclasses, building first would try every member on every level —
time that doubles with each level of the data.

## `InitVar`
Not supported: `serialize` cannot write it (it is not stored), so there is no
round trip. A required one, or one found in strict data, is a card that says so.

## Excluded Without a Default
Such a field can never be built; it is reported as missing, and the card says
why.

## A Rejecting Constructor
A `validate_dataclass` class or a `__post_init__` that raises ends as a card
with the location; its own exception is the cause.

## Recursion Limit
A `RecursionError` is let through unhandled so that excessive nesting always results 
in a clean `DATA_TOO_DEEP` card at the root, regardless of where the limit was hit.
"""
