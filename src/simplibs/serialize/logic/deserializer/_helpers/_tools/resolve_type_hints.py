import inspect
from typing import Any, Generic, get_args, get_origin, get_type_hints, is_typeddict
# Inners
from .substitute_type_vars import substitute_type_vars


def resolve_type_hints(
    annotation: Any
) -> dict[str, Any]:
    """Return the real types of the fields of a class, with type variables filled in.

    Args:
        annotation: A dataclass, `NamedTuple` or `TypedDict`, or a parameterized
            generic one such as `Box[int]`.

    Returns:
        Field name → annotation. Forward references are resolved and
        `Annotated` is kept, so that its rules still run. A field inherited from
        `Box[int]` is an `int`.

    Raises:
        Exception: Whatever `typing.get_type_hints` raises for a reference it
            cannot resolve (the caller turns it into a card).
    """

    # 1. The class itself, for `Box[int]` the class `Box`
    origin = get_origin(annotation)
    cls = annotation if origin is None else origin

    # 2. `include_extras` keeps `Annotated[...]`; without it the rules are lost
    hints = get_type_hints(cls, include_extras=True)

    # 3. `Box[int]` fills the type variable `T` of `Box` with `int`
    parameters = getattr(cls, "__parameters__", ())
    mapping = dict(zip(parameters, get_args(annotation) if origin is not None else ()))
    result = {name: substitute_type_vars(hint, mapping) for name, hint in hints.items()}

    # 4. A TypedDict copies the keys of its parents, so its own annotations
    #    cannot tell which keys are redeclared; other classes can
    own = {} if is_typeddict(cls) else inspect.get_annotations(cls)

    # 5. What is inherited from a parent is resolved the way the parent was
    #    subscripted. Reversed, so that the first parent wins
    for base in reversed(cls.__dict__.get("__orig_bases__", cls.__bases__)):
        parent = get_origin(base) or base
        if not isinstance(parent, type) or parent in (object, Generic):
            continue

        # 5.1 The parent's arguments may use this class's own variables
        arguments = tuple(substitute_type_vars(item, mapping) for item in get_args(base))
        inherited = resolve_type_hints(parent[arguments] if arguments else parent)
        declared = get_type_hints(parent, include_extras=True)

        # 5.2 Only the fields this class did not declare again
        for name, hint in declared.items():
            if name not in own and name in hints and hints[name] == hint:
                result[name] = inherited[name]

    return result


_DESIGN_NOTES = """
# resolve_type_hints — What Each Field Really Is

## Purpose
`field.type` can be a string (`from __future__ import annotations`) and a
forward reference; `get_type_hints` turns both into real types.

## `include_extras=True`
`get_type_hints(cls)` with its default strips `Annotated[T, rule]` to `T`, which
would throw away every rule on every dataclass field.

## Generic Classes
`Box[int]` has a field `item: T`; the hint is `T` until `Box`'s parameters are
matched with `int`. Bare `Box` leaves `T` to its bound, or `Any`.

## Inherited Fields
In `class IntBox(Box[int])` the hint of `item` is still `T`; only
`__orig_bases__` remembers the `int`. Each parent is resolved on its own, so the
same variable may stand for different types at different levels.
A generic `TypedDict` parent can be followed only from Python 3.12, where
`TypedDict` classes keep `__orig_bases__`; on 3.11 such a key is checked against
the variable's constraints, bound, or `Any`.
"""
