from .Location import Location
from .format_location import format_location
from .get_field_options import get_field_options
from .is_named_tuple import is_named_tuple
from .is_named_tuple_class import is_named_tuple_class
from ._validations import raise_number_too_large_error


_DESIGN_NOTES = """
# Serialize Shared Helpers Sub-Package

Plain imports, no `__all__` (the package root decides what is public).

## Purpose
What both directions need and neither may own. `serializer` and `deserializer` never
import each other, so everything they share is here — private, not part of the API.

## Internal Components Registry

| Component              | Type     | Description                                                                     |
| :--------------------- | :------- | :------------------------------------------------------------------------------ |
| `Location`             | Alias    | The keys and indexes leading from the root to one value.                        |
| `format_location`      | Function | `("items", 2, "name")` → `$.items[2].name`.                                     |
| `get_field_options`    | Function | The name in the data and the exclusion flag of a dataclass field.               |
| `is_named_tuple`       | Function | True for an instance of a `NamedTuple` or `collections.namedtuple`.             |
| `is_named_tuple_class` | Function | The same question about the class.                                              |
| `raise_number_too_large_error` | Function | An integer with too many digits to write (serializer and `json_io`).    |
| `_validations`         | Package  | The raisers: a field declared wrong (`ParamError`), a number too large.         |

## `_commons` and `commons`
What only `logic/` uses is here. What a layer above uses as well, like
`describe_annotation`, lies in `logic/commons/`.
"""
