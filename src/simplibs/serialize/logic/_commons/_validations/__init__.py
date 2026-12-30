from .raise_invalid_field_options_error import raise_invalid_field_options_error
from .raise_number_too_large_error import raise_number_too_large_error


_DESIGN_NOTES = """
# Shared Helpers Validations Sub-Package

## Purpose
The diagnostic raisers of the shared code.

## Internal Components Registry

| Component                           | Type     | Description                                                   |
| :---------------------------------- | :------- | :------------------------------------------------------------ |
| `raise_invalid_field_options_error` | Function | A dataclass field with broken serialize options (`ParamError`). |
| `raise_number_too_large_error`      | Function | An integer with too many digits to write.                       |

## Which Error Class
Broken field options are a `ParamError`: the mistake is in the class definition, not in
the data, and it is raised in both directions. A number too large to write is a
`SerializationError`; it is shared by `serializer` and `json_io`.
"""
