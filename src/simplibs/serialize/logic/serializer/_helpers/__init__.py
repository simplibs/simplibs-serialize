from ._tools import sort_items
from ._tools import to_primitive


_DESIGN_NOTES = """
# Serializer Helpers Sub-Package

## Purpose
Everything that serves the main logic of `serializer/` and is not a builder, an encoder, a
shape or a check. The rest of the domain imports from here.

## Internal Components Registry

| Component | Type   | Description                                  |
| :-------- | :----- | :------------------------------------------- |
| `_tools`  | Folder | The small functions the logic calls.         |
"""
