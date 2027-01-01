import json
from datetime import date, datetime, time, timedelta, timezone
from uuid import UUID

import pytest
from kiota_serialization_json.json_parse_node import JsonParseNode
from ..helpers import OfficeLocation, Team, User


def test_get_str_value():
    parse_node = JsonParseNode("Diego Siciliani")
    result = parse_node.get_str_value()
    assert result == "Diego Siciliani"


def test_get_int_value():
    parse_node = JsonParseNode(1454)
    result = parse_node.get_int_value()
    assert result == 1454


def test_get_bool_value():
    parse_node = JsonParseNode(False)
    result = parse_node.get_bool_value()
    assert result is False


def test_get_float_value_from_float():
    """
    This test is to ensure that the get_float_value method returns a float when the value is a float
    """
    parse_node = JsonParseNode(44.6)
    result = parse_node.get_float_value()
    assert isinstance(result, float)
    assert result == 44.6


def test_get_child_node_not_found():
    parse_node = JsonParseNode({"name": "Jane Smith"})
    result = parse_node.get_child_node("age")
    assert result is None


def test_get_child_node_empty_name():
    parse_node = JsonParseNode({"": "John Smith"})
    result = parse_node.get_child_node("")
    assert result is not None
    assert result.get_str_value() == "John Smith"


@pytest.mark.parametrize("value", [0, 10, 100])
def test_get_float_value(value: int):
    """
    Consider an OpenAPI Specification using the type: number and format: float or double
    Note: The OpenAPI Specification also allows for the use of the type: integer and format: int32 or int64

    Consider an API with Price data [0, 0.5, 1, 1.5, 2] and so on
    In this case, the contract must define the type as a number, with a hint of float or double as the format

    Kiota should be able to parse the response as a float, even if the value is an integer, because it's still a number.
    """
    parse_node = JsonParseNode(value)
    result = parse_node.get_float_value()
    assert isinstance(result, float)
    assert result == float(value)


def test_get_uuid_value():
    parse_node = JsonParseNode("f58411c7-ae78-4d3c-bb0d-3f24d948de41")
    result = parse_node.get_uuid_value()
    assert result == UUID("f58411c7-ae78-4d3c-bb0d-3f24d948de41")


@pytest.mark.parametrize("value", ["", " ", "  ", "2022-01-0"])
def test_get_datetime_value_returns_none_with_invalid_str(value: str):
    parse_node = JsonParseNode(value)
    result = parse_node.get_datetime_value()
    assert result is None


def test_get_datetime_value():
    parse_node = JsonParseNode("2022-01-27T12:59:45.596117")
    result = parse_node.get_datetime_value()
    assert isinstance(result, datetime)


def test_get_date_value():
    parse_node = JsonParseNode("2015-04-20")
    result = parse_node.get_date_value()
    assert isinstance(result, date)
    assert str(result) == "2015-04-20"


def test_get_time_value():
    parse_node = JsonParseNode("12:59:45.596117")
    result = parse_node.get_time_value()
    assert isinstance(result, time)
    assert str(result) == "12:59:45.596117"


def test_get_timedelta_value():
    parse_node = JsonParseNode("PT30S")
    result = parse_node.get_timedelta_value()
    assert isinstance(result, timedelta)
    assert str(result) == "0:00:30"


@pytest.mark.parametrize("value", ["50001140846:00021", "P1000000000D"])
def test_get_timedelta_value_out_of_range(value):
    parse_node = JsonParseNode(value)
    assert parse_node.get_timedelta_value() is None


def test_get_collection_of_primitive_values():
    parse_node = JsonParseNode([12.1, 12.2, 12.3, 12.4, 12.5])
    result = parse_node.get_collection_of_primitive_values(float)
    assert result == [12.1, 12.2, 12.3, 12.4, 12.5]


def test_get_collection_of_primitive_values_no_type():
    parse_node = JsonParseNode(["One", "Two", "Three", "Four", "Five"])
    result = parse_node.get_collection_of_primitive_values(None)
    assert result == ["One", "Two", "Three", "Four", "Five"]


@pytest.mark.parametrize("raw_value", [None, ""])
def test_get_collection_of_primitive_values_none_or_empty_string(raw_value):
    parse_node = JsonParseNode(raw_value)
    assert parse_node.get_collection_of_primitive_values(str) == []


@pytest.mark.parametrize(
    "raw_value",
    [42, True, {"a": 1}, "null", "42", "true", '{"a": 1}'],
)
def test_get_collection_of_primitive_values_non_list_returns_empty(raw_value):
    parse_node = JsonParseNode(raw_value)
    assert parse_node.get_collection_of_primitive_values(str) == []


@pytest.mark.parametrize("raw_value", ["not-json", "[1, 2", "{broken"])
def test_get_collection_of_primitive_values_invalid_json_string(raw_value):
    parse_node = JsonParseNode(raw_value)
    assert parse_node.get_collection_of_primitive_values(str) == []


def test_get_collection_of_primitive_values_json_array_string():
    assert JsonParseNode('["a", "b"]').get_collection_of_primitive_values(str) == ["a", "b"]
    assert JsonParseNode("[1, 2, 3]").get_collection_of_primitive_values(int) == [1, 2, 3]


def test_get_bytes_value():
    parse_node = JsonParseNode("U2Ftd2VsIGlzIHRoZSBiZXN0")
    result = parse_node.get_bytes_value()
    assert result == b"Samwel is the best"


def test_get_bytes_value_empty_string():
    parse_node = JsonParseNode("")
    result = parse_node.get_bytes_value()
    assert result == b""


def test_get_bytes_value_non_string_returns_none():
    parse_node = JsonParseNode({"test": 1})
    result = parse_node.get_bytes_value()
    assert result is None


def test_get_collection_of_enum_values():
    parse_node = JsonParseNode(["dunhill", "oval"])
    result = parse_node.get_collection_of_enum_values(OfficeLocation)
    assert isinstance(result, list)
    assert result == [OfficeLocation.Dunhill, OfficeLocation.Oval]


def test_get_collection_of_enum_values_from_csv_string():
    """Flags enums may be serialized as a comma-separated string."""
    parse_node = JsonParseNode("dunhill,oval")
    result = parse_node.get_collection_of_enum_values(OfficeLocation)
    assert isinstance(result, list)
    assert result == [OfficeLocation.Dunhill, OfficeLocation.Oval]


def test_get_collection_of_enum_values_from_csv_string_with_spaces():
    """Flags enums may have spaces around the comma separator."""
    parse_node = JsonParseNode("dunhill, oval")
    result = parse_node.get_collection_of_enum_values(OfficeLocation)
    assert isinstance(result, list)
    assert result == [OfficeLocation.Dunhill, OfficeLocation.Oval]


def test_get_collection_of_enum_values_from_single_string():
    """A flags enum with a single value is still serialized as a plain string."""
    parse_node = JsonParseNode("dunhill")
    result = parse_node.get_collection_of_enum_values(OfficeLocation)
    assert isinstance(result, list)
    assert result == [OfficeLocation.Dunhill]


def test_get_collection_of_enum_values_from_empty_string():
    """An empty string should return an empty list."""
    parse_node = JsonParseNode("")
    result = parse_node.get_collection_of_enum_values(OfficeLocation)
    assert result == []


def test_get_collection_of_enum_values_from_csv_string_with_unknown_member():
    """Unknown members in a CSV string should be silently skipped."""
    parse_node = JsonParseNode("dunhill,unknownValue,oval")
    result = parse_node.get_collection_of_enum_values(OfficeLocation)
    assert isinstance(result, list)
    assert result == [OfficeLocation.Dunhill, OfficeLocation.Oval]


def test_get_enum_value():
    parse_node = JsonParseNode("dunhill")
    result = parse_node.get_enum_value(OfficeLocation)
    assert isinstance(result, OfficeLocation)
    assert result == OfficeLocation.Dunhill


def test_get_enum_value_for_key_not_found():
    parse_node = JsonParseNode("whitehouse")
    result = parse_node.get_enum_value(OfficeLocation)
    assert result is None


def test_get_anythin_does_not_convert_numeric_chars_to_datetime():
    parse_node = JsonParseNode("1212")
    result = parse_node.try_get_anything("1212")
    assert isinstance(result, str)
    assert result == "1212"


def test_get_anythin_does_not_convert_any_length_numeric_chars_to_datetime():
    parse_node = JsonParseNode("1212")
    result1 = parse_node.try_get_anything("1212")
    parse_node_two = JsonParseNode("-PT15M")
    result2 = parse_node_two.try_get_anything("-PT15M")
    parse_node_three = JsonParseNode("20081008")
    result3 = parse_node_three.try_get_anything("20081008")
    parse_node_four = JsonParseNode("1011317")
    result4 = parse_node_four.try_get_anything("1011317")
    assert isinstance(result1, str)
    assert result1 == "1212"
    assert isinstance(result2, str)
    assert result2 == "-PT15M"
    assert isinstance(result3, str)
    assert result3 == "20081008"
    assert isinstance(result4, str)
    assert result4 == "1011317"


def test_get_anythin_does_convert_date_string_to_datetime():
    parse_node = JsonParseNode("2023-10-05T14:48:00.000Z")
    result = parse_node.try_get_anything("2023-10-05T14:48:00.000Z")
    assert isinstance(result, datetime)
    # there is an issue with parsing the original iso string (Z not supported < 3.11)
    assert result == datetime(2023, 10, 5, 14, 48, tzinfo=timezone.utc)


@pytest.mark.parametrize(
    "value",
    [
        # microsoftgraph/msgraph-sdk-python#1340: text values coerced to
        # datetime.time via lenient time.fromisoformat (3.11+ accepts an
        # hour plus a UTC-offset-looking suffix or a fraction separator)
        "19-2026",  # invoice number, parsed as time(19, 0) at offset -20:26
        "100-012863299",  # invoice number
        "23.085",  # parsed as time(23, 0, 0, 85000)
        "11.0",  # version string, parsed as time(11, 0)
        # coerced to timedelta via parse_timedelta_from_iso_format
        "PT",  # country code, parsed as an empty ISO 8601 duration
        "10:30",  # parsed as hh:mm
        # microsoft/kiota-python#487: 32-hex string coerced to UUID
        "d41d8cd98f00b204e9800998ecf8427e",
        # date-like fragments must not be parsed as dates
        "12-25",
        "2023-10",
    ],
)
def test_get_anything_does_not_coerce_text_values(value):
    parse_node = JsonParseNode(value)
    result = parse_node.try_get_anything(value)
    assert isinstance(result, str)
    assert result == value


def test_get_anything_converts_date_only_string_to_datetime():
    parse_node = JsonParseNode("2023-10-05")
    result = parse_node.try_get_anything("2023-10-05")
    assert isinstance(result, datetime)
    assert result == datetime(2023, 10, 5, 0, 0)


@pytest.mark.parametrize(
    "value,expected",
    [
        # date + time, no offset
        ("2023-10-05T14:48:00", datetime(2023, 10, 5, 14, 48)),
        ("2023-10-05T14:48:00.123456", datetime(2023, 10, 5, 14, 48, 0, 123456)),
        # date + time + UTC offset
        ("2023-10-05T14:48:00Z", datetime(2023, 10, 5, 14, 48, tzinfo=timezone.utc)),
        ("2023-10-05T14:48:00+00:00", datetime(2023, 10, 5, 14, 48, tzinfo=timezone.utc)),
        # date + time + non-UTC offset
        (
            "2023-10-05T14:48:00+02:00",
            datetime(2023, 10, 5, 14, 48, tzinfo=timezone(timedelta(hours=2))),
        ),
        (
            "2023-10-05T14:48:00.123456-05:00",
            datetime(2023, 10, 5, 14, 48, 0, 123456, tzinfo=timezone(timedelta(hours=-5))),
        ),
        # lowercase t separator
        ("2023-10-05t14:48:00Z", datetime(2023, 10, 5, 14, 48, tzinfo=timezone.utc)),
        # space separator (RFC 3339 permits it for readability)
        (
            "2023-10-05 14:48:00+02:00",
            datetime(2023, 10, 5, 14, 48, tzinfo=timezone(timedelta(hours=2))),
        ),
    ],
)
def test_get_anything_converts_datetime_with_time_and_offset_variations(value, expected):
    parse_node = JsonParseNode(value)
    result = parse_node.try_get_anything(value)
    assert isinstance(result, datetime)
    assert result == expected


def test_get_anything_converts_canonical_uuid_string():
    parse_node = JsonParseNode("8f841f30-e6e3-439a-a812-ebd369559c36")
    result = parse_node.try_get_anything("8f841f30-e6e3-439a-a812-ebd369559c36")
    assert isinstance(result, UUID)
    assert result == UUID("8f841f30-e6e3-439a-a812-ebd369559c36")


def test_get_object_value(user1_json):
    parse_node = JsonParseNode(json.loads(user1_json))
    result = parse_node.get_object_value(User)
    assert isinstance(result, User)
    assert result.id == UUID("8f841f30-e6e3-439a-a812-ebd369559c36")
    assert result.office_location == OfficeLocation.Dunhill
    assert isinstance(result.updated_at, datetime)
    assert isinstance(result.birthday, date)
    assert result.business_phones == ["+1 205 555 0108"]
    assert result.is_active is True
    assert result.mobile_phone is None
    assert (
        result.additional_data["additional_data"]["@odata.context"] ==
        "https://graph.microsoft.com/v1.0/$metadata#users/$entity"
    )
    assert result.additional_data["additional_data"]["manager"] == {
        "id": UUID("8f841f30-e6e3-439a-a812-ebd369559c36"),
        "updated_at": datetime(2022, 1, 27, 12, 59, 45, 596117, timezone.utc),
        "is_active": True,
    }
    assert result.additional_data["additional_data"]["approvers"] == [
        {
            "id":
            UUID("8f841f30-e6e3-439a-a812-ebd369559c36"),
            "updated_at": datetime(2022, 1, 27, 12, 59, 45, 596117, timezone.utc),
            "is_active":
            True,
        },
        {
            "display_name": "John Doe",
            "age": 32
        },
    ]
    assert result.additional_data["additional_data"]["data"] == {
        "groups": [{
            "friends": [{
                "display_name": "John Doe",
                "age": 32
            }]
        }]
    }


def test_get_collection_of_object_values(users_json):
    parse_node = JsonParseNode(json.loads(users_json))
    result = parse_node.get_collection_of_object_values(User)
    assert isinstance(result[0], User)
    assert result[0].id == UUID("8f841f30-e6e3-439a-a812-ebd369559c36")
    assert result[0].office_location == OfficeLocation.Dunhill
    assert isinstance(result[0].updated_at, datetime)
    assert isinstance(result[0].birthday, date)
    assert result[0].business_phones == ["+1 205 555 0108"]
    assert result[0].is_active is True
    assert result[0].mobile_phone is None


def test_hooks_run_for_nested_objects():
    seen = []
    parse_node = JsonParseNode(json.loads('{"lead": {"mobile_phone": "+1 234 567 891"}}'))
    parse_node.on_before_assign_field_values = lambda value: seen.append(type(value).__name__)
    parse_node.on_after_assign_field_values = lambda value: seen.append(type(value).__name__)
    team = parse_node.get_object_value(Team)
    assert team.lead.mobile_phone == "+1 234 567 891"
    assert seen == ["Team", "User", "User", "Team"]


@pytest.mark.parametrize("text", ["2:00:00", "2 days, 0:00:00.000001"])
def test_timedelta_reader_rejects_native_wire_format(text):
    assert JsonParseNode(text).get_timedelta_value() is None


def test_negative_iso_duration_below_native_range():
    text = "-P999999999DT1S"
    assert JsonParseNode(text).get_timedelta_value() is None
