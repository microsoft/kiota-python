from datetime import date, datetime, time, timedelta, timezone
from enum import Enum
from urllib.parse import parse_qs, quote_plus
from uuid import UUID

import pytest

from kiota_serialization_form.form_parse_node import FormParseNode
from kiota_serialization_form.form_parse_node_factory import FormParseNodeFactory
from kiota_serialization_form.form_serialization_writer import FormSerializationWriter
from ..helpers import TestEntity, TestEnum

TEST_USER_FORM: str = (
    "displayName=Megan+Bowen&"
    "numbers=one,two&"
    "givenName=Megan&"
    "accountEnabled=true&"
    "createdDateTime=2017-07-29T03:07:25Z&"
    "jobTitle=Auditor&"
    "mail=MeganB@M365x214355.onmicrosoft.com&"
    "mobilePhone=null&"
    "officeLocation=null&"
    "preferredLanguage=en-US&"
    "surname=Bowen&"
    "workDuration=PT1H&"
    "startWorkTime=08:00:00.0000000&"
    "endWorkTime=17:00:00.0000000&"
    "userPrincipalName=MeganB@M365x214355.onmicrosoft.com&"
    "birthDay=2017-09-04&"
    "deviceNames=device1&deviceNames=device2&" #collection property
    "otherPhones=123456789&otherPhones=987654321&" #collection property for additionalData
    "id=48d31887-5fad-4d73-a9f5-3c356e68a038"
)


@pytest.mark.parametrize("encoded, expected", [
    ("a%2Bb", ["a+b"]),
    ("%252F", ["%2F"]),
    ("a%2Cb", ["a,b"]),
    ("a,b", ["a", "b"]),
    ("Megan+Bowen", ["Megan Bowen"]),
    ("caf%C3%A9", ["café"]),
])
def test_primitive_collection_decodes_each_encoded_value_once(encoded, expected):
    assert FormParseNode(encoded).get_collection_of_primitive_values(str) == expected


def test_primitive_collection_round_trips_repeated_encoded_fields():
    values = ["a+b", "%2F", "a,b", "plain", "Megan Bowen", "café", "a+b"]
    writer = FormSerializationWriter()
    writer.write_collection_of_primitive_values("tags", values)
    root = FormParseNodeFactory().get_root_parse_node(
        "application/x-www-form-urlencoded", writer.get_serialized_content()
    )
    node = root.get_child_node("tags")
    assert node is not None
    assert node.get_collection_of_primitive_values(str) == values


def test_enum_collection_round_trips_encoded_values():
    class EncodedEnum(Enum):
        Plus = "a+b"
        Percent = "%2F"
        Comma = "a,b"

    values = [EncodedEnum.Plus, EncodedEnum.Percent, EncodedEnum.Comma, EncodedEnum.Plus]
    writer = FormSerializationWriter()
    writer.write_collection_of_enum_values("tags", values)
    root = FormParseNodeFactory().get_root_parse_node(
        "application/x-www-form-urlencoded", writer.get_serialized_content()
    )
    node = root.get_child_node("tags")
    assert node is not None
    assert node.get_collection_of_enum_values(EncodedEnum) == values

def test_get_str_value():
    parse_node = FormParseNode("Megan+Bowen")
    result = parse_node.get_str_value()
    assert result == "Megan Bowen"


@pytest.mark.parametrize("value", [
    " north", "north ", " north ", " ", "\t", "\r\n", "\u00a0north\u00a0",
    "north", "+north+", "%20north%20",
])
def test_child_string_preserves_form_value_whitespace(value):
    raw = f"officeLocation={value}"
    expected = parse_qs(raw, keep_blank_values=True)["officeLocation"][0]
    child = FormParseNode(raw).get_child_node("officeLocation")
    assert child is not None
    assert child.get_str_value() == expected


@pytest.mark.parametrize("value", [" north ", "\t", "\r\n", "north"])
def test_object_string_preserves_form_value_whitespace(value):
    raw = f"officeLocation={value}"
    node = FormParseNodeFactory().get_root_parse_node(
        "application/x-www-form-urlencoded", raw.encode("utf-8")
    )
    result = node.get_object_value(TestEntity)
    assert result.office_location == parse_qs(raw, keep_blank_values=True)["officeLocation"][0]


@pytest.mark.parametrize("values", [[" north ", " south "], [" ", "south"], ["north", "south"]])
def test_repeated_strings_preserve_form_value_whitespace(values):
    raw = "&".join(f"deviceNames={value}" for value in values)
    result = FormParseNode(raw).get_object_value(TestEntity)
    assert result.device_names == parse_qs(raw, keep_blank_values=True)["deviceNames"]


def test_get_int_value():
    parse_node = FormParseNode("1454")
    result = parse_node.get_int_value()
    assert result == 1454


@pytest.mark.parametrize(
    "value, expected", [
        ("true", True),
        ("false", False),
        ("TRUE", True),
        ("False", False),
        ("+true", None),
        ("1", None),
        ("0", None),
        ("yes", None),
        ("invalid", None),
        ("null", None),
        ("", None),
    ]
)
def test_get_bool_value(value, expected):
    parse_node = FormParseNode(value)
    result = parse_node.get_bool_value()
    assert result is expected


def test_get_collection_of_boolean_values_with_invalid_entries():
    parse_node = FormParseNode("flags=true&flags=yes&flags=false&flags=1")
    flags_node = parse_node.get_child_node("flags")
    assert flags_node.get_collection_of_primitive_values(bool) == [True, None, False, None]


def test_get_float_value():
    parse_node = FormParseNode("44.6")
    result = parse_node.get_float_value()
    assert result == 44.6


def test_get_uuid_value():
    parse_node = FormParseNode("f58411c7-ae78-4d3c-bb0d-3f24d948de41")
    result = parse_node.get_uuid_value()
    assert result == UUID("f58411c7-ae78-4d3c-bb0d-3f24d948de41")


def test_get_datetime_value():
    parse_node = FormParseNode('2022-01-27T12:59:45.596117')
    result = parse_node.get_datetime_value()
    assert isinstance(result, datetime)


def test_get_date_value():
    parse_node = FormParseNode('2015-04-20')
    result = parse_node.get_date_value()
    assert isinstance(result, date)
    assert str(result) == '2015-04-20'


def test_get_time_value():
    parse_node = FormParseNode('12:59:45.596117')
    result = parse_node.get_time_value()
    assert isinstance(result, time)
    assert str(result) == '12:59:45.596117'


def test_get_timedelta_value():
    parse_node = FormParseNode('PT30S')
    result = parse_node.get_timedelta_value()
    assert isinstance(result, timedelta)
    assert str(result) == '0:00:30'


def test_get_bytes_value():
    parse_node = FormParseNode('SGVsbG8gd29ybGQ%3D')
    result = parse_node.get_bytes_value()
    assert isinstance(result, bytes)
    assert result == b'Hello world'


def test_get_bytes_value_round_trip():
    writer = FormSerializationWriter()
    writer.write_bytes_value('data', b'Hello world')
    content = writer.get_serialized_content().decode('utf-8')
    parse_node = FormParseNode(content)
    result = parse_node.get_child_node('data').get_bytes_value()
    assert result == b'Hello world'


def test_get_bytes_value_invalid_base64():
    parse_node = FormParseNode('abc')
    assert parse_node.get_bytes_value() is None


def test_get_collection_of_bytes_values():
    parse_node = FormParseNode('data=SGVsbG8%3D&data=d29ybGQ%3D')
    result = parse_node.get_child_node('data').get_collection_of_primitive_values(bytes)
    assert result == [b'Hello', b'world']
    
def test_get_collection_of_numerical_primitive_values():
    TEST_FORM_DATA = "numbers=1&numbers=2&numbers=3&"
    parse_node = FormParseNode(TEST_FORM_DATA)
    number_node = parse_node.get_child_node("numbers")
    
    result = number_node.get_collection_of_primitive_values(int)
    assert result == [1, 2, 3]
    
    result = number_node.get_collection_of_primitive_values(str)
    assert result == ["1", "2", "3"]
    
    result = number_node.get_collection_of_primitive_values(float)
    assert result == [1.0, 2.0, 3.0]
    
def test_get_collection_of_boolean_primitive_values():
    TEST_FORM_DATA = "booleans=true&booleans=false&booleans=true&"
    parse_node = FormParseNode(TEST_FORM_DATA)
    boolean_node = parse_node.get_child_node("booleans")
    
    result = boolean_node.get_collection_of_primitive_values(bool)
    assert result == [True, False, True]
    
    result = boolean_node.get_collection_of_primitive_values(str)
    assert result == ["true", "false", "true"]
    
def test_get_collection_of_uuid_primitive_values():
    TEST_FORM_DATA = "uuids=8f841f30-e6e3-439a-a812-ebd369559c36&uuids=8f841f30-e6e3-439a-a812-ebd369559c36&uuids=8f841f30-e6e3-439a-a812-ebd369559c36&"
    parse_node = FormParseNode(TEST_FORM_DATA)
    uuid_node = parse_node.get_child_node("uuids")
    
    result = uuid_node.get_collection_of_primitive_values(UUID)
    assert result == [UUID("8f841f30-e6e3-439a-a812-ebd369559c36"), UUID("8f841f30-e6e3-439a-a812-ebd369559c36"), UUID("8f841f30-e6e3-439a-a812-ebd369559c36")]
    
    result = uuid_node.get_collection_of_primitive_values(str)
    assert result == ["8f841f30-e6e3-439a-a812-ebd369559c36", "8f841f30-e6e3-439a-a812-ebd369559c36", "8f841f30-e6e3-439a-a812-ebd369559c36"]
 
def test_get_collection_of_primitive_values_no_type():
    with pytest.raises(Exception) as excinfo:
        parse_node = FormParseNode("numbers=1&numbers=2&numbers=3&")
        result = parse_node.get_collection_of_primitive_values(None)
    assert "Primitive type for deserialization cannot be null" in str(excinfo.value)
    
def test_get_collection_of_enum_values():
    TEST_FORM_DATA = "numbers=one&numbers=two&numbers=four&"
    parse_node = FormParseNode(TEST_FORM_DATA)
    enum_node = parse_node.get_child_node("numbers")
    
    result = enum_node.get_collection_of_enum_values(TestEnum)
    assert result == [TestEnum.One, TestEnum.Two, TestEnum.Four]
    
def test_get_collection_of_enum_values_invalid_key():
    TEST_FORM_DATA = "numbers=one&numbers=two&numbers=thirty+two&"
    parse_node = FormParseNode(TEST_FORM_DATA)
    enum_node = parse_node.get_child_node("numbers")
    
    with pytest.raises(Exception) as excinfo:
        result = enum_node.get_collection_of_enum_values(TestEnum)
    assert "Invalid value: thirty two" in str(excinfo.value)
    
def test_get_collection_of_object_values():
    parse_node = FormParseNode(TEST_USER_FORM)
    with pytest.raises(Exception) as excinfo:
        result = parse_node.get_collection_of_object_values(TestEntity)
    assert "Collection of object values is not supported " in str(excinfo.value)

def test_get_object_value():
    parse_node = FormParseNode(TEST_USER_FORM)
    result = parse_node.get_object_value(TestEntity)
    assert isinstance(result, TestEntity)
    assert result.id == UUID("48d31887-5fad-4d73-a9f5-3c356e68a038")
    assert result.device_names == ["device1", "device2"]
    assert result.numbers == [TestEnum.One, TestEnum.Two]
    assert result.work_duration == timedelta(hours=1)
    assert result.birthday == date(2017, 9, 4)
    assert result.start_work_time == time(8, 0)
    assert result.end_work_time == time(17, 0)
    assert isinstance(result.created_date_time, datetime)
    assert result.office_location == None
    assert result.additional_data["otherPhones"]
    assert result.additional_data["otherPhones"] == "123456789,987654321"
    assert result.additional_data["mobilePhone"]
    assert result.additional_data["accountEnabled"] == "true"
    assert result.additional_data["jobTitle"] == "Auditor"


@pytest.mark.parametrize("value", ["50001140846:00021", "P1000000000D"])
def test_get_object_value_keeps_out_of_range_duration_as_string(value):
    parse_node = FormParseNode(f"jobTitle=Auditor&extra={value}")
    result = parse_node.get_object_value(TestEntity)
    assert result.additional_data["extra"] == value


@pytest.mark.parametrize("value", [
    "a&b", "hello world", "a+b", "%2F", "café", "one,two", " padded ", "plain",
])
def test_additional_data_strings_round_trip(value):
    writer = FormSerializationWriter()
    writer.write_object_value(None, TestEntity(additional_data={"custom": value}))
    node = FormParseNodeFactory().get_root_parse_node(
        "application/x-www-form-urlencoded", writer.get_serialized_content()
    )
    result = node.get_object_value(TestEntity)
    assert result.additional_data["custom"] == value


def test_known_and_additional_fields_decode_the_same_value():
    node = FormParseNode("officeLocation=hello+world&custom=hello+world")
    result = node.get_object_value(TestEntity)
    assert result.office_location == "hello world"
    assert result.additional_data["custom"] == "hello world"


def test_additional_data_decodes_keys_and_repeated_values():
    node = FormParseNode("custom%2Bfield=one%2Btwo&custom%2Bfield=three%2Cfour")
    result = node.get_object_value(TestEntity)
    assert result.additional_data["custom+field"] == "one+two,three,four"


@pytest.mark.parametrize("value, expected", [
    ("2017-07-29T03%3A07%3A25Z", datetime(2017, 7, 29, 3, 7, 25, tzinfo=timezone.utc)),
    ("50001140846%3A00021", "50001140846:00021"),
    ("", ""),
    ("null", "null"),
])
def test_additional_data_preserves_existing_value_inference(value, expected):
    result = FormParseNode(f"extra={value}").get_object_value(TestEntity)
    assert result.additional_data["extra"] == expected
    
def returns_default_if_child_node_does_not_exist():
    parse_node = FormParseNode(TEST_USER_FORM)
    result = parse_node.get_child_node("nonExistent")
    assert result == None

def test_try_get_anything_out_of_range_timedelta_overflow_fallback():
    parse_node = FormParseNode("extra=50001140846%3A00021")
    entity = parse_node.get_object_value(TestEntity)
    assert entity.additional_data.get("extra") == "50001140846:00021"


@pytest.mark.parametrize(
    "value",
    [
        "19-2026",  # invoice number, parsed as time(19, 0) at offset -20:26
        "100-012863299",  # invoice number
        "11.0",  # version string, parsed as time(11, 0)
        "10:30",
        "12",  # parsed as time(12, 0)
        "2024",  # parsed as time(20, 24)
        "20240101",  # parsed as a compact datetime
        "P1D",  # parsed as a duration
        "12-25",
        "2023-10",
        "d41d8cd98f00b204e9800998ecf8427e",  # 32-hex string parsed as a UUID
        # not the canonical form of a date-time, date or UUID
        "2023-10-05T14:48:00",
        "2023-10-05T14:48Z",
        "2023-10-05t14:48:00Z",
        "2023-10-05 14:48:00+02:00",
        "2023-10-05T14:48:00+0200",
        "2023-10-05T14:48:00Z (UTC)",
        "2023-02-30",
        "{8f841f30-e6e3-439a-a812-ebd369559c36}",
    ],
)
def test_additional_data_does_not_coerce_text_values(value):
    result = FormParseNode(f"extra={quote_plus(value)}").get_object_value(TestEntity)
    assert isinstance(result.additional_data["extra"], str)
    assert result.additional_data["extra"] == value


@pytest.mark.parametrize(
    "value, expected",
    [
        ("2023-10-05", date(2023, 10, 5)),
        ("2023-10-05T14:48:00Z", datetime(2023, 10, 5, 14, 48, tzinfo=timezone.utc)),
        ("2023-10-05T14:48:00+00:00", datetime(2023, 10, 5, 14, 48, tzinfo=timezone.utc)),
        (
            "2023-10-05T14:48:00.123456-05:00",
            datetime(2023, 10, 5, 14, 48, 0, 123456, tzinfo=timezone(timedelta(hours=-5))),
        ),
        ("2023-10-05T14:48:00.1Z", datetime(2023, 10, 5, 14, 48, 0, 100000, tzinfo=timezone.utc)),
        ("8f841f30-e6e3-439a-a812-ebd369559c36", UUID("8f841f30-e6e3-439a-a812-ebd369559c36")),
    ],
)
def test_additional_data_converts_canonical_dates_datetimes_and_uuids(value, expected):
    result = FormParseNode(f"extra={quote_plus(value)}").get_object_value(TestEntity)
    assert type(result.additional_data["extra"]) is type(expected)
    assert result.additional_data["extra"] == expected


@pytest.mark.parametrize("text", ["2:00:00", "2 days, 0:00:00.000001"])
def test_timedelta_reader_rejects_native_wire_format(text):
    assert FormParseNode("duration=" + text).get_child_node("duration").get_timedelta_value() is None


def test_negative_iso_duration_below_native_range():
    text = "-P999999999DT1S"
    assert FormParseNode("duration=" + text).get_child_node("duration").get_timedelta_value() is None


@pytest.mark.parametrize("primitive_type", [str, int, float, bool, UUID, bytes])
def test_get_collection_of_primitive_values_empty_root(primitive_type):
    assert FormParseNode("").get_collection_of_primitive_values(primitive_type) == []


def test_get_collection_of_primitive_values_empty_child():
    node = FormParseNode("tags=&other=1")
    tags_node = node.get_child_node("tags")
    assert tags_node is not None
    assert tags_node.get_collection_of_primitive_values(str) == []
    other_node = node.get_child_node("other")
    assert other_node is not None
    assert other_node.get_int_value() == 1


def test_get_collection_of_primitive_values_empty_validates_type():
    with pytest.raises(Exception, match="Primitive type for deserialization cannot be null"):
        FormParseNode("").get_collection_of_primitive_values(None)  # type: ignore[arg-type]
    with pytest.raises(Exception, match="Encountered an unknown type during deserialization"):
        FormParseNode("").get_collection_of_primitive_values(dict)  # type: ignore[type-var]


def test_get_collection_of_enum_values_empty_root():
    assert FormParseNode("").get_collection_of_enum_values(TestEnum) == []


def test_get_collection_of_enum_values_empty_child():
    node = FormParseNode("numbers=")
    numbers_node = node.get_child_node("numbers")
    assert numbers_node is not None
    assert numbers_node.get_collection_of_enum_values(TestEnum) == []
