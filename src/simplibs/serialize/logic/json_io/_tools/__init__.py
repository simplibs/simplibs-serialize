from .build_unique_object import build_unique_object


_DESIGN_NOTES = """
# JSON I/O Tools Sub-Package

## Purpose
The small functions the readers hand to `json`.

## Internal Components Registry

| Component             | Type     | Description                                |
| :-------------------- | :------- | :----------------------------------------- |
| `build_unique_object` | Function | One JSON object; a repeated key is refused. |
"""
