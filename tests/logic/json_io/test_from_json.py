import json
import math
from dataclasses import dataclass
from datetime import date

import pytest

from simplibs.serialize import DeserializationError, from_json


@dataclass
class Point:
    x: int
    y: int


# ---------- valid text ----------

def test_text_becomes_a_dataclass():
    assert from_json('{"x": 1, "y": 2}', Point) == Point(1, 2)


@pytest.mark.parametrize(
    "text, annotation, expected",
    [
        pytest.param("[1, 2]", list[int], [1, 2], id="list"),
        pytest.param('{"a": 1}', dict[str, int], {"a": 1}, id="dict"),
        pytest.param('["2026-01-02"]', list[date], [date(2026, 1, 2)], id="dates"),
        pytest.param("5", int, 5, id="top_level_number"),
        pytest.param('"abc"', str, "abc", id="top_level_text"),
        pytest.param("null", int | None, None, id="null"),
        pytest.param('[{"x": 1, "y": 2}]', list[Point], [Point(1, 2)], id="list_of_dataclasses"),
    ],
)
def test_text_becomes_what_the_annotation_asks_for(text, annotation, expected):
    assert from_json(text, annotation) == expected


def test_utf8_bytes_are_accepted():
    assert from_json('{"x": 1, "y": 2}'.encode("utf-8"), Point) == Point(1, 2)


def test_non_ascii_text_survives():
    assert from_json('"č"', str) == "č"


# ---------- a byte order mark ----------

def test_a_bom_in_front_of_text_is_not_part_of_the_json():
    assert from_json("\ufeff[1, 2]", list[int]) == [1, 2]


def test_a_bom_in_front_of_bytes_is_not_part_of_the_json():
    assert from_json(b"\xef\xbb\xbf[1, 2]", list[int]) == [1, 2]


# ---------- text that is no JSON ----------

@pytest.mark.parametrize(
    "text",
    ['{"x": 1,}', "{'x': 1}", "", "   ", "[1, 2", "not json"],
    ids=["trailing_comma", "single_quotes", "empty", "blank", "unclosed", "plain_words"],
)
def test_invalid_text_is_an_invalid_json_card(text):
    with pytest.raises(DeserializationError) as caught:
        from_json(text, Point)

    assert caught.value.error_name == "DESERIALIZE_INVALID_JSON"
    assert caught.value.label == "json_str"


def test_the_card_names_line_and_column_and_shows_the_text_around_the_mistake():
    with pytest.raises(DeserializationError) as caught:
        from_json('{\n  "x": 1\n  "y": 2\n}', Point)

    assert "line 3, column 3" in str(caught.value.problem)
    assert '"y": 2' in caught.value.value


def test_invalid_bytes_are_an_invalid_json_card():
    with pytest.raises(DeserializationError) as caught:
        from_json(b'"\xff"', str)

    assert caught.value.error_name == "DESERIALIZE_INVALID_JSON"


# How deep `json.loads` can go depends on the Python version and, from 3.14, on the size of the
# thread's stack (with an unlimited stack there is no practical limit), so the error is injected
def test_a_recursion_error_from_the_parser_is_the_same_card(monkeypatch):
    overflow = RecursionError("maximum recursion depth exceeded")

    def parser_out_of_stack(*args, **kwargs):
        raise overflow

    monkeypatch.setattr(json, "loads", parser_out_of_stack)

    with pytest.raises(DeserializationError) as caught:
        from_json("[[]]", list)

    assert caught.value.error_name == "DESERIALIZE_INVALID_JSON"
    assert caught.value.__cause__ is overflow


# ---------- valid JSON of the wrong shape ----------

def test_json_that_does_not_fit_the_type_is_a_card_with_the_location():
    with pytest.raises(DeserializationError) as caught:
        from_json('{"x": "bad", "y": 2}', Point)

    assert caught.value.error_name == "DESERIALIZE_WRONG_TYPE"
    assert caught.value.label == "$.x"


def test_an_unknown_key_is_an_error_when_strict():
    with pytest.raises(DeserializationError) as caught:
        from_json('{"x": 1, "y": 2, "z": 3}', Point)

    assert caught.value.error_name == "DESERIALIZE_UNKNOWN_FIELD"


def test_an_unknown_key_is_ignored_when_not_strict():
    assert from_json('{"x": 1, "y": 2, "z": 3}', Point, strict=False) == Point(1, 2)


# ---------- nan is read ----------

def test_nan_and_infinity_are_read_when_allowed() -> None:
    assert math.isnan(from_json("NaN", float, allow_nan=True))
    assert from_json("[Infinity, -Infinity]", list[float], allow_nan=True) == [math.inf, -math.inf]


@pytest.mark.parametrize("text", ["NaN", "Infinity", "-Infinity"])
def test_a_non_finite_constant_is_refused_by_default(text: str) -> None:
    with pytest.raises(DeserializationError) as caught:
        from_json(text, float)

    assert caught.value.error_name == "DESERIALIZE_NON_FINITE_NUMBER"


def test_a_repeated_key_is_refused_when_strict() -> None:
    with pytest.raises(DeserializationError) as caught:
        from_json('{"a": {"b": 1, "b": 2}}', dict)

    assert caught.value.error_name == "DESERIALIZE_DUPLICATE_JSON_KEY"


def test_the_last_of_two_keys_wins_when_not_strict() -> None:
    assert from_json('{"a": 1, "a": 2}', dict, strict=False) == {"a": 2}


def test_an_unsupported_annotation_is_a_card():
    with pytest.raises(DeserializationError) as caught:
        from_json("1", complex)

    assert caught.value.error_name == "DESERIALIZE_UNSUPPORTED_ANNOTATION"
