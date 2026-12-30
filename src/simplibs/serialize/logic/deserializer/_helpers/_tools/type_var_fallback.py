from typing import Any, TypeVar, Union


def type_var_fallback(
    variable: TypeVar
) -> Any:
    """Return what a type variable stands for when nothing was filled in for it.

    Args:
        variable: A `TypeVar`.

    Returns:
        The union of its constraints, else its bound, else `Any`.
    """

    # 1. `TypeVar("T", int, str)` allows exactly these types
    if variable.__constraints__:
        return Union[variable.__constraints__]

    # 2. A bound is the widest type allowed; without one anything goes
    return variable.__bound__ if variable.__bound__ is not None else Any


_DESIGN_NOTES = """
# type_var_fallback — A Variable Nobody Filled In

## Purpose
Bare `Box`, or a `TypeVar` used directly as an annotation, still says something:
its constraints or its bound. One place decides, so a generic field and a plain
annotation behave the same.
"""
