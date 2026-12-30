from .raise_duplicate_json_key_error import raise_duplicate_json_key_error
from .raise_invalid_json_error import raise_invalid_json_error
from .raise_non_finite_json_error import raise_non_finite_json_error


_DESIGN_NOTES = """
# JSON I/O Validations Sub-Package

## Purpose
The cards for JSON text that cannot be read.

## Internal Components Registry

| Component                        | Type     | Description                                 |
| :------------------------------- | :------- | :------------------------------------------ |
| `raise_duplicate_json_key_error` | Function | One object holds a key twice.               |
| `raise_invalid_json_error`       | Function | The text is not valid JSON: where and what. |
| `raise_non_finite_json_error`    | Function | `NaN` or `Infinity` without `allow_nan`.    |
"""
