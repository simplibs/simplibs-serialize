from ._tools import closest_failure
from ._tools import has_default
from ._tools import is_alias_annotation
from ._tools import is_exact_type_match
from ._tools import is_rule_like
from ._tools import key_candidates
from ._tools import name_json_type
from ._tools import resolve_type_hints
from ._tools import substitute_type_vars
from ._tools import type_var_fallback


_DESIGN_NOTES = """
# Deserializer Helpers Sub-Package

## Purpose
Everything that serves the main logic of `deserializer/` and is not a builder, an encoder, a
shape or a check. The rest of the domain imports from here.

## Internal Components Registry

| Component | Type   | Description                                  |
| :-------- | :----- | :------------------------------------------- |
| `_tools`  | Folder | The small functions the logic calls.         |
"""
