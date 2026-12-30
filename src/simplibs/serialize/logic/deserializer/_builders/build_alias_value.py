from typing import Any, TypeVar, get_args, get_origin
# Outers
from ..._commons import Location
from .._types import DeserializeContext
from .._helpers import substitute_type_vars, type_var_fallback
from .._validations import raise_unsupported_annotation_error


def build_alias_value(
    data: Any,
    annotation: Any,
    location: Location,
    context: DeserializeContext,
) -> Any:
    """Build a `NewType`, a `type` alias or a `TypeVar`: build what it stands for.

    Args:
        data: The serialized data at this location.
        annotation: The `NewType`, `TypeAliasType` or `TypeVar`.
        location: Where in the data this value sits.
        context: The state of the current `deserialize` call.

    Returns:
        The value built against the underlying annotation.
    """

    # 1. A TypeVar stands for its constraints, its bound, or anything
    if isinstance(annotation, TypeVar):
        target = type_var_fallback(annotation)

    # 2. A NewType wraps a type
    elif hasattr(annotation, "__supertype__"):
        target = annotation.__supertype__

    # 3. `Pair[int]` — the alias's value with its parameters filled in
    elif (origin := get_origin(annotation)) is not None:
        parameters = origin.__type_params__
        if not all(isinstance(parameter, TypeVar) for parameter in parameters):
            raise_unsupported_annotation_error(location, annotation)
        mapping = dict(zip(parameters, get_args(annotation)))
        target = substitute_type_vars(origin.__value__, mapping)

    # 4. A plain `type X = ...` alias holds its type
    else:
        target = annotation.__value__

    # 5. The same data, the same place
    return context.build(data, target, location)


_DESIGN_NOTES = """
# build_alias_value — A Name for Another Annotation

## Purpose
`UserId = NewType("UserId", int)` is an `int` in the data; `type Tree = ...`
(Python 3.12+) is whatever it was defined as. The data does not know the name.

## A Handler for the Name Wins
`register_type(UserId, from_func=...)` is found before this builder is reached.
"""
