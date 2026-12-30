import importlib
from pathlib import Path

import pytest

PACKAGE_NAME = "serialize"  # the part after `simplibs.`, filled in by the generator

package = importlib.import_module(f"simplibs.{PACKAGE_NAME}")

EXPECTED: set[str] = {
    # Conversion
    "serialize", "deserialize",
    "is_serializable", "is_deserializable",
    # JSON text and files
    "to_json", "from_json",
    "dump_json_file", "load_json_file",
    # Teaching the library a type
    "register_type", "unregister_type",
    # Dataclass fields
    "serialized_field",
    # Exceptions
    "SerializeError", "SerializationError", "DeserializationError",
    # Types for your own signatures
    "TargetType", "ToHandler", "FromHandler",
}

# The sub-packages of the root: besides the public names the package shows only these.
SUBPACKAGES: set[str] = {"actions", "annotations", "exceptions", "logic", "rules", "testing"}

# The names that are checked to be of the right kind.
CALLABLES: tuple[str, ...] = (
    "serialize", "deserialize", "is_serializable", "is_deserializable", "to_json", "from_json",
    "dump_json_file", "load_json_file", "register_type", "unregister_type", "serialized_field",
)
CLASSES: tuple[str, ...] = ("SerializeError", "SerializationError", "DeserializationError")

# The sub-packages that have an `__all__` of their own.
DOMAINS: dict[str, set[str]] = {
    "actions": {
        "Serialize", "Deserialize", "ToJson", "FromJson",
        "DumpJsonFile", "LoadJsonFile", "DumpJsonFileTo",
    },
    "rules": {"IsSerializable", "IsDeserializable"},
    "testing": {"assert_round_trip"},
}

# The names of the root that come from a sub-package.
ORIGINS: dict[str, str] = {"SerializeError": "exceptions", "TargetType": "annotations"}


def test_the_public_names_are_exactly_the_agreed_ones() -> None:
    assert set(package.__all__) == EXPECTED


def test_no_name_is_listed_twice() -> None:
    assert len(package.__all__) == len(set(package.__all__))


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_every_public_name_exists(name: str) -> None:
    assert hasattr(package, name)


def test_a_star_import_brings_exactly_the_public_names() -> None:
    namespace: dict = {}
    exec(f"from simplibs.{PACKAGE_NAME} import *", namespace)
    namespace.pop("__builtins__")
    assert set(namespace) == EXPECTED


def test_nothing_else_is_public() -> None:
    # Besides the public names, the package shows only its own sub-packages.
    public = {name for name in dir(package) if not name.startswith("_")}
    assert public - set(package.__all__) <= SUBPACKAGES


@pytest.mark.parametrize("name", CALLABLES)
def test_the_functions_are_callable(name: str) -> None:
    assert callable(getattr(package, name))


@pytest.mark.parametrize("name", CLASSES)
def test_the_classes_are_classes(name: str) -> None:
    assert isinstance(getattr(package, name), type)


@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_a_sub_package_lists_exactly_its_agreed_names(domain: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{domain}")
    assert set(module.__all__) == DOMAINS[domain]
    assert len(module.__all__) == len(set(module.__all__))
    assert all(hasattr(module, name) for name in module.__all__)


@pytest.mark.parametrize(("name", "origin"), sorted(ORIGINS.items()))
def test_a_root_name_is_the_very_object_of_its_sub_package(name: str, origin: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{origin}")
    assert getattr(package, name) is getattr(module, name), name


def test_the_package_is_marked_as_typed() -> None:
    assert (Path(package.__file__).parent / "py.typed").is_file()
