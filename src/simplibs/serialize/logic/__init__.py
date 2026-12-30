_DESIGN_NOTES = """
# Serialize Logic Sub-Package

Nothing is imported or re-exported here: the package root decides what is public.

## Purpose
All the code that does the work, one folder per domain. The layout follows
`simplibs-file`: `logic/` holds the functions, and `actions/`, `rules/` and
`testing/` — the layers built on top of them — stay at the package root.

## Internal Components Registry

| Folder         | Type    | Description                                                                              |
| :------------- | :------ | :--------------------------------------------------------------------------------------- |
| `commons`      | Package | What the logic shares and `rules/` uses too: `describe_annotation`.                      |
| `_commons`     | Package | Private: what both directions share — `Location`, `format_location`, field options, ... |
| `_constants`   | Package | Private: the fixed words and groups — JSON primitives, the location root, field options. |
| `registry`     | Package | The table of types known by heart, and `register_type` / `unregister_type` to extend it. |
| `fields`       | Package | `serialized_field` — a dataclass field with an alias or excluded from the data.          |
| `serializer`   | Package | The way out: `serialize` and `is_serializable`, with their encoders.                     |
| `deserializer` | Package | The way back: `deserialize` and `is_deserializable`, with their builders.                |
| `json_io`      | Package | JSON text and files: `to_json`, `from_json`, `dump_json_file`, `load_json_file`.         |

## Direction of Dependencies
Each folder may use only the ones above it in this list:

* `commons`, `_commons` and `_constants` use nothing of the library but each other
  and the exceptions.
* `registry` and `fields` use those three.
* `serializer` and `deserializer` use all of those — and **never each other**.
  Everything both directions need lives in `_commons` or `_constants`, not in one of them.
* `json_io` is the only folder that uses `serializer` and `deserializer`, and
  the only one that touches `simplibs-file`.

## The Kinds of Folders
A leading underscore means "not for the outside": `_helpers` (what serves one domain,
with its small functions in `_tools/`), `_validations` (the `raise_*` cards), `_types`
(state objects), `_constants` (fixed tables).

## Families
`_builders`, `_encoders` and `_handlers` are families: many files of one shape, chosen
by one table. Each lies directly in its domain, without a `_helpers/` around it, so the
path to a builder or an encoder stays short and its name says what it holds.

## Why Two Directions Are Two Folders
The way out decides by the value in hand (`_encoders`), the way back by the
annotation asked for (`_builders`). They share an idea, not code, and keeping
them apart means a change to one cannot quietly change the other.
"""
