from ._tools import find_handler
from ._tools import is_plain_class
from ._tools import is_registrable_type
from ._tools import reset_handler


_DESIGN_NOTES = """
# Registry Helpers Sub-Package

## Purpose
Everything that serves the main logic of `registry/` and is not a builder, an encoder, a
shape or a check. The rest of the domain imports from here.

## Internal Components Registry

| Component | Type   | Description                                  |
| :-------- | :----- | :------------------------------------------- |
| `_tools`  | Folder | The small functions the logic calls.         |
"""
