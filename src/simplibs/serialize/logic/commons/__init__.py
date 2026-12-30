from .describe_annotation import describe_annotation


_DESIGN_NOTES = """
# Serialize Logic Commons Sub-Package

## Purpose
What the logic shares among its domains and the layers above it use too. It has no
underscore because `rules/` imports from it; what only `logic/` uses is in `_commons/`.

## Internal Components Registry

| Component             | Type     | Description                                          |
| :-------------------- | :------- | :--------------------------------------------------- |
| `describe_annotation` | Function | An annotation in words, for cards and descriptions.  |
"""
