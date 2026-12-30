from typing import Any
# Outers
from .._validations import raise_duplicate_json_key_error


def build_unique_object(
    pairs: list[tuple[str, Any]],
) -> dict[str, Any]:
    """Build the dict of one JSON object, refusing a repeated key.

    Args:
        pairs: The keys and values of the object, in the order of the text.

    Returns:
        The object as a dict.
    """

    # 1. Build the dict the quick way
    result = dict(pairs)

    # 2. A shorter dict means that a key was repeated
    if len(result) == len(pairs):
        return result

    # 3. Name the first repeated key (`set.add` returns None, so a new key is only recorded)
    seen: set[str] = set()
    repeated = next(key for key, _ in pairs if key in seen or seen.add(key))
    raise_duplicate_json_key_error(repeated)


_DESIGN_NOTES = """
# build_unique_object — The `object_pairs_hook` of Strict Reading

## Purpose
`json.loads` calls it for every object. The lengths are compared first, so a valid
file pays for one `dict()` and one comparison.
"""
