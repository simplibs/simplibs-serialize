import json
from typing import Any, TypeVar, overload
from simplibs.validate import validate_call
# Outers
from ...annotations import TargetType
from ...exceptions import DeserializationError
from ..deserializer import deserialize
# Inners
from ._tools import build_unique_object
from ._validations import (
    raise_invalid_json_error,
    raise_non_finite_json_error,
)
# Annotations
T = TypeVar("T")


@overload
def from_json(
    json_str: str | bytes,
    annotation: type[T],
    *,
    strict: bool = True,
    allow_nan: bool = False,
) -> T: ...
@overload
def from_json(
    json_str: str | bytes,
    annotation: TargetType,
    *,
    strict: bool = True,
    allow_nan: bool = False,
) -> Any: ...


@validate_call
def from_json(
    json_str: str | bytes,
    annotation: TargetType,
    *,
    strict: bool = True,
    allow_nan: bool = False,
) -> Any:
    """Read JSON text and build a value of the given type from it.

    Args:
        json_str: The JSON text (or UTF-8 bytes).
        annotation: What to build: a class, `list[Point]`, `dict[str, int]`, ...
        strict: As for `deserialize`: unknown keys are an error. A key repeated
            in one JSON object is an error too.
        allow_nan: If False (default), `NaN` and `Infinity` are an error.

    Returns:
        A value of the requested type.

    Raises:
        DeserializationError: If the text is not valid JSON (with line and
            column), repeats a key (`strict=True`), holds `NaN` or `Infinity`
            (`allow_nan=False`), or does not fit the annotation.
    """

    # 1. A BOM in front of text is not part of the JSON (bytes are handled by `json.loads`)
    if isinstance(json_str, str):
        json_str = json_str.removeprefix("\ufeff")
    # 2. Parse; a syntax error becomes a card with a position and an excerpt
    try:
        data = json.loads(
            json_str,
            parse_constant=None if allow_nan else raise_non_finite_json_error,
            object_pairs_hook=build_unique_object if strict else None,
        )
    except DeserializationError:
        raise
    except (ValueError, RecursionError) as caught:
        raise_invalid_json_error(json_str, caught)

    # 3. Build the value
    return deserialize(data, annotation, strict=strict)


_DESIGN_NOTES = """
# from_json — JSON Text to Object

## Purpose
`deserialize` for text: parse, then build.

## As Strict as the Writers
`json.loads` accepts `NaN`, `Infinity` and a repeated key. `to_json` refuses to write
the first two without `allow_nan=True`, and `read_json` refuses them by default, so
this function does the same. A repeated key follows `strict`, the flag that already
says how much the data may differ from what is expected.

## Its Own Cards Pass Through
The hooks raise a `DeserializationError`, which is also a `ValueError`; the first
`except` keeps the parse handler from turning it into "invalid JSON".

## BOM and Depth
A BOM at the start of a `str` is not part of the JSON and is dropped (bytes are
handled by `json.loads` itself). Text nested beyond the interpreter's limit raises a
`RecursionError` inside `json.loads`; it becomes the same invalid-JSON card.
"""
