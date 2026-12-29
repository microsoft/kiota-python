from enum import Enum, IntEnum

import pytest

from kiota_serialization_json.json_parse_node_factory import JsonParseNodeFactory
from kiota_serialization_json.json_serialization_writer import JsonSerializationWriter


class WireStatus(Enum):
    NotStarted = "not-started"
    Ready = "running"
    Running = "ready"
    Empty = ""


class DefaultingStatus(Enum):
    Known = "wire-known"
    Unknown = "unknown"

    @classmethod
    def _missing_(cls, value):
        return cls.Unknown


class EmptyStatus(str, Enum):
    pass


class Flag(Enum):
    On = True
    Off = False


class IntState(IntEnum):
    Negative = -1
    Pending = 0
    Completed = 1


@pytest.mark.parametrize("member", list(WireStatus))
def test_enum_writer_reader_round_trip(member):
    writer = JsonSerializationWriter()
    writer.write_enum_value("status", member)
    root = JsonParseNodeFactory().get_root_parse_node(
        "application/json", writer.get_serialized_content()
    )
    assert root.get_child_node("status").get_enum_value(WireStatus) is member


def test_enum_array_uses_declared_wire_values():
    values = [WireStatus.NotStarted, WireStatus.Ready, WireStatus.Empty]
    writer = JsonSerializationWriter()
    writer.write_collection_of_enum_values("statuses", values)
    root = JsonParseNodeFactory().get_root_parse_node(
        "application/json", writer.get_serialized_content()
    )
    assert root.get_child_node("statuses").get_collection_of_enum_values(WireStatus) == values


def test_enum_csv_uses_declared_wire_values():
    node = JsonParseNodeFactory().get_root_parse_node("application/json", b'"not-started,running"')
    assert node.get_collection_of_enum_values(WireStatus) == [
        WireStatus.NotStarted, WireStatus.Ready
    ]


def test_enum_value_lookup_preserves_name_fallback_and_unknown_result():
    factory = JsonParseNodeFactory()
    known = factory.get_root_parse_node("application/json", b'"Known"')
    unknown = factory.get_root_parse_node("application/json", b'"not-a-member"')
    assert known.get_enum_value(DefaultingStatus) is DefaultingStatus.Known
    assert unknown.get_enum_value(DefaultingStatus) is None


@pytest.mark.parametrize("payload", [b'null', b'""', b'"unknown"'])
def test_enum_without_options_retains_no_value(payload):
    node = JsonParseNodeFactory().get_root_parse_node("application/json", payload)
    assert node.get_enum_value(EmptyStatus) is None


@pytest.mark.parametrize("member", list(IntState))
def test_int_enum_root_value_round_trip(member):
    writer = JsonSerializationWriter()
    writer.write_enum_value(None, member)
    node = JsonParseNodeFactory().get_root_parse_node(
        "application/json", writer.get_serialized_content()
    )
    assert node.get_enum_value(IntState) is member


@pytest.mark.parametrize("member", list(IntState))
def test_int_enum_property_round_trip(member):
    writer = JsonSerializationWriter()
    writer.write_enum_value("state", member)
    root = JsonParseNodeFactory().get_root_parse_node(
        "application/json", writer.get_serialized_content()
    )
    assert root.get_child_node("state").get_enum_value(IntState) is member


def test_int_enum_collection_round_trip():
    values = [IntState.Completed, IntState.Negative, IntState.Pending]
    writer = JsonSerializationWriter()
    writer.write_collection_of_enum_values("states", values)
    root = JsonParseNodeFactory().get_root_parse_node(
        "application/json", writer.get_serialized_content()
    )
    assert root.get_child_node("states").get_collection_of_enum_values(IntState) == values


def test_int_enum_unknown_number_returns_none():
    node = JsonParseNodeFactory().get_root_parse_node("application/json", b"7")
    assert node.get_enum_value(IntState) is None


def test_boolean_does_not_match_int_enum():
    node = JsonParseNodeFactory().get_root_parse_node("application/json", b"true")
    assert node.get_enum_value(IntState) is None


@pytest.mark.parametrize("raw", [b"1", b"0"])
def test_number_does_not_match_boolean_enum_member(raw):
    node = JsonParseNodeFactory().get_root_parse_node("application/json", raw)
    assert node.get_enum_value(Flag) is None
