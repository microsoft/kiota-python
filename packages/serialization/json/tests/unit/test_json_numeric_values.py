import json

import pytest

from kiota_serialization_json.json_parse_node import JsonParseNode
from kiota_serialization_json.json_parse_node_factory import JsonParseNodeFactory


@pytest.mark.parametrize("value", [True, False])
@pytest.mark.parametrize("getter", ["get_int_value", "get_float_value"])
def test_numeric_getters_reject_booleans(value, getter):
    assert getattr(JsonParseNode(value), getter)() is None


@pytest.mark.parametrize("value", [True, False])
@pytest.mark.parametrize("getter", ["get_int_value", "get_float_value"])
def test_numeric_child_values_reject_json_booleans(value, getter):
    content = json.dumps({"number": value}).encode("utf-8")
    root = JsonParseNodeFactory().get_root_parse_node("application/json", content)
    child = root.get_child_node("number")
    assert child is not None
    assert getattr(child, getter)() is None


@pytest.mark.parametrize("primitive_type", [int, float])
@pytest.mark.parametrize("encoded", [False, True])
def test_numeric_collections_reject_booleans(primitive_type, encoded):
    values = [1, True, False, 0]
    node = JsonParseNode(json.dumps(values) if encoded else values)
    result = node.get_collection_of_primitive_values(primitive_type)
    assert result == [primitive_type(1), None, None, primitive_type(0)]


@pytest.mark.parametrize("value", [0, 1, -1, 1234567890123456789])
def test_integer_values_preserve_numeric_types(value):
    result = JsonParseNode(value).get_int_value()
    assert type(result) is int
    assert result == value


@pytest.mark.parametrize("value", [0, 1, -1, 0.0, 1.25, -1.25])
def test_float_values_preserve_numbers(value):
    result = JsonParseNode(value).get_float_value()
    assert type(result) is float
    assert result == float(value)


@pytest.mark.parametrize("value", [None, "1", [], {}])
@pytest.mark.parametrize("getter", ["get_int_value", "get_float_value"])
def test_numeric_getters_preserve_non_number_handling(value, getter):
    assert getattr(JsonParseNode(value), getter)() is None


@pytest.mark.parametrize("value", [True, False])
def test_boolean_values_remain_booleans(value):
    assert JsonParseNode(value).get_bool_value() is value


@pytest.mark.parametrize("primitive_type", [bool, None])
def test_boolean_collections_remain_booleans(primitive_type):
    result = JsonParseNode([True, False]).get_collection_of_primitive_values(primitive_type)
    assert result is not None
    assert result[0] is True
    assert result[1] is False
