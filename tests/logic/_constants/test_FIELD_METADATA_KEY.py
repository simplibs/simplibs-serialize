from simplibs.serialize.logic._constants import FIELD_METADATA_KEY


def test_value():
    assert FIELD_METADATA_KEY == "simplibs.serialize"


def test_is_namespaced():
    assert "." in FIELD_METADATA_KEY
